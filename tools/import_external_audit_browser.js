const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { chromium } = require('playwright-core');

const ROOT = path.resolve(__dirname, '..');
const EXTERNAL_MANIFEST = path.resolve(ROOT, '..', 'external-audit-official', 'manifest.json');
const REPO_MANIFEST = path.join(ROOT, 'data', 'manifest.json');
const RAW = path.join(ROOT, 'data', 'raw');
const BASE = 'https://flk.npc.gov.cn';
const CHROME = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';

function sha256(buffer) {
  return crypto.createHash('sha256').update(buffer).digest('hex');
}

async function readJsonPage(page, url, attempts = 4) {
  for (let attempt = 1; attempt <= attempts; attempt++) {
    try {
      const response = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
      if (!response) continue;
      await page.waitForTimeout(1000);
      const text = await page.locator('body').innerText();
      const parsed = JSON.parse(text);
      if (parsed && typeof parsed === 'object') return parsed;
    } catch (e) {
      // retry WAF or redirect failures
    }
    await page.waitForTimeout(2000 * attempt);
  }
  throw new Error(`Could not read JSON: ${url}`);
}

(async () => {
  const external = JSON.parse(fs.readFileSync(EXTERNAL_MANIFEST, 'utf8'));
  const repo = JSON.parse(fs.readFileSync(REPO_MANIFEST, 'utf8'));
  const existing = new Set(repo.documents.map(x => x.id));
  const pending = external.filter(x => !existing.has(`external-audit-${x.bbbs}`));
  console.log(`pending=${pending.length}`);

  const browser = await chromium.launch({
    executablePath: CHROME,
    headless: true,
    args: ['--no-sandbox', '--disable-dev-shm-usage']
  });
  const context = await browser.newContext({
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
    locale: 'zh-CN'
  });
  const page = await context.newPage();
  let ok = 0;
  let fail = 0;

  for (let i = 0; i < pending.length; i++) {
    const record = pending[i];
    const bbbs = record.bbbs;
    const id = `external-audit-${bbbs}`;
    try {
      const src = path.resolve(path.dirname(EXTERNAL_MANIFEST), record.docx);
      const content = fs.readFileSync(src);
      const digest = sha256(content);
      if (digest !== record.sha256) throw new Error('source hash mismatch');
      const dst = path.join(RAW, `${id}.docx`);
      fs.copyFileSync(src, dst);

      const detailApi = `${BASE}/law-search/search/flfgDetails?bbbs=${encodeURIComponent(bbbs)}`;
      const payload = await readJsonPage(page, detailApi);
      if (payload.code !== 200 || !payload.data) throw new Error(`detail code=${payload.code}`);
      const entry = {
        id,
        family: record.category === '法律' ? `external-law-${bbbs}` : `external-regulation-${bbbs}`,
        version: '2026-12-10',
        title: record.title,
        bbbs,
        detail_url: record.source_url,
        expected_category: record.category,
        expected_authority: record.authority || ''
      };
      const source = {
        detail_url: record.source_url,
        api_url: detailApi,
        docx_url: `${BASE}/law-search/download/pc?format=docx&bbbs=${encodeURIComponent(bbbs)}&fileId=`,
        retrieved_at: '2026-12-11',
        sha256: digest,
        bytes: content.length
      };
      const detailRecord = {
        entry,
        detail: payload.data,
        source,
        docx_path: path.relative(ROOT, dst).replace(/\\/g, '/')
      };
      fs.writeFileSync(path.join(RAW, `${id}.detail.json`), JSON.stringify(detailRecord, null, 2), 'utf8');
      repo.documents.push(entry);
      existing.add(id);
      fs.writeFileSync(REPO_MANIFEST, JSON.stringify(repo, null, 2), 'utf8');
      ok++;
      console.log(`[${i + 1}/${pending.length}] OK ${payload.data.title}`);
    } catch (e) {
      fail++;
      console.log(`[${i + 1}/${pending.length}] FAIL ${record.title}: ${e.message}`);
    }
  }

  await browser.close();
  fs.writeFileSync(REPO_MANIFEST, JSON.stringify(repo, null, 2), 'utf8');
  console.log(`completed ok=${ok} fail=${fail} total=${repo.documents.length}`);
  if (fail) process.exitCode = 2;
})().catch(err => { console.error(err); process.exit(1); });
