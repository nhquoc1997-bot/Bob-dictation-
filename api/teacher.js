// Teacher view: GET (header x-pass) -> all students; POST {del:id} -> remove one
const { kv, pipe, ready, body } = require('./_kv');
module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  const pass = process.env.TEACHER_PASSWORD || '';
  if (!pass) return res.status(503).json({ error: 'no_password' });
  let nm = ''; try { nm = decodeURIComponent(req.headers['x-name'] || '') } catch (e) {}
  const want = (process.env.TEACHER_NAME || 'Bob');
  const cleanName = s => String(s).normalize('NFC').toLowerCase().replace(/^(thầy|thay|cô|co|teacher|mr\.?)\s+/, '').replace(/\s+/g, ' ').trim();
  if ((req.headers['x-pass'] || '') !== pass || cleanName(nm) !== cleanName(want)) { await new Promise(r => setTimeout(r, 600)); return res.status(401).json({ error: 'wrong_password' }); }
  if (!ready()) return res.status(503).json({ error: 'not_configured' });
  try {
    if (req.method === 'POST') {
      const id = String(body(req).del || '').replace(/[^a-f0-9]/g, '');
      if (!id) return res.status(400).json({ error: 'id' });
      await pipe([['DEL', 'bd:u:' + id], ['SREM', 'bd:ids', id]]);
      return res.status(200).json({ ok: true });
    }
    const ids = (await kv(['SMEMBERS', 'bd:ids'])) || [];
    const out = [];
    for (let i = 0; i < ids.length; i += 100) {
      const part = ids.slice(i, i + 100);
      const vals = (await kv(['MGET', ...part.map(id => 'bd:u:' + id)])) || [];
      for (const v of vals) if (v) { try { out.push(JSON.parse(v)) } catch (e) {} }
    }
    let clicks = {}; try { const h = (await kv(['HGETALL', 'bd:clicks'])) || []; for (let i = 0; i < h.length; i += 2) clicks[h[i]] = +h[i + 1]; } catch (e) {}
    res.status(200).json({ ok: true, students: out, clicks, now: Date.now() });
  } catch (e) {
    res.status(500).json({ error: 'server', detail: String(e.message || e).slice(0, 200) });
  }
};
