// Student progress: POST {name, pin, cls, data} -> merged progress
const { kv, pipe, ready, idOf, merge, norm, body } = require('./_kv');
module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).json({ error: 'method' });
  if (!ready()) return res.status(503).json({ error: 'not_configured' });
  const b = body(req);
  const name = norm(b.name).slice(0, 40), pin = String(b.pin || '').trim(), cls = norm(b.cls).toUpperCase().slice(0, 20);
  if (!name || !/^\d{4,6}$/.test(pin)) return res.status(400).json({ error: 'name_pin' });
  const d = b.data && typeof b.data === 'object' ? b.data : {};
  const inc = { cards: d.cards || {}, days: d.days || {}, time: d.time || {}, saved: d.saved || {}, words: d.words || {}, badges: d.badges || {} };
  for (const k of ['level', 'goal', 'mode']) if (d[k] !== undefined) inc[k] = d[k];
  try {
    const id = idOf(name, pin), key = 'bd:u:' + id;
    const raw = await kv(['GET', key]);
    const old = raw ? JSON.parse(raw) : null;
    const m = merge(old, inc);
    m.id = id; m.name = (old && old.name) || name; m.cls = cls || (old && old.cls) || ''; m.updated = Date.now(); m.created = (old && old.created) || m.updated;
    const s = JSON.stringify(m);
    if (s.length > 900000) return res.status(413).json({ error: 'too_big' });
    await pipe([['SET', key, s], ['SADD', 'bd:ids', id]]);
    res.status(200).json({ ok: true, isNew: !old, data: { cards: m.cards, days: m.days, time: m.time, saved: m.saved || {}, words: m.words || {}, badges: m.badges || {}, cls: m.cls, level: m.level, goal: m.goal, mode: m.mode } });
  } catch (e) {
    res.status(500).json({ error: 'server', detail: String(e.message || e).slice(0, 200) });
  }
};
