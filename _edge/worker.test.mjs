// node --test _edge/worker.test.mjs  (forked from heliofield site/tests/worker.test.mjs)
// The lead endpoint in _edge/worker.js with a mocked env: D1 (LEADS_DB), Email Routing (LEAD_MAIL), rate limiter and
// Analytics Engine. `cloudflare:email` is stubbed through a module resolve hook.
import { test, beforeEach } from 'node:test';
import assert from 'node:assert/strict';
import { register } from 'node:module';

const STUB = 'export class EmailMessage { constructor(from, to, raw) { this.from = from; this.to = to; this.raw = raw; } }';
register('data:text/javascript,' + encodeURIComponent(`
export async function resolve(spec, ctx, next) {
  if (spec === 'cloudflare:email') return { url: 'data:text/javascript,' + encodeURIComponent(${JSON.stringify(STUB)}), shortCircuit: true };
  return next(spec, ctx);
}`));
const { default: worker, CSP, page, HONEYPOT, LEADS_SCHEMA, _resetSchemaCache, netSource, makeTicket, ticketAge, powOk,
  flushRejects, disposable, MIN_STRONG_FILL_MS } = await import('./worker.js');

/** In-memory stand-in for the D1 statements the Worker issues. */
function fakeD1({ failInsert = false, failSchema = false } = {}) {
  const rows = [];
  const calls = [];
  const rejects = new Map();   // "day|reason" -> n
  const stmt = (sql) => {
    let args = [];
    const s = {
      bind(...a) { args = a; return s; },
      async run() {
        calls.push(sql.trim().split(/\s+/).slice(0, 2).join(' '));
        if (/^CREATE/.test(sql.trim())) { if (failSchema) throw new Error('schema down'); return { success: true }; }
        if (/^ALTER TABLE leads ADD COLUMN/.test(sql.trim())) throw new Error('duplicate column name');
        if (/^INSERT INTO lead_rejects/.test(sql.trim())) {
          const k = `${args[0]}|${args[1]}`;
          rejects.set(k, (rejects.get(k) || 0) + args[2]);
          return { success: true };
        }
        if (/^INSERT INTO leads/.test(sql.trim())) {
          if (failInsert) throw new Error('D1 down');
          const cols = sql.match(/\(([^)]*)\)\s*VALUES/)[1].split(',').map((c) => c.trim());
          rows.push(Object.fromEntries(cols.map((c, i) => [c, args[i]])));
          return { success: true };
        }
        if (/^UPDATE leads SET notified_at/.test(sql.trim())) {
          const r = rows.find((x) => x.id === args[3]);
          if (r) Object.assign(r, { notified_at: args[0], notified_to: args[1], notify_error: args[2] });
          return { success: true };
        }
        throw new Error(`unexpected run: ${sql}`);
      },
      async first() {
        if (/^SELECT COUNT\(\*\) AS total, COALESCE/.test(sql.trim()) && args.length === 5) {
          const [hash, hour, day, net, mail] = args;
          const recent = rows.filter((r) => r.created_at > day);
          return { total: recent.length, basic: recent.filter((r) => r.tier !== 'strong').length,
            day: recent.filter((r) => r.ip_hash === hash).length,
            hour: recent.filter((r) => r.ip_hash === hash && r.created_at > hour).length,
            net: recent.filter((r) => r.net_hash === net).length,
            mail: recent.filter((r) => String(r.email).toLowerCase() === mail).length };
        }
        if (/^SELECT COUNT\(\*\) AS total, COALESCE/.test(sql.trim())) {
          const recent = rows.filter((r) => r.created_at > args[0]);
          return { total: recent.length, basic: recent.filter((r) => r.tier !== 'strong').length };
        }
        throw new Error(`unexpected first: ${sql}`);
      },
      async all() {
        if (/^SELECT day, reason, n FROM lead_rejects/.test(sql.trim())) {
          return { results: [...rejects.entries()].map(([k, n]) => { const [day, reason] = k.split('|'); return { day, reason, n }; })
            .filter((r) => r.day >= args[0]) };
        }
        throw new Error(`unexpected all: ${sql}`);
      },
    };
    return s;
  };
  return { rows, calls, rejects, prepare: stmt, async batch(list) { return Promise.all(list.map((x) => x.run())); } };
}

function fakeMail({ fail = [] } = {}) {
  const sent = [];
  const tried = [];
  return { sent, tried, async send(msg) { tried.push(msg.to); if (fail.includes(msg.to)) throw new Error(`refused ${msg.to}`); sent.push(msg); } };
}

