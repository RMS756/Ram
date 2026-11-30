const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
(async () => {
  const [svg, out, scale] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 900, height: 1000 }, deviceScaleFactor: Number(scale || 1) });
  await p.goto('file://' + path.resolve(svg));
  await p.screenshot({ path: out, clip: { x: 0, y: 0, width: 900, height: 1000 } });
  await b.close();
})();
