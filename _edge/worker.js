/**
 * lumen8.ai edge Worker (lumen8-site-edge): POST /api/lead for the "Request a study" form on /studies.html (L8-L-17).
 *
 * lumen8.ai itself is static on GitHub Pages behind Cloudflare. This Worker runs ONLY on the zone route
 * lumen8.ai/api/* (wrangler.jsonc), so every page still comes from GitHub Pages untouched.
 * Forked from heliofield.io's site Worker (businesses/heliofield/site/worker.js), same guards and behaviour:
 *   1. store: one row in the D1 table `leads` (binding LEADS_DB, database lumen8-leads; created on first use);
 *   2. notify: mailed through Cloudflare Email Routing from leads@lumen8.ai to LEAD_TO (sales@lumen8.ai, which lands
 *      in Mothership Mail and so in the cockpit's Comms), falling back to LEAD_TO_FALLBACK, Reply-To the visitor.
 * Once stored the visitor gets 200 whatever the mail does; only an unstored AND unmailed lead answers 502, and the form
 * (lead-form.js) then points the visitor at sales@lumen8.ai.
 * Guards: same origin (lumen8.ai, www), 8 KB JSON object, 30 fields x 2,000 chars, known kind, honeypot `website`,
 * 5 a minute per IP (LEAD_RL), LEAD_HOURLY_MAX stored per hour per salted IP hash (IPv6 /64), 24-month retention.
 * Since 2026-12-10 (adversarial review P1): browser-shaped requests only (JSON, Mozilla UA, same-origin Sec-Fetch-Site),
 * a valid reply email, a minimum fill time (fill_ms from lead-form.js, under 3 s is dropped silently), and D1 caps of
 * LEAD_DAILY_MAX per client and LEAD_GLOBAL_DAILY_MAX for everyone in a rolling 24 h.
 * Since wave 4 (re-review P1-5, no Turnstile yet): a flood can no longer lock real people out for a day.
 *   - per-network cap LEAD_NET_DAILY_MAX (IPv4 /24, IPv6 /48) on top of the per-client caps (IPv4 address, IPv6 /64);
 *   - two pools in the global cap: "basic" submissions may use LEAD_GLOBAL_DAILY_MAX - LEAD_RESERVED_STRONG, while
 *     LEAD_RESERVED_STRONG is kept for "strong" ones: a server-signed ticket fetched when the form appeared
 *     (GET /api/lead/ticket, bound to the visitor's network) at least MIN_STRONG_FILL_MS old, a proof of work over
 *     ticket + email computed by lead-form.js (a few hundred ms in a browser), an email domain that is not a known
 *     throwaway service and has mail servers (MX), and at most one earlier lead from that email today;
 *   - every refusal is counted per day and reason in D1 (lead_rejects), readable by an alert job at
 *     GET /api/lead/stats with the bearer secret LEAD_STATS_TOKEN (404 while that secret is not set).
 */
import { EmailMessage } from 'cloudflare:email';

