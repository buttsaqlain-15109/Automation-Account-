// Saves an enquiry from the booking form. The same request sent twice is stored once.
import { visitorBucket, tooMany, recordAttempt } from '../_lib/limit.js';

const MAX_BODY = 10000;
const HOUR = 60 * 60 * 1000;
const FIELDS = { goal: 200, publications: 500, timeline: 50, name: 120, email: 254, company: 300, phone: 40 };

const reply = (status, body) => Response.json(body, { status, headers: { 'Cache-Control': 'no-store', 'X-Content-Type-Options': 'nosniff' } });
const log = (event, detail) => console.log(JSON.stringify({ event, ...detail }));

export async function onRequestPost({ request, env }) {
  if (request.headers.get('Origin') !== new URL(request.url).origin) return reply(403, { error: 'wrong_origin' });
  if (!(request.headers.get('Content-Type') || '').startsWith('application/json')) return reply(415, { error: 'json_only' });

  const text = await request.text();
  if (text.length > MAX_BODY) return reply(413, { error: 'too_large' });
  let data;
  try { data = JSON.parse(text); } catch (e) { return reply(400, { error: 'bad_json' }); }
  if (!data || typeof data !== 'object') return reply(400, { error: 'bad_json' });

  const lead = {};
  for (const [field, max] of Object.entries(FIELDS)) {
    lead[field] = String(data[field] ?? '').replace(/[\u0000-\u001f\u007f]+/g, ' ').trim().slice(0, max);
  }
  if (!lead.name) return reply(400, { error: 'name' });
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(lead.email)) return reply(400, { error: 'email' });
  if (!/^[0-9a-f-]{36}$/.test(data.requestId || '')) return reply(400, { error: 'request_id' });
  if (!/^BB-\d{6}$/.test(data.reference || '')) return reply(400, { error: 'reference' });

  try {
    const seen = await env.LEADS_DB.prepare('SELECT 1 FROM leads WHERE request_id = ?').bind(data.requestId).first();
    if (seen) return reply(200, { saved: true });

    const bucket = await visitorBucket(request, 'enquiry');
    if (await tooMany(env.LEADS_DB, bucket, 5, HOUR)) {
      log('enquiry_limited', {});
      return reply(429, { error: 'too_many' });
    }
    await recordAttempt(env.LEADS_DB, bucket);
    await env.LEADS_DB.prepare(
      `INSERT INTO leads (request_id, reference, created_at, goal, publications, timeline, name, email, company, phone, country)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?) ON CONFLICT (request_id) DO NOTHING`
    ).bind(data.requestId, data.reference, Date.now(), lead.goal, lead.publications, lead.timeline, lead.name, lead.email, lead.company, lead.phone, request.cf?.country || '').run();
    log('enquiry_saved', { reference: data.reference });
    return reply(201, { saved: true });
  } catch (err) {
    log('enquiry_failed', { reference: data.reference, message: String(err) });
    return reply(503, { error: 'not_saved' });
  }
}
