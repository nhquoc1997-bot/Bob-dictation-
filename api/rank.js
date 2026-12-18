// Class leaderboard for this week: POST {name, pin} -> students in the same class
const { kv, ready, idOf, norm, body } = require('./_kv');
function weekDays() {
  const now = new Date(Date.now() + 7 * 3600e3); // Vietnam time
  const dow = (now.getUTCDay() + 6) % 7; const out = [];
  for (let i = 0; i <= dow; i++) { const d = new Date(now - (dow - i) * 864e5); out.push(d.toISOString().slice(0, 10)); }
  return out;
}
module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).json({ error: 'method' });
  if (!ready()) return res.status(503).json({ error: 'not_configured' });
  const b = body(req); const name = norm(b.name).slice(0, 40), pin = String(b.pin || '').trim();
  if (!name || !/^\d{4,6}$/.test(pin)) return res.status(400).json({ error: 'name_pin' });
  try {
    const myId = idOf(name, pin); const raw = await kv(['GET', 'bd:u:' + myId]);
    if (!raw) return res.status(404).json({ error: 'not_found' });
    const me = JSON.parse(raw); const cls = me.cls || '';
    if (!cls) return res.status(200).json({ ok: true, cls: '' });
    const ids = (await kv(['SMEMBERS', 'bd:ids'])) || []; const wk = weekDays(); const rows = [];
    for (let i = 0; i < ids.length; i += 100) {
      const part = ids.slice(i, i + 100); const vals = (await kv(['MGET', ...part.map(id => 'bd:u:' + id)])) || [];
      for (const v of vals) { if (!v) continue; let u; try { u = JSON.parse(v) } catch (e) { continue }
        if ((u.cls || '') !== cls) continue;
        let sec = 0, n = 0; for (const d of wk) { sec += (u.time || {})[d] || 0; n += (u.days || {})[d] || 0 }
        rows.push({ id: u.id, name: u.name, min: Math.round(sec / 60), n }); }
    }
    rows.sort((a, b) => b.min - a.min || b.n - a.n || a.name.localeCompare(b.name));
    rows.forEach((r, i) => { r.rank = i + 1; r.me = r.id === myId; });
    const strip = r => ({ rank: r.rank, name: r.name, min: r.min, n: r.n, me: r.me });
    const mine = rows.find(r => r.me);
    res.status(200).json({ ok: true, cls, total: rows.length, top: rows.slice(0, 10).map(strip), me: mine ? strip(mine) : null });
  } catch (e) { res.status(500).json({ error: 'server' }); }
};
