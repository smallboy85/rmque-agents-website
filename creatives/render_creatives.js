// Render the tandem creatives to PNG via Playwright element screenshots.
// Run: node render_creatives.js  (from anywhere — resolves ~/node_modules)
const path = require("path");
const { webkit } = require("playwright");

const HERE = __dirname;
const HTML = "file://" + path.join(HERE, "tandem_creatives.html");
const OUTS = [
  ["#linkedin", "tandem_linkedin_1200x627.png"],
  ["#facebook", "tandem_facebook_1200x630.png"],
  ["#instagram", "tandem_instagram_1080x1350.png"],
];

(async () => {
  // chromium SIGTRAPs (crashpad bootstrap error 141) on this Mac — use firefox
  const browser = await webkit.launch({ headless: true });
  const page = await browser.newPage({
    viewport: { width: 1400, height: 1600 },
    deviceScaleFactor: 2, // crisp 2x export
  });
  await page.goto(HTML);
  await page.waitForTimeout(400); // let images decode
  for (const [sel, file] of OUTS) {
    const el = page.locator(sel);
    await el.screenshot({ path: path.join(HERE, file) });
    console.log("✅", file);
  }
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
