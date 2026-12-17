const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve('plano.html'), { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: 'GrowData_Plano_de_Negocios_v3.pdf', preferCSSPageSize: true, printBackground: true });
  await browser.close();
  console.log('PDF gerado');
})();
