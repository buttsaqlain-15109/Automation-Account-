const DAY = 24 * 60 * 60 * 1000;

// A hash instead of the IP address itself, so the address is never stored
export async function visitorBucket(request, action) {
  const ip = request.headers.get('CF-Connecting-IP') || 'unknown';
  const bytes = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(`${action}|${ip}`));
  return `${action}:` + [...new Uint8Array(bytes)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

export async function tooMany(db, bucket, max, windowMs) {
  const row = await db.prepare('SELECT COUNT(*) AS n FROM attempts WHERE bucket = ? AND created_at > ?').bind(bucket, Date.now() - windowMs).first();
  return row.n >= max;
}

export async function recordAttempt(db, bucket) {
  const now = Date.now();
  await db.batch([
    db.prepare('DELETE FROM attempts WHERE created_at < ?').bind(now - DAY),
    db.prepare('INSERT INTO attempts (bucket, created_at) VALUES (?, ?)').bind(bucket, now),
  ]);
}