function envOf(o = {}) {
  return {
    LEAD_TO: 'sales@lumen8.ai', LEAD_TO_FALLBACK: 'owner@example.com', CONSENT_VERSION: 'demo-notice-test',
    LEAD_MAIL: fakeMail(), LEADS_DB: fakeD1(), LEADS: { points: [], writeDataPoint(p) { this.points.push(p); } }, ...o,
  };
}

const BODY = { kind: 'study', name: 'Ada Example', email: 'ada@example.org', company: 'Example Farms', country: 'Germany',
  role: 'Research', grow: 'Potatoes, 4 ha', heard: 'search', src_landing: '/tools/compliance-checker', src_ref: 'example.net', src_utm: '',
  fill_ms: 9000 };
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36';

function post(body, { origin = 'https://lumen8.ai', ip = '203.0.113.7', referer = 'https://lumen8.ai/studies.html', method = 'POST', raw,
  ua = UA, site = 'same-origin', type = 'application/json' } = {}) {
  const headers = { origin, 'content-type': type, 'cf-connecting-ip': ip, referer, 'user-agent': ua };
  if (site !== null) headers['sec-fetch-site'] = site;
  return new Request('https://lumen8.ai/api/lead', {
    method, headers,
    body: method === 'POST' ? (raw ?? JSON.stringify(body)) : undefined,
  });
}

function ctxOf() {
  const pending = [];
  return { pending, waitUntil(p) { pending.push(p); }, settle: () => Promise.all(pending) };
}

beforeEach(() => _resetSchemaCache());

test('stores the lead first, then mails the company address; 200', async () => {
  const env = envOf();
  const ctx = ctxOf();
  const res = await worker.fetch(post(BODY), env, ctx);
  assert.equal(res.status, 200);
  assert.deepEqual(await res.json(), { ok: true });
  await ctx.settle();
  assert.equal(env.LEADS_DB.rows.length, 1);
  const row = env.LEADS_DB.rows[0];
  assert.equal(row.email, 'ada@example.org');
  assert.equal(row.kind, 'study');
  assert.equal(row.source_page, '/studies.html');
  assert.equal(row.landing_page, '/tools/compliance-checker');
  assert.equal(row.consent_version, 'demo-notice-test');
  assert.equal(row.heard, 'search');
  assert.equal(JSON.parse(row.fields_json).grow, 'Potatoes, 4 ha');
  assert.equal(row.notified_to, 'sales@lumen8.ai');
  assert.ok(row.notified_at);
  assert.equal(env.LEAD_MAIL.sent.length, 1);
  const msg = env.LEAD_MAIL.sent[0];
  assert.equal(msg.to, 'sales@lumen8.ai');
  assert.match(msg.raw, /^To: <sales@lumen8\.ai>$/m);
  assert.match(msg.raw, /^Reply-To: <ada@example\.org>$/m);
  assert.match(msg.raw, /Consent text version: demo-notice-test/);
  assert.match(msg.raw, new RegExp(`Lead id: ${row.id}`));
  assert.doesNotMatch(msg.raw, /only copy/);
  assert.equal(env.LEADS.points.length, 1, 'funnel row written');
  // the order: table, rate check, insert, then the mail
  assert.deepEqual(env.LEADS_DB.calls.filter((c) => /INSERT|UPDATE/.test(c)), ['INSERT INTO', 'UPDATE leads']);
});

test('the IP is never stored, only a salted hash', async () => {
  const env = envOf({ LEAD_IP_SALT: 's3cret' });
  await worker.fetch(post(BODY, { ip: '198.51.100.23' }), env, ctxOf());
  const row = env.LEADS_DB.rows[0];
  assert.match(row.ip_hash, /^[0-9a-f]{32}$/);
  assert.ok(!JSON.stringify(row).includes('198.51.100.23'));
});

test('falls back to LEAD_TO_FALLBACK when the company address refuses; still 200', async () => {
  const env = envOf({ LEAD_MAIL: fakeMail({ fail: ['sales@lumen8.ai'] }) });
  const ctx = ctxOf();
  const res = await worker.fetch(post(BODY), env, ctx);
  assert.equal(res.status, 200);
  await ctx.settle();
  assert.deepEqual(env.LEAD_MAIL.tried, ['sales@lumen8.ai', 'owner@example.com']);
  const row = env.LEADS_DB.rows[0];
  assert.equal(row.notified_to, 'owner@example.com');
  assert.match(row.notify_error, /sales@lumen8\.ai: refused/);
});

