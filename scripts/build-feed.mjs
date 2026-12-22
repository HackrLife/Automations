// Builds the public download feed (feed.json and feed.xml) and the table in README.md
// from every <folder>/automation.json in this repo. Node 18 or later, no dependencies.
import { readdirSync, readFileSync, writeFileSync, existsSync, statSync } from 'node:fs';
import { join } from 'node:path';

const REPO = 'HackrLife/Automations';
const RAW = `https://raw.githubusercontent.com/${REPO}/main`;
const WEB = `https://github.com/${REPO}/tree/main`;
const root = new URL('..', import.meta.url).pathname;

const items = readdirSync(root)
  .filter((d) => !d.startsWith('.') && statSync(join(root, d)).isDirectory())
  .filter((d) => existsSync(join(root, d, 'automation.json')))
  .map((d) => {
    const m = JSON.parse(readFileSync(join(root, d, 'automation.json'), 'utf8'));
    if (m.id !== d) throw new Error(`${d}/automation.json has id "${m.id}"; the id must match the folder name`);
    JSON.parse(readFileSync(join(root, d, m.file), 'utf8')); // fails the build if the workflow is not valid JSON
    return { ...m, folder: `${WEB}/${d}`, download: `${RAW}/${d}/${m.file}` };
  })
  .sort((a, b) => (b.first_published_date || '').localeCompare(a.first_published_date || ''));

writeFileSync(join(root, 'feed.json'), JSON.stringify({ title: 'HackrLife Automations', home: `https://github.com/${REPO}`, count: items.length, items }, null, 2) + '\n');

const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const rss = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
<title>HackrLife Automations</title>
<link>https://github.com/${REPO}</link>
<description>Free, tested n8n workflows from HackrLife, each with an importable JSON file.</description>
${items.map((i) => `<item>
  <title>${esc(i.name)} ${esc(i.version)}</title>
  <link>${esc(i.folder)}</link>
  <guid isPermaLink="false">${esc(i.id)}@${esc(i.version)}</guid>
  <description>${esc(i.summary)}</description>
  <enclosure url="${esc(i.download)}" type="application/json" length="${statSync(join(root, i.id, i.file)).size}"/>
</item>`).join('\n')}
</channel></rss>
`;
writeFileSync(join(root, 'feed.xml'), rss);

const table = ['| Automation | What it does | Apps | Version | Lesson | Tutorial | Download |', '| --- | --- | --- | --- | --- | --- | --- |',
  ...items.map((i) => `| [${i.name}](${i.id}/) | ${i.summary} | ${i.apps.join(', ')} | ${i.version} | ${existsSync(join(root, i.id, 'lesson.md')) ? `[Lesson](${i.id}/lesson.md)` : ''} | ${i.tutorial ? `[Tutorial](${i.tutorial})` : ''} | [workflow.json](${i.download}) |`)].join('\n');
const readme = join(root, 'README.md');
const r = readFileSync(readme, 'utf8');
writeFileSync(readme, r.replace(/<!-- automations:start -->[\s\S]*<!-- automations:end -->/, `<!-- automations:start -->\n${table}\n<!-- automations:end -->`));
console.log(`${items.length} automation(s) in the feed`);
