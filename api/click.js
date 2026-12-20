// Đếm lượt bấm nút Facebook/Messenger/Zalo/TikTok để thầy xem trên trang giáo viên
const { kv, ready } = require('./_kv');
module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST' || !ready()) return res.status(204).end();
  let b = {}; try { b = typeof req.body === 'string' ? JSON.parse(req.body) : (req.body || {}); } catch (e) {}
  const k = ['fb', 'ms', 'zl', 'tt', 'fab', 'logo', 'ava'].includes(b.k) ? b.k : null;
  if (!k) return res.status(204).end();
  const d = new Date(Date.now() + 7 * 3600e3).toISOString().slice(0, 10);
  try { await kv(['HINCRBY', 'bd:clicks', k, 1]); await kv(['HINCRBY', 'bd:clicks:' + d, k, 1]); } catch (e) {}
  res.status(204).end();
};