test('never 502 once stored: every mail fails, the row records it, the visitor gets 200', async () => {
  const env = envOf({ LEAD_MAIL: fakeMail({ fail: ['sales@lumen8.ai', 'owner@example.com'] }) });
  const ctx = ctxOf();
  const res = await worker.fetch(post(BODY), env, ctx);
  assert.equal(res.status, 200);
  await ctx.settle();
  const row = env.LEADS_DB.rows[0];
  assert.equal(row.notified_at, null);
  assert.equal(row.notified_to, null);
  assert.match(row.notify_error, /owner@example\.com/);
});

test('works without ctx.waitUntil (awaits the notification)', async () => {
  const env = envOf();
  const res = await worker.fetch(post(BODY), env, undefined);
  assert.equal(res.status, 200);
  assert.equal(env.LEADS_DB.rows[0].notified_to, 'sales@lumen8.ai');
});

test('storage down but mail sent: 200, and the mail says it is the only copy', async () => {
  const env = envOf({ LEADS_DB: fakeD1({ failInsert: true }) });
  const res = await worker.fetch(post(BODY), env, ctxOf());
  assert.equal(res.status, 200);
  assert.equal(env.LEAD_MAIL.sent.length, 1);
  assert.match(env.LEAD_MAIL.sent[0].raw, /only copy/);
});

test('storage down and every mail fails: 502 (the lead is lost, the form tells the visitor)', async () => {
  const env = envOf({ LEADS_DB: fakeD1({ failSchema: true }), LEAD_MAIL: fakeMail({ fail: ['sales@lumen8.ai', 'owner@example.com'] }) });
  const res = await worker.fetch(post(BODY), env, ctxOf());
  assert.equal(res.status, 502);
  assert.deepEqual(await res.json(), { ok: false, error: 'mail' });
});

test('no D1 binding: behaves like the old mail-only Worker', async () => {
  const ok = envOf({ LEADS_DB: undefined });
  assert.equal((await worker.fetch(post(BODY), ok, ctxOf())).status, 200);
  assert.equal(ok.LEAD_MAIL.sent.length, 1);
  const bad = envOf({ LEADS_DB: undefined, LEAD_MAIL: fakeMail({ fail: ['sales@lumen8.ai', 'owner@example.com'] }) });
  assert.equal((await worker.fetch(post(BODY), bad, ctxOf())).status, 502);
});

test('honeypot filled: 200, nothing stored, nothing mailed, not counted', async () => {
  const env = envOf();
  const res = await worker.fetch(post({ ...BODY, [HONEYPOT]: 'http://spam.example' }), env, ctxOf());
  assert.equal(res.status, 200);
  assert.equal(env.LEADS_DB.rows.length, 0);
  assert.equal(env.LEAD_MAIL.tried.length, 0);
  assert.equal(env.LEADS.points.length, 0);
});

test('honeypot value is never stored or mailed when empty', async () => {
  const env = envOf();
  const ctx = ctxOf();
  await worker.fetch(post({ ...BODY, [HONEYPOT]: '' }), env, ctx);
  await ctx.settle();
  assert.ok(!(HONEYPOT in JSON.parse(env.LEADS_DB.rows[0].fields_json)));
});

test('hourly cap per client: the 11th stored lead in an hour gets 429', async () => {
  const env = envOf({ LEAD_HOURLY_MAX: '10' });
  for (let i = 0; i < 10; i++) assert.equal((await worker.fetch(post(BODY), env, ctxOf())).status, 200);
  const res = await worker.fetch(post(BODY), env, ctxOf());
  assert.equal(res.status, 429);
  assert.equal(env.LEADS_DB.rows.length, 10);
  assert.equal((await worker.fetch(post(BODY, { ip: '192.0.2.99' }), env, ctxOf())).status, 200, 'another client is not limited');
});

test('per-minute limiter (LEAD_RL) still applies', async () => {
  const env = envOf({ LEAD_RL: { limit: async () => ({ success: false }) } });
  assert.equal((await worker.fetch(post(BODY), env, ctxOf())).status, 429);
  assert.equal(env.LEADS_DB.rows.length, 0);
});

test('consent version sent by the form wins over the configured one; consent flag stored', async () => {
  const env = envOf();
  await worker.fetch(post({ ...BODY, consent_version: 'privacy-2026-12-01', consent: 'on' }), env, ctxOf());
  const row = env.LEADS_DB.rows[0];
  assert.equal(row.consent_version, 'privacy-2026-12-01');
  assert.equal(row.consent_given, 1);
});

