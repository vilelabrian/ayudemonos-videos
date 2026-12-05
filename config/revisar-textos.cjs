// Revisa que cada <text> visible quepa en su tarjeta (rect hermano) y dentro de la pantalla, en muchos instantes.
const { chromium } = require('playwright'); const http = require('http'); const fs = require('fs'); const path = require('path'); const os = require('os');
const P = path.resolve(process.argv[2]); const SK = path.join(os.homedir(), '.claude/skills/videos-explicativos-claude');
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]); let p = path.join(P, u); if (!fs.existsSync(p) && u.startsWith('/motor/')) p = path.join(SK, u);
  if (!fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); return r.end(); } r.writeHead(200); fs.createReadStream(p).pipe(r); });
srv.listen(0, async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await pg.goto(`http://127.0.0.1:${srv.address().port}/escena.html`); await pg.waitForFunction(() => window.__listo, null, { timeout: 60000 });
  const dur = await pg.evaluate(() => window.__dur); const malos = new Map();
  for (let t = 0.2; t < dur; t += 0.5) { await pg.evaluate((x) => window.seek(x), t);
    const r = await pg.evaluate(() => { const out = [];
      const vis = (el) => { for (let e = el; e && e.nodeType === 1; e = e.parentNode) { const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden' || +s.opacity < 0.5) return false; } return true; };
      document.querySelectorAll('svg text').forEach((tx) => { if (!tx.textContent.trim() || !vis(tx) || tx.closest('#barrido')) return; const a = tx.getBoundingClientRect(); if (a.width < 2) return;
        if (a.left < 8 || a.right > 1072) out.push(`fuera de pantalla: «${tx.textContent.trim()}»`);
        const rc = [...tx.parentNode.children].filter((c) => c.tagName === 'rect').map((c) => c.getBoundingClientRect()).filter((q) => q.width > 150 && q.top <= a.top + a.height / 2 && q.bottom >= a.top + a.height / 2);
        if (rc.length) { const q = rc.reduce((m, c) => (c.width * c.height > m.width * m.height ? c : m)); if (a.left < q.left - 2 || a.right > q.right + 2) out.push(`se sale de su tarjeta: «${tx.textContent.trim()}»`); } });
      const c = document.getElementById('caja'); if (c && c.style.display !== 'none') { const q = c.getBoundingClientRect(); if (q.width > 1000 || q.height > 130) out.push(`subtítulo muy largo o en 2 líneas: «${c.textContent.trim()}»`); }
      return out; });
    r.forEach((m) => { if (!malos.has(m)) malos.set(m, t.toFixed(1)); }); }
  malos.forEach((t, m) => console.log(`✗ ${t} s · ${m}`)); console.log(malos.size ? `${malos.size} problemas` : '✓ 0 problemas: todos los textos caben');
  await b.close(); srv.close(); });
