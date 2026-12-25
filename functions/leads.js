// Private page that lists saved enquiries. It stays closed until the LEADS_PASSWORD secret is set.
import { visitorBucket, tooMany, recordAttempt } from './_lib/limit.js';

const PAGE_SIZE = 50;
const STATUSES = { new: 'New', contacted: 'Contacted', closed: 'Closed' };
const TIMELINES = { immediate: 'As soon as possible', 'this-month': 'Within 1 - 2 weeks', 'next-month': 'Next month', ongoing: 'Several over time' };
const HEADERS = {
  'Content-Type': 'text/html; charset=utf-8',
  'Cache-Control': 'no-store',
  'X-Robots-Tag': 'noindex, nofollow',
  'X-Content-Type-Options': 'nosniff',
  'X-Frame-Options': 'DENY',
  'Referrer-Policy': 'same-origin',
  'Strict-Transport-Security': 'max-age=31536000; includeSubDomains; preload',
  'Content-Security-Policy': "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'",
};

const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const plain = (status, message, extra = {}) => new Response(`<!DOCTYPE html><meta charset="utf-8"><title>Leads</title><p>${message}</p>`, { status, headers: { ...HEADERS, ...extra } });
const digest = async (s) => new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)));

async function passwordMatches(request, expected) {
  const [scheme, encoded] = (request.headers.get('Authorization') || '').split(' ');
  if (scheme !== 'Basic' || !encoded) return null;
  let given;
  try {
    const raw = new TextDecoder().decode(Uint8Array.from(atob(encoded), (c) => c.charCodeAt(0)));
    given = raw.slice(raw.indexOf(':') + 1);
  } catch (e) { return false; }
  const [a, b] = await Promise.all([digest(given), digest(expected)]);
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a[i] ^ b[i];
  return diff === 0;
}

export async function onRequest({ request, env }) {
  if (!env.LEADS_PASSWORD || env.LEADS_PASSWORD.length < 12) return plain(503, 'This page is not set up yet: LEADS_PASSWORD is missing or shorter than 12 characters.');

  const db = env.LEADS_DB;
  const bucket = await visitorBucket(request, 'login');
  if (await tooMany(db, bucket, 10, 15 * 60 * 1000)) return plain(429, 'Too many wrong passwords. Try again in 15 minutes.');
  const match = await passwordMatches(request, env.LEADS_PASSWORD);
  if (!match) {
    if (match === false) await recordAttempt(db, bucket);
    return plain(401, 'Password needed.', { 'WWW-Authenticate': 'Basic realm="GrokXSEO leads", charset="UTF-8"' });
  }

  const url = new URL(request.url);
  const page = Math.max(1, parseInt(url.searchParams.get('page'), 10) || 1);

  if (request.method === 'POST') {
    if (request.headers.get('Origin') !== url.origin) return plain(403, 'Not allowed.');
    const form = await request.formData();
    const id = Number(form.get('id'));
    const status = form.get('status');
    if (!Number.isInteger(id) || !Object.hasOwn(STATUSES, status)) return plain(400, 'Bad request.');
    await db.prepare('UPDATE leads SET status = ? WHERE id = ?').bind(status, id).run();
    return new Response(null, { status: 303, headers: { Location: `/leads?page=${page}`, 'Cache-Control': 'no-store' } });
  }
  if (request.method !== 'GET' && request.method !== 'HEAD') return plain(405, 'Not allowed.', { Allow: 'GET, POST' });

  const [counts, rows] = await db.batch([
    db.prepare("SELECT COUNT(*) AS total, COALESCE(SUM(status = 'new'), 0) AS fresh FROM leads"),
    db.prepare('SELECT * FROM leads ORDER BY id DESC LIMIT ? OFFSET ?').bind(PAGE_SIZE, (page - 1) * PAGE_SIZE),
  ]);
  const { total, fresh } = counts.results[0];
  const time = new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Karachi', dateStyle: 'medium', timeStyle: 'short' });
  const line = (label, value) => (value ? `<dt>${label}</dt><dd>${value}</dd>` : '');

  const cards = rows.results.map((l) => `
<article class="${l.status === 'new' ? 'fresh' : ''}">
  <h2>${esc(l.name)}</h2>
  <p class="meta">${esc(time.format(l.created_at))} · ${esc(l.reference)}${l.country ? ` · ${esc(l.country)}` : ''}</p>
  <dl>
    ${line('Email', `<a href="mailto:${esc(encodeURIComponent(l.email).replace('%40', '@'))}">${esc(l.email)}</a>`)}
    ${line('Phone', esc(l.phone))}
    ${line('Company', esc(l.company))}
    ${line('Goal', esc(l.goal))}
    ${line('Publications', esc(l.publications))}
    ${line('Timeline', esc(TIMELINES[l.timeline] || l.timeline))}
  </dl>
  <form method="post" action="/leads?page=${page}">
    <input type="hidden" name="id" value="${l.id}">
    ${Object.entries(STATUSES).map(([key, label]) => `<button name="status" value="${key}"${l.status === key ? ' class="on" aria-pressed="true"' : ''}>${label}</button>`).join('')}
  </form>
</article>`).join('');

  const nav = [
    page > 1 ? `<a href="/leads?page=${page - 1}">Newer</a>` : '',
    page * PAGE_SIZE < total ? `<a href="/leads?page=${page + 1}">Older</a>` : '',
  ].join(' ');

  return new Response(`<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Leads | GrokXSEO</title>
<style>
body{font:16px/1.5 system-ui,sans-serif;margin:0;background:#f5f5f4;color:#0a0a0a}
main{max-width:760px;margin:0 auto;padding:24px 16px 60px}
article{background:#fff;border:1px solid #ddd;border-radius:14px;padding:18px;margin:14px 0}
article.fresh{border-left:5px solid #17a34a}
h1{margin:0}h2{font-size:1.1rem;margin:0}.meta{color:#666;font-size:.88rem;margin:2px 0 10px}
dl{display:grid;grid-template-columns:110px 1fr;gap:4px 12px;margin:0 0 14px}dt{color:#666}dd{margin:0;overflow-wrap:anywhere}
button{font:inherit;min-height:44px;padding:0 16px;border-radius:99px;border:1px solid #bbb;background:#fff;margin-right:8px;cursor:pointer}
button.on{background:#0a0a0a;color:#fff;border-color:#0a0a0a}
</style></head><body><main>
<h1>Leads</h1><p>${total} saved, ${fresh} new. Times are Pakistan time.</p>
${cards || '<p>No enquiries on this page yet.</p>'}
<nav>${nav}</nav>
</main></body></html>`, { headers: HEADERS });
}
