#!/usr/bin/env node
/**
 * check-gaps.js
 * Compare a flat list of JD keywords against vault tags.
 * Usage: node scripts/check-gaps.js "Python,Java,Go,Kafka,OAuth 2.0,React"
 */

const fs = require('fs');
const path = require('path');

const VAULT = process.env.OBSIDIAN_VAULT_PATH || path.join(__dirname, '..');
const SKILLS_DIR = path.join(VAULT, 'Skills');
const GAPS_DIR = path.join(SKILLS_DIR, 'Gaps');

function extractAllKeywords(dir) {
  const keywords = new Set();
  const entries = fs.readdirSync(dir, { withFileTypes: true });

  for (const entry of entries) {
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      extractAllKeywords(fullPath).forEach(k => keywords.add(k));
    } else if (entry.name.endsWith('.md')) {
      const content = fs.readFileSync(fullPath, 'utf8');

      // Extract tags
      const tagMatch = content.match(/tags:\s*\[([^\]]+)\]/);
      if (tagMatch) {
        tagMatch[1].split(',').map(t => t.trim().replace(/^skill\//, '').toLowerCase())
          .forEach(k => keywords.add(k));
      }

      // Extract JD keywords section
      const jdSection = content.match(/## JD keywords this covers\n([\s\S]*?)(?=\n##|$)/);
      if (jdSection) {
        jdSection[1].split('\n')
          .map(l => l.replace(/^-\s*/, '').trim().toLowerCase())
          .filter(l => l.length > 0)
          .forEach(k => keywords.add(k));
      }
    }
  }
  return keywords;
}

function normalize(str) {
  return str.toLowerCase().replace(/[^a-z0-9+#.]/g, '');
}

// Main
const input = process.argv[2];
if (!input) {
  console.log('Usage: node scripts/check-gaps.js "Python,Java,Go,Kafka,OAuth 2.0"');
  process.exit(1);
}

const jdSkills = input.split(',').map(s => s.trim()).filter(Boolean);
const vaultKeywords = extractAllKeywords(SKILLS_DIR);
const vaultNormalized = new Set([...vaultKeywords].map(normalize));

const matched = [];
const gaps = [];

for (const skill of jdSkills) {
  const norm = normalize(skill);
  // Check direct match or substring match
  const found = vaultNormalized.has(norm) ||
    [...vaultNormalized].some(vk => vk.includes(norm) || norm.includes(vk));

  if (found) {
    matched.push(skill);
  } else {
    gaps.push(skill);
  }
}

const matchPct = ((matched.length / jdSkills.length) * 100).toFixed(1);

console.log(`\n=== JD Gap Analysis ===`);
console.log(`Total skills: ${jdSkills.length}`);
console.log(`Matched: ${matched.length} (${matchPct}%)`);
console.log(`Gaps: ${gaps.length}\n`);

if (matched.length > 0) {
  console.log('MATCHED:');
  matched.forEach(s => console.log(`  ✅ ${s}`));
}

if (gaps.length > 0) {
  console.log('\nGAPS:');
  gaps.forEach(s => console.log(`  ❌ ${s}`));

  // Create gap notes
  if (!fs.existsSync(GAPS_DIR)) fs.mkdirSync(GAPS_DIR, { recursive: true });

  for (const skill of gaps) {
    const filename = skill.toLowerCase().replace(/[^a-z0-9]/g, '-').replace(/-+/g, '-') + '.md';
    const filepath = path.join(GAPS_DIR, filename);

    if (!fs.existsSync(filepath)) {
      const tag = skill.toLowerCase().replace(/[^a-z0-9]/g, '-');
      const content = `---
skill: "${skill}"
category: "swe"
proficiency: "gap"
identified_from: "CLI gap check"
date_identified: ${new Date().toISOString().split('T')[0]}
tags: [skill/${tag}, skill/gap]
---

## Gap Context
- **How critical:** unknown — check JD
- **Adjacent skills I have:** (fill in)

## Plan to Close
- [ ] Research and assess
- [ ] Reframe existing experience if possible
`;
      fs.writeFileSync(filepath, content);
      console.log(`  → Created gap note: Skills/Gaps/${filename}`);
    }
  }
}

console.log(`\n${matchPct}% match ${parseFloat(matchPct) >= 95 ? '✅ PASS' : '⚠️  BELOW 95% THRESHOLD'}\n`);