test('source page: only same-site referers count; otherwise the form\'s page field', async () => {
  const env = envOf();
  await worker.fetch(post({ ...BODY, page: '/de/demo' }, { referer: 'https://evil.example/x' }), env, ctxOf());
  assert.equal(env.LEADS_DB.rows[0].source_page, '/de/demo');
});

test('guards: origin, method, preflight, kind, size, empty, json', async () => {
  const env = envOf();
  assert.equal((await worker.fetch(post(BODY, { origin: 'https://evil.example' }), env)).status, 403);
  assert.equal((await worker.fetch(post(BODY, { method: 'GET' }), env)).status, 405);
  assert.equal((await worker.fetch(post(BODY, { method: 'OPTIONS' }), env)).status, 204);
  assert.equal((await worker.fetch(post({ ...BODY, kind: 'other' }), env)).status, 400);
  assert.equal((await worker.fetch(post(null, { raw: '{"kind":"study","x":"' + 'a'.repeat(9000) + '"}' }), env)).status, 413);
  assert.equal((await worker.fetch(post({ kind: 'study' }), env)).status, 400);
  assert.equal((await worker.fetch(post(null, { raw: '[1,2]' }), env)).status, 400);
  assert.equal((await worker.fetch(post(null, { raw: 'not json' }), env)).status, 400);
  assert.equal(env.LEADS_DB.rows.length, 0);
});

test('header injection: control characters never reach a mail header', async () => {
  const env = envOf();
  const ctx = ctxOf();
  await worker.fetch(post({ ...BODY, name: 'Ada\r\nBcc: x@evil.example' }), env, ctx);
  await ctx.settle();
  assert.equal(env.LEAD_MAIL.sent.length, 1);
  const raw = env.LEAD_MAIL.sent[0].raw;
  const headers = raw.split('\r\n\r\n')[0];
  assert.doesNotMatch(headers, /^Bcc:/m);
});

test('non-browser requests are refused even with a forged Origin', async () => {
  const env = envOf();
  assert.equal((await worker.fetch(post(BODY, { ua: 'curl/8.4.0' }), env)).status, 403);
  assert.equal((await worker.fetch(post(BODY, { ua: '' }), env)).status, 403);
  assert.equal((await worker.fetch(post(BODY, { site: 'cross-site' }), env)).status, 403);
  assert.equal((await worker.fetch(post(BODY, { type: 'text/plain' }), env)).status, 403);
  assert.equal(env.LEADS_DB.rows.length, 0);
  assert.equal((await worker.fetch(post(BODY, { site: null }), env, ctxOf())).status, 200, 'older browsers send no Sec-Fetch-Site');
});

test('a valid reply email is required', async () => {
  const env = envOf();
  for (const email of [undefined, '', 'not-an-address', 'ada@example.org\r\nBcc: x@evil.example']) {
    const res = await worker.fetch(post({ ...BODY, email }), env, ctxOf());
    assert.equal(res.status, 400, String(email));
    assert.deepEqual(await res.json(), { ok: false, error: 'email' });
  }
  assert.equal(env.LEADS_DB.rows.length, 0);
  assert.equal(env.LEAD_MAIL.tried.length, 0);
});

test('minimum fill time: too fast is dropped silently, missing timing is 400, timing is never stored', async () => {
  const env = envOf();
  assert.equal((await worker.fetch(post({ ...BODY, fill_ms: 800 }), env, ctxOf())).status, 200);
  assert.equal(env.LEADS_DB.rows.length, 0);
  assert.equal(env.LEAD_MAIL.tried.length, 0);
  const { fill_ms, ...noTiming } = BODY;
  assert.equal((await worker.fetch(post(noTiming), env, ctxOf())).status, 400);
  assert.equal((await worker.fetch(post({ ...BODY, fill_ms: 'abc' }), env, ctxOf())).status, 400);
  const ctx = ctxOf();
  assert.equal((await worker.fetch(post(BODY), env, ctx)).status, 200);
  await ctx.settle();
  assert.ok(!('fill_ms' in JSON.parse(env.LEADS_DB.rows[0].fields_json)));
});

