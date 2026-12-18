const crypto = require('crypto');
const URL_ = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL || '';
const TOKEN = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN || '';
const ready = () => !!(URL_ && TOKEN);
async function call(path, body) {
  const r = await fetch(URL_ + path, { method: 'POST', headers: { Authorization: 'Bearer ' + TOKEN, 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  const j = await r.json();
  if (!r.ok || j.error) throw new Error(j.error || 'kv ' + r.status);
  return j;
}
const kv = async cmd => (await call('', cmd)).result;
const pipe = async cmds => (await call('/pipeline', cmds)).map(x => { if (x.error) throw new Error(x.error); return x.result });
const norm = s => String(s || '').normalize('NFC').trim().replace(/\s+/g, ' ');
const idOf = (name, pin) => crypto.createHash('sha256').update('bobdict|' + norm(name).toLowerCase() + '|' + pin).digest('hex').slice(0, 20);
function merge(a, b) {
  a = a || {}; b = b || {};
  const cards = Object.assign({}, a.cards);
  for (const [k, c] of Object.entries(b.cards || {})) {
    const o = cards[k];
    if (!o || (c.n || 0) > (o.n || 0) || ((c.n || 0) === (o.n || 0) && (c.t || 0) > (o.t || 0))) cards[k] = c;
  }
  const days = Object.assign({}, a.days);
  for (const [d, n] of Object.entries(b.days || {})) days[d] = Math.max(days[d] || 0, n | 0);
  const time = Object.assign({}, a.time);
  for (const [d, n] of Object.entries(b.time || {})) if (/^\d{4}-\d\d-\d\d$/.test(d)) time[d] = Math.max(time[d] || 0, Math.min(86400, n | 0));
  const saved = Object.assign({}, a.saved);
  for (const [k, t] of Object.entries(b.saved || {})) if (/^[a-z0-9]+-\d{3}$/.test(k) && Math.abs(+t || 0) > Math.abs(saved[k] || 0)) saved[k] = +t;
  const words = Object.assign({}, a.words);
  for (const [k, w] of Object.entries(b.words || {})) if (w && typeof w === 'object' && k.length < 40 && (!words[k] || (w.t || 0) > (words[k].t || 0))) words[k] = w;
  const badges = Object.assign({}, b.badges, a.badges);
  return Object.assign({}, a, b, { cards, days, time, saved, words, badges });
}
function body(req) {
  if (req.body && typeof req.body === 'object') return req.body;
  try { return JSON.parse(req.body || '{}') } catch (e) { return {} }
}
module.exports = { kv, pipe, ready, idOf, merge, norm, body };
