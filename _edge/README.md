# lumen8.ai edge Worker

`worker.js` answers `POST /api/lead` (the Request a study form on `/studies.html`). It runs only on the zone route
`lumen8.ai/api/*`; every page stays on GitHub Pages. Tests: `node --test _edge/worker.test.mjs`.

One-time setup (done 2026-11-27): `npx wrangler d1 create lumen8-leads` and put its id in `wrangler.jsonc`.
`sales@lumen8.ai` must be a verified destination address in Email Routing for the mail leg; until it is, leads are
stored in D1 and mailed to the fallback address. Optional: `npx wrangler secret put LEAD_IP_SALT`.

The fallback address is personal, so since 2026-12-10 it is the Worker secret `LEAD_TO_FALLBACK`
(`npx wrangler secret put LEAD_TO_FALLBACK`, value typed or piped in, never committed) and `send_email` has no
allow-list in `wrangler.jsonc`; Email Routing still only delivers to verified destination addresses.
Lead guards: browser-shaped request (JSON, `Mozilla/5.0` user agent, same-origin `Sec-Fetch-Site` when sent), valid
reply email, honeypot `website`, minimum fill time `fill_ms` >= 3 s (sent by `lead-form.js`), 5/min per IP
(`LEAD_RL`), `LEAD_HOURLY_MAX` and `LEAD_DAILY_MAX` per client, `LEAD_GLOBAL_DAILY_MAX` for everyone (rolling 24 h).

Flood resilience (wave 4, 2026-12-10; no Turnstile): `LEAD_NET_DAILY_MAX` per network (IPv4 /24, IPv6 /48), and
the global cap split in two: ordinary submissions may use `LEAD_GLOBAL_DAILY_MAX - LEAD_RESERVED_STRONG`, the reserved
share only takes "strong" ones (a ticket from `GET /api/lead/ticket` signed with a key derived from `LEAD_IP_SALT`,
bound to the visitor's network and at least 8 s old; a proof of work of `LEAD_POW_BITS` over ticket + email from
`lead-form.js`; an email domain that is not a throwaway service and has MX records, looked up over DNS-over-HTTPS;
at most one earlier lead from that email today). Each lead row records `tier` (strong/basic) and `net_hash`.
Refusals and downgrades (`weak_*`) are counted per day and reason in the D1 table `lead_rejects`. An alert job reads
`GET /api/lead/stats` with `Authorization: Bearer <LEAD_STATS_TOKEN>` (counts only; `alert: true` at half the basic
pool, a full cap, or any `busy`). Until that secret is set the route answers 404; the table can be read directly:
`npx wrangler d1 execute lumen8-leads --remote --command "SELECT * FROM lead_rejects ORDER BY day DESC, n DESC LIMIT 30"`.

Deploy: `bash tools/deploy.sh edge` (runs the gate first). Read leads:
`npx wrangler d1 execute lumen8-leads --remote --command "SELECT created_at,kind,email,company,notified_to,notify_error FROM leads ORDER BY created_at DESC LIMIT 20"`.