test('daily caps: per client over 24 h, and for everyone together', async () => {
  const env = envOf({ LEAD_HOURLY_MAX: '100', LEAD_DAILY_MAX: '3', LEAD_GLOBAL_DAILY_MAX: '5', LEAD_RESERVED_STRONG: '0' });
  for (let i = 0; i < 3; i++) assert.equal((await worker.fetch(post(BODY), env, ctxOf())).status, 200);
  assert.equal((await worker.fetch(post(BODY), env, ctxOf())).status, 429, 'fourth from the same client today');
  // older rows fall out of the day window
  env.LEADS_DB.rows[0].created_at = new Date(Date.now() - 2 * 86400e3).toISOString();
  assert.equal((await worker.fetch(post(BODY), env, ctxOf())).status, 200);
  assert.equal((await worker.fetch(post(BODY, { ip: '192.0.2.10' }), env, ctxOf())).status, 200);
  assert.equal((await worker.fetch(post(BODY, { ip: '192.0.2.11' }), env, ctxOf())).status, 200);
  const res = await worker.fetch(post(BODY, { ip: '192.0.2.12' }), env, ctxOf());
  assert.equal(res.status, 429, 'global cap: five in the last day');
  assert.deepEqual(await res.json(), { ok: false, error: 'busy' });
});

test('API key requests (developers page) are a known kind with their own subject', async () => {
  const env = envOf();
  const ctx = ctxOf();
  const res = await worker.fetch(post({ ...BODY, kind: 'api', message: 'agent that screens 40 sites' }), env, ctx);
  assert.equal(res.status, 200);
  await ctx.settle();
  assert.equal(env.LEADS_DB.rows[0].kind, 'api');
  assert.match(env.LEAD_MAIL.sent[0].raw, /^Subject: Lumen8 website: API key request$/m);
});

test('other /api paths 404', async () => {
  const env = envOf({});
  assert.equal((await worker.fetch(new Request('https://lumen8.ai/api/nope'), env)).status, 404);
});

test('the organisation field lands in the company column', async () => {
  const env = envOf({});
  const res = await worker.fetch(post({ kind: 'study', name: 'Ada', email: 'ada@example.org', organisation: 'Rural Agency', message: 'two districts', fill_ms: 12000 }), env);
  assert.equal(res.status, 200);
  assert.equal(env.LEADS_DB.rows.at(-1).company, 'Rural Agency');
});

test('the schema is valid SQL-shaped text with the columns the insert uses', () => {
  const create = LEADS_SCHEMA[0];
  for (const c of ['id', 'created_at', 'source_page', 'consent_version', 'consent_given', 'ip_hash', 'notified_at', 'notified_to', 'notify_error']) {
    assert.match(create, new RegExp(`\\b${c}\\b`));
  }
  assert.doesNotMatch(create, /\bip\s+TEXT/);
});

test('pages pass through to the origin with security headers; CSP only on HTML', async () => {
  const html = await worker.fetch(new Request('https://lumen8.ai/studies.html'),
    { UPSTREAM: async () => new Response('<html></html>', { headers: { 'content-type': 'text/html; charset=utf-8' } }) });
  assert.equal(await html.text(), '<html></html>');
  assert.equal(html.headers.get('content-security-policy'), CSP);
  assert.equal(html.headers.get('x-content-type-options'), 'nosniff');
  assert.match(html.headers.get('strict-transport-security'), /includeSubDomains/);
  const acao = await page(new Request('https://lumen8.ai/'), async () => new Response('<html></html>',
    { headers: { 'content-type': 'text/html', 'access-control-allow-origin': '*' } }));
  assert.equal(acao.headers.get('access-control-allow-origin'), null, 'no wildcard CORS on HTML');
  assert.match(CSP, /frame-ancestors 'none'/);
  assert.doesNotMatch(CSP, /fonts.(googleapis|gstatic).com/, 'fonts are self-hosted (/fonts/)');
  const css = await page(new Request('https://lumen8.ai/site.css'), async () => new Response('a{}', { headers: { 'content-type': 'text/css' } }));
  assert.equal(css.headers.get('content-security-policy'), null);
  assert.equal(css.headers.get('referrer-policy'), 'strict-origin-when-cross-origin');
});

test('with the company inbox configured: filed in Mothership Mail on every server, no send_email', async (t) => {
  const calls = [];
  t.mock.method(globalThis, 'fetch', async (u, o) => { calls.push([u, o]); return { ok: true }; });
  const env = envOf({ LEAD_INBOX: 'sales@lumen8.ai', LEAD_INBOX_URLS: 'https://a.example https://b.example/', LEAD_INGEST_SECRET: 'k' });
  const ctx = ctxOf();
  const res = await worker.fetch(post(BODY), env, ctx);
  assert.equal(res.status, 200);
  await ctx.settle();
  assert.deepEqual(calls.map(([u]) => u), ['https://a.example/ingest', 'https://b.example/ingest']);
  assert.equal(calls[0][1].headers['X-Envelope-To'], 'sales@lumen8.ai');
  assert.equal(calls[0][1].headers['X-Mail-Secret'], 'k');
  assert.match(new TextDecoder().decode(calls[0][1].body), /^To: <sales@lumen8.ai>$/m);
  assert.equal(env.LEAD_MAIL.tried.length, 0);
  assert.equal(env.LEADS_DB.rows[0].notified_to, 'inbox:sales@lumen8.ai');
});