const ORIGINS = new Set(['https://lumen8.ai', 'https://www.lumen8.ai']);
const SUBJECT = { study: 'Lumen8 website: study request', api: 'Lumen8 website: API key request', contact: 'Lumen8 website: enquiry' };
const FROM = 'leads@lumen8.ai';
const EMAIL = /^[^@\s<>"',;()\\[\]]{1,64}@[A-Za-z0-9.-]{1,253}\.[A-Za-z]{2,63}$/;
/** Hidden form field humans leave empty (add `<input name="website" tabindex="-1" autocomplete="off" hidden>`). */
export const HONEYPOT = 'website';
/** Milliseconds between the form appearing and its submit (lead-form.js sends it); faster than a person can type. */
export const FILL_FIELD = 'fill_ms';
const MIN_FILL_MS = 3000;
/** The form's ticket (GET /api/lead/ticket) and the proof-of-work nonce over it (lead-form.js). */
export const TICKET_FIELD = 'ticket';
export const POW_FIELD = 'pow';
/** Fields never stored or mailed as answers. */
const META_FIELDS = new Set([HONEYPOT, FILL_FIELD, TICKET_FIELD, POW_FIELD]);
const HOURLY_MAX_DEFAULT = 10;
const DAILY_MAX_DEFAULT = 20;          // per client (salted IP hash, IPv6 /64), rolling 24 h
const NET_DAILY_MAX_DEFAULT = 30;      // per network (IPv4 /24, IPv6 /48), rolling 24 h
const GLOBAL_DAILY_MAX_DEFAULT = 200;  // all clients together, rolling 24 h: a flood cannot fill the table or the inbox
const RESERVED_STRONG_SHARE = 0.3;     // of the global cap, kept for submissions that pass the strong checks (60 of 200)
const POW_BITS_DEFAULT = 13;           // leading zero bits of SHA-256: ~8,000 hashes, a few hundred ms in a browser
export const MIN_STRONG_FILL_MS = 8000;
const TICKET_MAX_AGE_MS = 6 * 3600e3;
const EMAIL_DAILY_STRONG = 2;          // a strong submission: at most one earlier lead from the same email today
/** Throwaway mail services and reserved example domains: never "strong" (they still go to the basic pool). */
export const DISPOSABLE = new Set(['mailinator.com', 'guerrillamail.com', 'guerrillamail.net', 'sharklasers.com',
  '10minutemail.com', 'tempmail.com', 'temp-mail.org', 'tempmail.net', 'tempmailo.com', 'yopmail.com', 'yopmail.net',
  'trashmail.com', 'getnada.com', 'dispostable.com', 'maildrop.cc', 'throwawaymail.com', 'fakeinbox.com',
  'mintemail.com', 'mohmal.com', 'emailondeck.com', 'tempail.com', 'burnermail.io', 'moakt.com', 'spamgourmet.com',
  'mailnesia.com', 'mytemp.email', '1secmail.com', 'mailcatch.com', 'spam4.me', 'grr.la', 'inboxkitten.com',
  'example.com', 'example.org', 'example.net', 'test.com', 'invalid']);

/** The leads table. Run once by the Worker (CREATE ... IF NOT EXISTS); also valid for `wrangler d1 execute`. */
export const LEADS_SCHEMA = [
  `CREATE TABLE IF NOT EXISTS leads (
  id TEXT PRIMARY KEY,
  created_at TEXT NOT NULL,
  kind TEXT NOT NULL,
  email TEXT,
  name TEXT,
  company TEXT,
  country TEXT,
  role TEXT,
  fields_json TEXT NOT NULL,
  source_page TEXT,
  landing_page TEXT,
  referrer TEXT,
  utm TEXT,
  heard TEXT,
  consent_version TEXT,
  consent_given INTEGER,
  cf_country TEXT,
  ip_hash TEXT,
  net_hash TEXT,
  tier TEXT,
  notified_at TEXT,
  notified_to TEXT,
  notify_error TEXT
)`,
  'CREATE INDEX IF NOT EXISTS leads_ip_created ON leads (ip_hash, created_at)',
  'CREATE INDEX IF NOT EXISTS leads_created ON leads (created_at)',
  `CREATE TABLE IF NOT EXISTS lead_rejects (
  day TEXT NOT NULL,
  reason TEXT NOT NULL,
  n INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (day, reason)
)`,
];
/** Columns added after the table first went live (wave 4); "duplicate column" errors on later runs are expected. */
export const LEADS_MIGRATIONS = ['ALTER TABLE leads ADD COLUMN net_hash TEXT', 'ALTER TABLE leads ADD COLUMN tier TEXT'];

const MAX_BYTES = 8192;
const RETAIN_MS = 730 * 86400e3;              // leads are kept up to 24 months (privacy page), then purged (F-10)

/** The rate-limit identity of a client address: IPv4 as is, IPv6 as its /64 (one subscriber holds a whole /64; F-10). */
export function rateSource(ip) {
  const s = String(ip || '').trim().toLowerCase();
  if (!s.includes(':')) return s;
  const m = s.match(/^::ffff:(\d+\.\d+\.\d+\.\d+)$/);
  if (m) return m[1];
  const [head, tail = null] = s.split('::');
  const h = head ? head.split(':') : [];
  const t = tail === null ? [] : (tail ? tail.split(':') : []);
  const fill = tail === null ? [] : Array(Math.max(0, 8 - h.length - t.length)).fill('0');
  const all = [...h, ...fill, ...t].map((x) => (x || '0').replace(/^0+(?=.)/, ''));
  return all.length >= 4 ? `${all.slice(0, 4).join(':')}::/64` : s;
}

/** The network a client address sits in, for the per-network cap: IPv4 /24, IPv6 /48 (one site or provider block). */
export function netSource(ip) {
  const r = rateSource(ip);
  const v4 = r.match(/^(\d+\.\d+\.\d+)\.\d+$/);
  if (v4) return `${v4[1]}.0/24`;
  const v6 = r.match(/^([0-9a-f]+:[0-9a-f]+:[0-9a-f]+):[0-9a-f]+::\/64$/);
  return v6 ? `${v6[1]}::/48` : r;
}

/** Analytics-safe campaign tags: only utm_<name>=<token> pairs, nothing free-text (an address never passes; F-10). */
export function cleanUtm(s) {
  return String(s || '').replace(/^\?/, '').split('&')
    .map((p) => p.split('='))
    .filter(([k, v]) => /^utm_[a-z_]{1,20}$/.test(k || '') && /^[A-Za-z0-9._-]{0,60}$/.test(decodeSafe(v || '')))
    .map(([k, v]) => `${k}=${decodeSafe(v || '')}`).join('&').slice(0, 190);
}
function decodeSafe(v) { try { return decodeURIComponent(v); } catch { return '!'; } }
/** A referring site as a bare host name; a landing page as a bare path (no query, no fragment). */
const hostOnly = (s) => { const x = oneLine(s).toLowerCase().replace(/^https?:\/\//, '').split(/[/?#]/)[0]; return /^[a-z0-9.-]{1,120}$/.test(x) ? x : ''; };
const pathOnly = (s) => { const x = oneLine(s).split(/[?#]/)[0]; return /^\/[A-Za-z0-9/._~-]{0,119}$/.test(x) ? x : ''; };

let isolateSalt = null;
/** LEAD_IP_SALT, or a random per-isolate salt when it is missing (never the old public constant; F-10). */
function ipSalt(env) {
  const s = oneLine(env.LEAD_IP_SALT);
  if (s) return s;
  if (!isolateSalt) {
    console.error('LEAD_IP_SALT is not set: using a random per-isolate salt (the hourly cap then holds per isolate only)');
    isolateSalt = crypto.randomUUID();
  }
  return isolateSalt;
}

let lastPurge = 0;
/** Drop leads older than 24 months, at most once a day per isolate (F-10: the privacy page promises it). */
async function purgeOld(db) {
  if (Date.now() - lastPurge < 86400e3) return;
  lastPurge = Date.now();
  try {
    await db.prepare('DELETE FROM leads WHERE created_at < ?1').bind(new Date(Date.now() - RETAIN_MS).toISOString()).run();
  } catch (e) { console.error('lead purge failed', e && e.message); lastPurge = 0; }
}

const json = (status, obj, origin) => new Response(JSON.stringify(obj), {
  status, headers: { 'content-type': 'application/json', 'cache-control': 'no-store',
    ...(origin ? { 'access-control-allow-origin': origin, vary: 'Origin' } : {}) } });
const oneLine = (s) => String(s ?? '').replace(/[\x00-\x1f\x7f]+/g, ' ').trim();

/* One row per sent lead in Workers Analytics Engine (dataset "leads", binding LEADS), read by EMPIRE's funnel
   (docs/launch/MEASUREMENT.md in the mothership repo). No personal data: the host, the form kind, the answer to "How did
   you hear about us?", the visit's utm tags, referring site and landing page, and the country. */
const HEARD = new Set(['search', 'ai', 'linkedin', 'youtube', 'referral', 'event', 'press', 'other']);
function record(env, req, kind, body) {
  if (!env.LEADS) return;
  try {
    env.LEADS.writeDataPoint({ indexes: [new URL(req.url).hostname.replace(/^www\./, '')],
      blobs: [kind, HEARD.has(body.heard) ? body.heard : '', cleanUtm(body.src_utm), hostOnly(body.src_ref),
        pathOnly(body.src_landing), req.cf?.country || ''],
      doubles: [1] });
  } catch (e) { console.error('lead count failed', e && e.message); }
}

let schemaReady = null;
/** Create the tables once per isolate, then add the later columns; a failure is retried on the next request. */
function ensureSchema(db) {
  if (!schemaReady) {
    schemaReady = db.batch(LEADS_SCHEMA.map((s) => db.prepare(s))).then(async () => {
      for (const m of LEADS_MIGRATIONS) {
        try { await db.prepare(m).run(); } catch (e) {
          if (!/duplicate column/i.test(String(e && e.message))) console.error('lead schema migration', m, e && e.message);
        }
      }
    }).catch((e) => { schemaReady = null; throw e; });
  }
  return schemaReady;
}
/** For tests: forget that the table exists, and every per-isolate counter and cache. */
export function _resetSchemaCache() { schemaReady = null; lastPurge = 0; rejects.clear(); lastFlush = Date.now(); mxCache.clear(); }

const hex = (buf, n = 16) => [...new Uint8Array(buf)].slice(0, n).map((b) => b.toString(16).padStart(2, '0')).join('');
async function ipHash(ip, salt) {
  return hex(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(`${salt}|${ip}`)));
}

/* ------------------------------------------------------------------ refusals, counted for an alert job (wave 4)
   Counted in memory per isolate and written to D1 (lead_rejects: day, reason, n) at most every 30 s or every 50
   refusals, so a flood costs a handful of D1 writes, not one per request. A count lost with an evicted isolate is
   acceptable: the table is for alerting, not billing. */
const rejects = new Map();
let lastFlush = Date.now();
const REJECT_FLUSH_MS = 30e3;
const REJECT_FLUSH_N = 50;
function countReject(env, ctx, reason) {
  rejects.set(reason, (rejects.get(reason) || 0) + 1);
  const pending = [...rejects.values()].reduce((a, b) => a + b, 0);
  if (env && env.LEADS_DB && ctx && typeof ctx.waitUntil === 'function' &&
      (Date.now() - lastFlush >= REJECT_FLUSH_MS || pending >= REJECT_FLUSH_N)) {
    ctx.waitUntil(flushRejects(env));
  }
}
/** Write the counted refusals to D1 (exported for tests and the stats route). */
export async function flushRejects(env) {
  const db = env && env.LEADS_DB;
  if (!db || !rejects.size) return 0;
  lastFlush = Date.now();
  const day = new Date().toISOString().slice(0, 10);
  const batch = [...rejects.entries()];
  rejects.clear();
  try {
    await ensureSchema(db);
    await db.batch(batch.map(([reason, n]) => db.prepare(
      'INSERT INTO lead_rejects (day, reason, n) VALUES (?1, ?2, ?3) ON CONFLICT(day, reason) DO UPDATE SET n = n + excluded.n')
      .bind(day, reason, n)));
    return batch.length;
  } catch (e) {
    console.error('lead reject count not saved', e && e.message);
    for (const [reason, n] of batch) rejects.set(reason, (rejects.get(reason) || 0) + n);
    return 0;
  }
}

/* ------------------------------------------------------------------ strong submissions (wave 4)
   A ticket is "<ms>.<hmac>" over the time and the visitor's network, signed with a key derived from LEAD_IP_SALT, so
   it cannot be made without the Worker and is useless from another network. The proof of work is a nonce for which
   SHA-256("<ticket>|<email lowercased>|<nonce>") starts with LEAD_POW_BITS zero bits. */
async function ticketKey(env) {
  const raw = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(`lead-ticket|${ipSalt(env)}`));
  return crypto.subtle.importKey('raw', raw, { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
}
async function ticketSig(env, t, net) {
  return hex(await crypto.subtle.sign('HMAC', await ticketKey(env), new TextEncoder().encode(`${t}|${net}`)));
}
export async function makeTicket(env, ip, now = Date.now()) {
  return `${now}.${await ticketSig(env, String(now), netSource(ip))}`;
}
/** Age of a valid ticket in ms, or -1. */
export async function ticketAge(env, ip, ticket, now = Date.now()) {
  const m = String(ticket || '').match(/^(\d{13})\.([0-9a-f]{32})$/);
  if (!m) return -1;
  const want = await ticketSig(env, m[1], netSource(ip));
  let diff = 0;
  for (let i = 0; i < want.length; i++) diff |= want.charCodeAt(i) ^ m[2].charCodeAt(i);
  if (diff) return -1;
  const age = now - Number(m[1]);
  return age >= 0 && age <= TICKET_MAX_AGE_MS ? age : -1;
}
export function powBits(env) {
  const b = Number(env && env.LEAD_POW_BITS);
  return Number.isInteger(b) && b >= 4 && b <= 24 ? b : POW_BITS_DEFAULT;
}
function leadingZeroBits(buf) {
  let n = 0;
  for (const byte of new Uint8Array(buf)) {
    if (byte === 0) { n += 8; continue; }
    return n + Math.clz32(byte) - 24;
  }
  return n;
}
export async function powOk(ticket, email, nonce, bits) {
  if (!/^[0-9]{1,12}$/.test(String(nonce ?? ''))) return false;
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(`${ticket}|${String(email).toLowerCase()}|${nonce}`));
  return leadingZeroBits(buf) >= bits;
}
/* MX check through DNS over HTTPS (domain only, never the address), cached per isolate; a slow or failed lookup
   counts as "no" (the lead still goes to the basic pool). env.MX_LOOKUP replaces it in tests. */
const mxCache = new Map();
async function dohMx(domain) {
  const r = await fetch(`https://cloudflare-dns.com/dns-query?name=${encodeURIComponent(domain)}&type=MX`,
    { headers: { accept: 'application/dns-json' }, signal: AbortSignal.timeout(1500) });
  if (!r.ok) return false;
  const j = await r.json();
  return j.Status === 0 && Array.isArray(j.Answer) &&
    j.Answer.some((a) => a.type === 15 && !/^\d+\s+\.?$/.test(String(a.data).trim()));   // "0 ." is a null MX
}
export async function hasMx(env, domain) {
  const d = String(domain || '').toLowerCase();
  if (!/^[a-z0-9-]+(\.[a-z0-9-]+)+$/.test(d)) return false;
  if (mxCache.has(d)) return mxCache.get(d);
  let ok = false;
  try { ok = Boolean(await (env.MX_LOOKUP || dohMx)(d)); } catch { ok = false; }
  if (mxCache.size > 500) mxCache.clear();
  mxCache.set(d, ok);
  return ok;
}
export function disposable(domain) {
  const d = String(domain || '').toLowerCase();
  return [...DISPOSABLE].some((x) => d === x || d.endsWith(`.${x}`));
}
/** "strong" when every check passes, else "basic"; the reason a check failed is returned for the counters. */
async function strength(env, ip, body, email) {
  const age = await ticketAge(env, ip, body[TICKET_FIELD]);
  if (age < 0) return { tier: 'basic', why: 'weak_ticket' };
  if (age < MIN_STRONG_FILL_MS) return { tier: 'basic', why: 'weak_fast' };
  if (!(await powOk(body[TICKET_FIELD], email, body[POW_FIELD], powBits(env)))) return { tier: 'basic', why: 'weak_pow' };
  const domain = email.split('@')[1] || '';
  if (disposable(domain)) return { tier: 'basic', why: 'weak_disposable' };
  if (!(await hasMx(env, domain))) return { tier: 'basic', why: 'weak_mx' };
  return { tier: 'strong', why: null };
}

/** Path of a same-site URL ('' when absent or from another site). */
function sitePath(u) {
  try { const x = new URL(u); return ORIGINS.has(x.origin) ? (x.pathname + x.search).slice(0, 300) : ''; } catch { return ''; }
}

function mailFor(to, lead, lines) {
  return [
    `From: Lumen8 website <${FROM}>`,
    `To: <${oneLine(to)}>`,
    lead.replyTo ? `Reply-To: <${lead.replyTo}>` : null,
    `Subject: ${SUBJECT[lead.kind]}`,
    `Message-ID: <${crypto.randomUUID()}@lumen8.ai>`,
    `Date: ${new Date().toUTCString()}`,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=utf-8',
    'Content-Transfer-Encoding: 8bit',
    '',
    lines.join('\r\n'),
  ].filter((x) => x !== null).join('\r\n');
}

/* The company inbox: POST the raw message to every mail server's /ingest at once (as services/mail-worker does in the
   mothership repo), so the lead shows in LEAD_INBOX (sales@lumen8.ai) in Mothership Mail and EMPIRE. That address cannot
   be a send_email destination: it routes to the mail-router Worker, and Cloudflare refuses it as "not a verified address".
   Returns the servers that stored it; [] when not configured (LEAD_INBOX, secrets LEAD_INBOX_URLS + LEAD_INGEST_SECRET). */
export async function fileInInbox(env, raw, fetchImpl = fetch) {
  const urls = String(env.LEAD_INBOX_URLS || '').split(/[\s,]+/).filter(Boolean);
  if (!env.LEAD_INBOX || !env.LEAD_INGEST_SECRET || !urls.length) return [];
  const body = new TextEncoder().encode(raw);
  const res = await Promise.allSettled(urls.map(async (u) => {
    const r = await fetchImpl(`${u.replace(/\/+$/, '')}/ingest`, { method: 'POST', body, signal: AbortSignal.timeout(15000),
      headers: { 'Content-Type': 'message/rfc822', 'X-Mail-Secret': env.LEAD_INGEST_SECRET,
        'X-Envelope-To': env.LEAD_INBOX, 'X-Envelope-From': FROM } });
    if (!r.ok) throw new Error(`HTTP ${r.status}`);
    return u;
  }));
  const failed = res.filter((x) => x.status === 'rejected').map((x) => x.reason?.message || 'error');
  if (failed.length) console.error('lead inbox:', failed.join('; '));
  return res.filter((x) => x.status === 'fulfilled').map((x) => x.value);
}

/** File the lead in the company inbox; only when no mail server stores it, mail LEAD_TO, then LEAD_TO_FALLBACK.
 *  @returns {Promise<{ok:boolean, to?:string, error?:string}>} */
async function notify(env, lead, lines) {
  const inbox = oneLine(env.LEAD_INBOX);
  if (inbox && (await fileInInbox(env, mailFor(inbox, lead, lines))).length) return { ok: true, to: `inbox:${inbox}`, error: null };
  const targets = [...new Set([env.LEAD_TO, env.LEAD_TO_FALLBACK].map((x) => oneLine(x)).filter((x) => EMAIL.test(x)))];
  if (!env.LEAD_MAIL || !targets.length) return { ok: false, error: 'no mail binding or address' };
  const errors = [];
  for (const to of targets) {
    try {
      await env.LEAD_MAIL.send(new EmailMessage(FROM, to, mailFor(to, lead, lines)));
      return { ok: true, to, error: errors.join('; ') || null };
    } catch (e) {
      console.error('lead mail failed', to, e && e.message);
      errors.push(`${to}: ${oneLine(e && e.message).slice(0, 200)}`);
    }
  }
  return { ok: false, error: errors.join('; ') };
}

async function lead(req, env, ctx) {
  const origin = req.headers.get('origin') || '';
  /** every refusal (and every silent drop) is counted by reason for the alert job; the answer itself is unchanged */
  const deny = (status, body, reason, o = origin) => { countReject(env, ctx, reason); return json(status, body, o); };
  if (!ORIGINS.has(origin)) return deny(403, { ok: false, error: 'origin' }, 'origin', '');
  if (req.method === 'OPTIONS') {
    return new Response(null, { status: 204, headers: { 'access-control-allow-origin': origin,
      'access-control-allow-methods': 'POST', 'access-control-allow-headers': 'content-type', 'access-control-max-age': '600' } });
  }
  if (req.method !== 'POST') return deny(405, { ok: false, error: 'method' }, 'method');
  // a browser on the form page: JSON body, a browser user agent, and (where the browser sends it) a same-origin fetch.
  // An Origin header alone is easy to forge from a script; these three are what lead-form.js always produces.
  const fetchSite = req.headers.get('sec-fetch-site');
  if (!/^application\/json\b/i.test(req.headers.get('content-type') || '') ||
      !/^Mozilla\/5\.0 /.test(req.headers.get('user-agent') || '') ||
      (fetchSite !== null && fetchSite !== 'same-origin')) return deny(403, { ok: false, error: 'client' }, 'client');
  const ip = req.headers.get('cf-connecting-ip') || 'unknown';
  if (env.LEAD_RL) {
    const { success } = await env.LEAD_RL.limit({ key: ip });
    if (!success) return deny(429, { ok: false, error: 'rate' }, 'rate_minute');
  }
  // F-14: the cap counts bytes, and a declared length over it is refused before the body is read
  if (Number(req.headers.get('content-length') || 0) > MAX_BYTES) return deny(413, { ok: false, error: 'size' }, 'size');
  const buf = await req.arrayBuffer();
  if (buf.byteLength > MAX_BYTES) return deny(413, { ok: false, error: 'size' }, 'size');
  const text = new TextDecoder().decode(buf);
  let body;
  try { body = JSON.parse(text); } catch { return deny(400, { ok: false, error: 'json' }, 'json'); }
  if (!body || typeof body !== 'object' || Array.isArray(body)) return deny(400, { ok: false, error: 'json' }, 'json');
  const kind = String(body.kind || '');
  if (!Object.hasOwn(SUBJECT, kind)) return deny(400, { ok: false, error: 'kind' }, 'kind');   // F-14: not "constructor"
  // honeypot: a bot filled the hidden field. Answer like a success so it does not retry; keep nothing.
  if (oneLine(body[HONEYPOT])) return deny(200, { ok: true }, 'honeypot');
  // minimum fill time: a submit within 3 s of the form appearing is a script. Same silent answer as the honeypot.
  // No timing at all (an old cached lead-form.js, or a hand-made request) gets 400, so a person sees the email fallback.
  const fill = Number(body[FILL_FIELD]);
  if (body[FILL_FIELD] === undefined || !Number.isFinite(fill)) return deny(400, { ok: false, error: 'form' }, 'form');
  if (fill < MIN_FILL_MS) return deny(200, { ok: true }, 'fast');
  // a reply address is required: a lead nobody can answer is not a lead
  const email = oneLine(body.email).slice(0, 254);
  if (!EMAIL.test(email)) return deny(400, { ok: false, error: 'email' }, 'email');
  const fields = Object.entries(body).filter(([k]) => k !== 'kind' && !META_FIELDS.has(k)).slice(0, 30)
    .map(([k, v]) => [oneLine(k).slice(0, 80), String(v ?? '').slice(0, 2000)]).filter(([, v]) => v.trim());
  if (!fields.length) return deny(400, { ok: false, error: 'empty' }, 'empty');

  const get = (k, n = 200) => oneLine(body[k]).slice(0, n) || null;
  const now = new Date().toISOString();
  const replyTo = fields.map(([, v]) => oneLine(v)).find((v) => EMAIL.test(v)) || null;
  const referer = oneLine(req.headers.get('referer') || '');
  const consentGiven = body.consent === undefined ? null : (['1', 'true', 'on', 'yes'].includes(String(body.consent).toLowerCase()) ? 1 : 0);
  const L = {
    id: crypto.randomUUID(), created_at: now, kind, replyTo,
    // F-14: the email column only ever holds an address
    email: (EMAIL.test(get('email', 254) || '') ? get('email', 254) : null) || replyTo,
    name: get('name'), company: get('company') || get('organisation'), country: get('country', 80), role: get('role', 120),
    fields_json: JSON.stringify(Object.fromEntries(fields)),
    source_page: sitePath(referer) || get('page', 300) || null, landing_page: pathOnly(body.src_landing) || null,
    referrer: hostOnly(body.src_ref) || null, utm: cleanUtm(body.src_utm) || null, heard: HEARD.has(body.heard) ? body.heard : null,
    consent_version: get('consent_version', 80) || oneLine(env.CONSENT_VERSION) || null, consent_given: consentGiven,
    cf_country: oneLine(req.cf?.country || '') || null,
  };

  const lines = fields.map(([k, v]) => `${k}: ${v.replace(/\r?\n/g, '\r\n')}`);   // CRLF only, as RFC 5322 wants
  lines.push('', `Page: ${L.source_page || referer || '-'}`, `Country: ${L.cf_country || '-'}`,
    `Consent text version: ${L.consent_version || '-'}`, `Received: ${now}`, `Lead id: ${L.id}`);

  // 1. store
  let stored = false;
  const db = env.LEADS_DB;
  if (db) {
    try {
      await ensureSchema(db);
      const salt = ipSalt(env);
      const hash = await ipHash(rateSource(ip), salt);          // F-10: the /64, never a public salt
      const netHash = await ipHash(`net|${netSource(ip)}`, salt);
      const caps = leadCaps(env);
      const since = new Date(Date.now() - 3600e3).toISOString();
      const day = new Date(Date.now() - 86400e3).toISOString();
      // one query: this client in the last hour and day, its network today, this email today, everyone today, and
      // everyone outside the strong pool today
      const row = await db.prepare(`SELECT COUNT(*) AS total, COALESCE(SUM(tier IS NOT 'strong'), 0) AS basic,
        COALESCE(SUM(ip_hash = ?1), 0) AS day, COALESCE(SUM(ip_hash = ?1 AND created_at > ?2), 0) AS hour,
        COALESCE(SUM(net_hash = ?4), 0) AS net, COALESCE(SUM(lower(email) = ?5), 0) AS mail
        FROM leads WHERE created_at > ?3`).bind(hash, since, day, netHash, email.toLowerCase()).first();
      const n = (k) => Number((row && row[k]) || 0);
      if (n('hour') >= caps.hour || n('day') >= caps.day) return deny(429, { ok: false, error: 'rate' }, 'rate_client');
      if (n('net') >= caps.net) return deny(429, { ok: false, error: 'rate' }, 'rate_network');
      let { tier, why } = await strength(env, ip, body, email);
      if (tier === 'strong' && n('mail') >= EMAIL_DAILY_STRONG) { tier = 'basic'; why = 'weak_repeat'; }
      if (why) countReject(env, ctx, why);   // not a refusal: the lead goes on in the basic pool
      if (n('total') >= caps.all) {
        console.error('lead global daily cap reached', caps.all);
        return deny(429, { ok: false, error: 'busy' }, 'busy_all');
      }
      if (tier !== 'strong' && n('basic') >= caps.all - caps.reserved) {
        console.error('lead basic pool full', caps.all - caps.reserved);
        return deny(429, { ok: false, error: 'busy' }, 'busy_basic');
      }
      if (tier !== 'strong' && n('basic') + 1 === Math.ceil((caps.all - caps.reserved) / 2)) {
        console.error('lead basic pool half full', caps.all - caps.reserved);   // the alert job also reads /api/lead/stats
      }
      L.tier = tier;
      await db.prepare(`INSERT INTO leads (id, created_at, kind, email, name, company, country, role, fields_json, source_page, landing_page,
        referrer, utm, heard, consent_version, consent_given, cf_country, ip_hash, net_hash, tier) VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12, ?13, ?14, ?15, ?16, ?17, ?18, ?19, ?20)`)
        .bind(L.id, L.created_at, L.kind, L.email, L.name, L.company, L.country, L.role, L.fields_json, L.source_page, L.landing_page,
          L.referrer, L.utm, L.heard, L.consent_version, L.consent_given, L.cf_country, hash, netHash, tier).run();
      stored = true;
      await purgeOld(db);
    } catch (e) {
      console.error('lead store failed', e && e.message);
    }
  } else {
    console.error('lead store skipped: no LEADS_DB binding');
  }
  if (!stored) lines.push('', 'NOTE: this lead could not be stored in the leads table; this mail is the only copy.');

  // 2. notify
  if (stored) {
    const done = notify(env, L, lines).then(async (r) => {
      try {
        await db.prepare('UPDATE leads SET notified_at = ?1, notified_to = ?2, notify_error = ?3 WHERE id = ?4')
          .bind(r.ok ? new Date().toISOString() : null, r.to || null, r.error || null, L.id).run();
      } catch (e) { console.error('lead notify status not saved', e && e.message); }
      return r;
    });
    if (ctx && typeof ctx.waitUntil === 'function') ctx.waitUntil(done); else await done;
    record(env, req, kind, body);
    return json(200, { ok: true }, origin);
  }
  const r = await notify(env, L, lines);
  if (!r.ok) return deny(502, { ok: false, error: 'mail' }, 'lost');
  record(env, req, kind, body);
  return json(200, { ok: true }, origin);
}

/** The configured caps (wrangler.jsonc vars), with the defaults above. */
function leadCaps(env) {
  const num = (v, d) => (Number(v) > 0 ? Number(v) : d);
  const all = num(env.LEAD_GLOBAL_DAILY_MAX, GLOBAL_DAILY_MAX_DEFAULT);
  return { hour: num(env.LEAD_HOURLY_MAX, HOURLY_MAX_DEFAULT), day: num(env.LEAD_DAILY_MAX, DAILY_MAX_DEFAULT),
    net: num(env.LEAD_NET_DAILY_MAX, NET_DAILY_MAX_DEFAULT), all,
    reserved: Math.min(all, env.LEAD_RESERVED_STRONG !== undefined && env.LEAD_RESERVED_STRONG !== '' &&
      Number(env.LEAD_RESERVED_STRONG) >= 0 ? Number(env.LEAD_RESERVED_STRONG) : Math.floor(all * RESERVED_STRONG_SHARE)) };
}

/** Where a same-origin GET came from: its Origin header if the browser sent one (browsers leave it out on same-origin
 *  GETs), else the origin of its Referer (the site's referrer policy keeps it for same-origin requests). */
function requestOrigin(req) {
  const o = req.headers.get('origin');
  if (o) return o;
  try { return new URL(req.headers.get('referer') || '').origin; } catch { return ''; }
}

/** GET /api/lead/ticket: a signed ticket for the form on this page (same-origin fetch only), and the work it asks.
 *  Wave 5 (re-review P2-4): only for a browser on one of our pages (Origin or Referer on lumen8.ai, Mozilla UA). */
async function ticket(req, env) {
  const site = req.headers.get('sec-fetch-site');
  if (req.method !== 'GET' || (site !== null && site !== 'same-origin')) return json(403, { ok: false, error: 'client' });
  if (!ORIGINS.has(requestOrigin(req))) return json(403, { ok: false, error: 'origin' });
  if (!/^Mozilla\/5\.0 /.test(req.headers.get('user-agent') || '')) return json(403, { ok: false, error: 'client' });
  const ip = req.headers.get('cf-connecting-ip') || 'unknown';
  return json(200, { ok: true, ticket: await makeTicket(env, ip), bits: powBits(env) });
}

/** GET /api/lead/stats (Authorization: Bearer LEAD_STATS_TOKEN): counts only, no personal data, for an alert job.
 *  `alert` is true when the basic pool is at half or more, the whole cap is reached, or anything was refused as busy. */
async function stats(req, env) {
  const token = oneLine(env.LEAD_STATS_TOKEN);
  if (!token) return json(404, { ok: false, error: 'not found' });
  const got = (req.headers.get('authorization') || '').replace(/^Bearer\s+/i, '');
  const a = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(got));
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(token));
  if (hex(a, 32) !== hex(b, 32)) return json(401, { ok: false, error: 'auth' });
  const db = env.LEADS_DB;
  if (!db) return json(503, { ok: false, error: 'no store' });
  await flushRejects(env);
  await ensureSchema(db);
  const caps = leadCaps(env);
  const since = new Date(Date.now() - 86400e3).toISOString();
  const row = await db.prepare(`SELECT COUNT(*) AS total, COALESCE(SUM(tier IS NOT 'strong'), 0) AS basic
    FROM leads WHERE created_at > ?1`).bind(since).first();
  const days = [new Date(Date.now() - 86400e3).toISOString().slice(0, 10), new Date().toISOString().slice(0, 10)];
  const res = await db.prepare('SELECT day, reason, n FROM lead_rejects WHERE day >= ?1 ORDER BY day, reason').bind(days[0]).all();
  const rej = {};
  for (const r of (res && res.results) || []) (rej[r.day] ||= {})[r.reason] = Number(r.n);
  const total = Number((row && row.total) || 0), basic = Number((row && row.basic) || 0);
  const basicMax = caps.all - caps.reserved;
  const busy = Object.values(rej).some((x) => Object.keys(x).some((k) => k.startsWith('busy')));
  return json(200, { ok: true, window: 'rolling 24 h', stored: { total, basic, strong: total - basic },
    caps: { ...caps, basic: basicMax }, rejects: rej,
    alert: total >= caps.all || (basicMax > 0 && basic >= basicMax / 2) || busy });
}

/* Security headers for every lumen8.ai page (ESS-QA-02, L8-L-09 for the site): GitHub Pages cannot set response
   headers, so this Worker (route lumen8.ai/*) adds them on the way out. The CSP allows exactly what the pages load:
   three.js from cdnjs (fonts are self-hosted under /fonts/ since 2026-12-10), PostHog EU (loader + capture), Cloudflare's own beacon, and blob: for the
   investor room's decrypted documents. Inline scripts stay allowed (theme switch before first paint, JSON-LD). */
export const CSP = [
  "default-src 'self'",
  "script-src 'self' 'unsafe-inline' https://cdnjs.cloudflare.com https://eu-assets.i.posthog.com https://static.cloudflareinsights.com",
  "style-src 'self' 'unsafe-inline'",
  "font-src 'self' data:",
  "img-src 'self' data: blob: https:",
  "connect-src 'self' https://eu.i.posthog.com https://eu-assets.i.posthog.com https://cloudflareinsights.com",
  "media-src 'self' data: blob:",
  "frame-src 'self' blob:",
  "object-src 'self' blob:",
  "worker-src 'self' blob:",
  "base-uri 'self'",
  "form-action 'self'",
  "frame-ancestors 'none'",
  'upgrade-insecure-requests',
].join('; ');
export const SECURITY_HEADERS = {
  'x-content-type-options': 'nosniff',
  'referrer-policy': 'strict-origin-when-cross-origin',
  'permissions-policy': 'camera=(), microphone=(), geolocation=(), payment=(), usb=()',
  'x-frame-options': 'DENY',
  'cross-origin-opener-policy': 'same-origin',
  // every lumen8.ai host with a web server (www, api, app, social, console, demo) redirects http to https and serves
  // HSTS itself, checked 2026-12-11 (wave 5), so subdomains are covered too
  'strict-transport-security': 'max-age=31536000; includeSubDomains',
};

/** Pass a page request through to the origin (GitHub Pages) and add the security headers. */
export async function page(req, upstream = fetch) {
  const res = await upstream(req);
  const out = new Response(res.body, res);
  for (const [k, v] of Object.entries(SECURITY_HEADERS)) out.headers.set(k, v);
  if ((out.headers.get('content-type') || '').includes('text/html')) {
    out.headers.set('content-security-policy', CSP);
    // GitHub Pages sends Access-Control-Allow-Origin: * on everything; no other site needs to read our pages
    out.headers.delete('access-control-allow-origin');
  }
  return out;
}

export default {
  async fetch(req, env, ctx) {
    const path = new URL(req.url).pathname;
    if (path === '/api/lead') return lead(req, env, ctx);
    if (path === '/api/lead/ticket') return ticket(req, env);
    if (path === '/api/lead/stats') return stats(req, env);
    if (path.startsWith('/api/')) return json(404, { ok: false, error: 'not found' });
    return page(req, env && env.UPSTREAM ? env.UPSTREAM : fetch);   // everything else: GitHub Pages + headers
  },
};
