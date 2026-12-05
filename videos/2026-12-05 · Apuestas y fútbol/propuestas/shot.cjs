const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const v of ['A', 'B', 'C', 'D']) { await p.goto('file://' + path.resolve('estadio.html') + '?v=' + v); await p.waitForTimeout(300); await p.screenshot({ path: `prop-${v}.png` }); }
  await b.close(); })();