test('every mail server down: falls back to send_email (the fallback address when sales@ is refused)', async (t) => {
  t.mock.method(globalThis, 'fetch', async () => ({ ok: false, status: 503 }));
  t.mock.method(console, 'error', () => {});
  const env = envOf({ LEAD_INBOX: 'sales@lumen8.ai', LEAD_INBOX_URLS: 'https://a.example', LEAD_INGEST_SECRET: 'k',
    LEAD_MAIL: fakeMail({ fail: ['sales@lumen8.ai'] }) });
  const ctx = ctxOf();
  const res = await worker.fetch(post(BODY), env, ctx);
  assert.equal(res.status, 200);
  await ctx.settle();
  assert.equal(env.LEAD_MAIL.sent.length, 1);
  assert.equal(env.LEAD_MAIL.sent[0].to, 'owner@example.com');
});

// ---------------------------------------------------------------- wave 4: flood resilience (re-review P1-5)
/** A "strong" body: a ticket issued `ageMs` ago to `ip`, and a proof of work over it at the env's bit count. */
async function strongBody(env, { ip = '203.0.113.7', email = 'ada@solar-coop.id', ageMs = 12000, ...extra } = {}) {
  const ticket = await makeTicket(env, ip, Date.now() - ageMs);
  let nonce = 0;
  while (!(await powOk(ticket, email, nonce, Number(env.LEAD_POW_BITS)))) nonce++;
  return { ...BODY, email, ticket, pow: String(nonce), ...extra };
}
const strongEnv = (o = {}) => envOf({ LEAD_IP_SALT: 'salt', LEAD_POW_BITS: '6', MX_LOOKUP: async () => true, ...o });

test('netSource: IPv4 /24, IPv6 /48, mapped IPv4 as IPv4', () => {
  assert.equal(netSource('203.0.113.7'), '203.0.113.0/24');
  assert.equal(netSource('2001:db8:abcd:12::1'), '2001:db8:abcd::/48');
  assert.equal(netSource('2001:db8:abcd:ffff:1:2:3:4'), '2001:db8:abcd::/48');
  assert.equal(netSource('::ffff:198.51.100.9'), '198.51.100.0/24');
});

test('per-network cap: one /24 (or IPv6 /48) cannot take more than LEAD_NET_DAILY_MAX a day', async () => {
  const env = envOf({ LEAD_NET_DAILY_MAX: '3' });
  for (const ip of ['198.51.100.1', '198.51.100.2', '198.51.100.3']) {
    assert.equal((await worker.fetch(post(BODY, { ip }), env, ctxOf())).status, 200);
  }
  const res = await worker.fetch(post(BODY, { ip: '198.51.100.4' }), env, ctxOf());
  assert.equal(res.status, 429);
  assert.deepEqual(await res.json(), { ok: false, error: 'rate' });
  assert.equal((await worker.fetch(post(BODY, { ip: '198.51.101.4' }), env, ctxOf())).status, 200, 'the next /24 is free');
  for (const ip of ['2001:db8:1:1::1', '2001:db8:1:2::1', '2001:db8:1:3::1']) {
    assert.equal((await worker.fetch(post(BODY, { ip }), env, ctxOf())).status, 200, ip);
  }
  assert.equal((await worker.fetch(post(BODY, { ip: '2001:db8:1:4::1' }), env, ctxOf())).status, 429, 'same /48');
});

