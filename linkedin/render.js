// usage: node linkedin/render.js in.html out.png
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [, , inp, out] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve(inp));
  await p.screenshot({ path: out });
  await b.close();
})();