test('flood: the basic pool fills, a strong submission still gets through the reserved share', async () => {
  const env = strongEnv({ LEAD_GLOBAL_DAILY_MAX: '10', LEAD_RESERVED_STRONG: '4' });
  for (let i = 0; i < 6; i++) {
    assert.equal((await worker.fetch(post(BODY, { ip: `192.0.${i}.9` }), env, ctxOf())).status, 200, `basic ${i}`);
  }
  const busy = await worker.fetch(post(BODY, { ip: '192.0.50.9' }), env, ctxOf());
  assert.equal(busy.status, 429);
  assert.deepEqual(await busy.json(), { ok: false, error: 'busy' });
  const ctx = ctxOf();
  const ok = await worker.fetch(post(await strongBody(env, { ip: '192.0.60.9' }), { ip: '192.0.60.9' }), env, ctx);
  assert.equal(ok.status, 200, 'a real person with a ticket, proof of work and a mail domain');
  await ctx.settle();
  const row = env.LEADS_DB.rows.at(-1);
  assert.equal(row.tier, 'strong');
  assert.ok(row.net_hash && row.net_hash !== row.ip_hash);
  const fields = JSON.parse(row.fields_json);
  assert.ok(!('ticket' in fields) && !('pow' in fields), 'ticket and proof of work are never stored');
  // the whole cap still holds for everyone
  for (let i = 0; i < 3; i++) {
    const ip = `192.0.${70 + i}.9`;
    assert.equal((await worker.fetch(post(await strongBody(env, { ip, email: `p${i}@solar-coop.id` }), { ip }), env, ctxOf())).status, 200);
  }
  const ip = '192.0.80.9';
  const full = await worker.fetch(post(await strongBody(env, { ip, email: 'late@solar-coop.id' }), { ip }), env, ctxOf());
  assert.equal(full.status, 429, 'global cap reached');
});

test('strong checks: each failing check sends the lead to the basic pool instead', async () => {
  const cases = [
    ['young ticket', { ageMs: 2000 }, {}],
    ['throwaway domain', { email: 'x@mailinator.com' }, {}],
    ['no mail servers', {}, { MX_LOOKUP: async () => false }],
    ['ticket from another network', { ip: '198.51.100.20' }, {}],
  ];
  for (const [name, opts, envExtra] of cases) {
    _resetSchemaCache();
    const env = strongEnv({ LEAD_GLOBAL_DAILY_MAX: '10', LEAD_RESERVED_STRONG: '10', ...envExtra });
    const res = await worker.fetch(post(await strongBody(env, opts)), env, ctxOf());
    assert.equal(res.status, 429, `${name}: basic pool is empty (all 10 reserved), so refused`);
  }
  _resetSchemaCache();
  const env = strongEnv({ LEAD_GLOBAL_DAILY_MAX: '10', LEAD_RESERVED_STRONG: '10' });
  const body = await strongBody(env);
  let bad = Number(body.pow) + 1;
  while (await powOk(body.ticket, body.email, bad, 6)) bad++;
  assert.equal((await worker.fetch(post({ ...body, pow: String(bad) }), env, ctxOf())).status, 429, 'a wrong nonce fails the work');
  assert.equal((await worker.fetch(post({ ...body, ticket: body.ticket.replace(/.$/, (c) => (c === '0' ? '1' : '0')) }), env, ctxOf())).status, 429,
    'a forged ticket');
  assert.equal((await worker.fetch(post(body), env, ctxOf())).status, 200, 'the untouched one passes');
});

test('the same email twice today stays strong; a third time it is basic', async () => {
  const env = strongEnv({ LEAD_GLOBAL_DAILY_MAX: '10', LEAD_RESERVED_STRONG: '10', LEAD_HOURLY_MAX: '100' });
  for (let i = 0; i < 2; i++) assert.equal((await worker.fetch(post(await strongBody(env)), env, ctxOf())).status, 200);
  assert.equal((await worker.fetch(post(await strongBody(env)), env, ctxOf())).status, 429);
});

test('tickets: signed, bound to the network, expire; the route is same-origin only', async () => {
  const env = { LEAD_IP_SALT: 'salt', LEAD_POW_BITS: '9' };
  const res = await worker.fetch(new Request('https://lumen8.ai/api/lead/ticket', {
    headers: { 'cf-connecting-ip': '203.0.113.7', 'sec-fetch-site': 'same-origin', referer: 'https://lumen8.ai/studies.html',
      'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) Chrome/131.0' } }), env);
  assert.equal(res.status, 200);
  assert.equal(res.headers.get('cache-control'), 'no-store');
  const { ticket, bits } = await res.json();
  assert.equal(bits, 9);
  assert.ok((await ticketAge(env, '203.0.113.200', ticket)) >= 0, 'same /24');
  assert.equal(await ticketAge(env, '198.51.100.7', ticket), -1, 'another network');
  assert.equal(await ticketAge({ LEAD_IP_SALT: 'other' }, '203.0.113.7', ticket), -1, 'another key');
  const old = await makeTicket(env, '203.0.113.7', Date.now() - 7 * 3600e3);
  assert.equal(await ticketAge(env, '203.0.113.7', old), -1, 'older than 6 h');
  assert.ok(MIN_STRONG_FILL_MS >= 5000);
  const cross = await worker.fetch(new Request('https://lumen8.ai/api/lead/ticket', { headers: { 'sec-fetch-site': 'cross-site' } }), env);
  assert.equal(cross.status, 403);
  const ua = { 'user-agent': 'Mozilla/5.0 (X11; Linux x86_64) Chrome/131.0' };
  const get = (h) => worker.fetch(new Request('https://lumen8.ai/api/lead/ticket', { headers: { ...ua, ...h } }), env);
  assert.equal((await get({})).status, 403, 'no Origin and no Referer');
  assert.equal((await get({ origin: 'https://evil.example' })).status, 403, 'foreign Origin');
  assert.equal((await get({ referer: 'https://evil.example/lumen8.ai' })).status, 403, 'foreign Referer');
  assert.equal((await get({ origin: 'https://www.lumen8.ai' })).status, 200, 'our Origin');
  const bot = await worker.fetch(new Request('https://lumen8.ai/api/lead/ticket', { headers: { referer: 'https://lumen8.ai/' } }), env);
  assert.equal(bot.status, 403, 'no browser user agent');
});

test('disposable(): known throwaway services and their subdomains, not real domains', () => {
  assert.ok(disposable('mailinator.com'));
  assert.ok(disposable('x.yopmail.com'));
  assert.ok(!disposable('pln.co.id'));
  assert.ok(!disposable('notmailinator.com'));
});

test('refusals are counted per day and reason and written to D1 in batches', async () => {
  const env = envOf();
  await worker.fetch(post({ ...BODY, [HONEYPOT]: 'x' }), env, ctxOf());
  await worker.fetch(post({ ...BODY, fill_ms: 100 }), env, ctxOf());
  await worker.fetch(post(BODY, { origin: 'https://evil.example' }), env, ctxOf());
  await worker.fetch(post(BODY, { ua: 'curl/8' }), env, ctxOf());
  await worker.fetch(post({ ...BODY, email: 'nope' }), env, ctxOf());
  assert.equal(env.LEADS_DB.rejects.size, 0, 'not written on every request');
  assert.equal(await flushRejects(env), 5);
  const day = new Date().toISOString().slice(0, 10);
  for (const r of ['honeypot', 'fast', 'origin', 'client', 'email']) assert.equal(env.LEADS_DB.rejects.get(`${day}|${r}`), 1, r);
  await worker.fetch(post({ ...BODY, fill_ms: 100 }), env, ctxOf());
  await flushRejects(env);
  assert.equal(env.LEADS_DB.rejects.get(`${day}|fast`), 2, 'added up');
});

test('a flood flushes the counters itself (every 50 refusals) through waitUntil', async () => {
  const env = envOf();
  const ctx = ctxOf();
  for (let i = 0; i < 50; i++) await worker.fetch(post({ ...BODY, fill_ms: 100 }), env, ctx);
  await ctx.settle();
  assert.equal(env.LEADS_DB.rejects.get(`${new Date().toISOString().slice(0, 10)}|fast`), 50);
});

test('stats route: 404 without a token configured, 401 with a wrong one, counts and alert with the right one', async () => {
  const get = (env, auth) => worker.fetch(new Request('https://lumen8.ai/api/lead/stats',
    { headers: auth ? { authorization: `Bearer ${auth}` } : {} }), env);
  assert.equal((await get(envOf())).status, 404);
  const env = envOf({ LEAD_STATS_TOKEN: 'tok', LEAD_GLOBAL_DAILY_MAX: '10', LEAD_RESERVED_STRONG: '4' });
  assert.equal((await get(env, 'nope')).status, 401);
  for (let i = 0; i < 2; i++) await worker.fetch(post(BODY, { ip: `192.0.${i}.1` }), env, ctxOf());
  await worker.fetch(post({ ...BODY, fill_ms: 5 }), env, ctxOf());
  let s = await (await get(env, 'tok')).json();
  assert.deepEqual(s.stored, { total: 2, basic: 2, strong: 0 });
  assert.equal(s.caps.basic, 6);
  assert.equal(s.rejects[new Date().toISOString().slice(0, 10)].fast, 1);
  assert.equal(s.alert, false);
  await worker.fetch(post(BODY, { ip: '192.0.9.1' }), env, ctxOf());
  s = await (await get(env, 'tok')).json();
  assert.equal(s.alert, true, 'basic pool at half');
  assert.ok(!JSON.stringify(s).includes('ada@'), 'no personal data');
});
