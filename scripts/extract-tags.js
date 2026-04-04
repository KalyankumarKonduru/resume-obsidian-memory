#!/usr/bin/env node
/**
 * extract-tags.js
 * Reads all skill notes under Skills/ and prints every unique tag.
 * Usage: node scripts/extract-tags.js
 */

const fs = require('fs');
const path = require('path');

const VAULT = process.env.OBSIDIAN_VAULT_PATH || path.join(__dirname, '..');
const SKILLS_DIR = path.join(VAULT, 'Skills');

function extractTags(dir) {
  const tags = new Set();
  const entries = fs.readdirSync(dir, { withFileTypes: true });

  for (const entry of entries) {
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      extractTags(fullPath).forEach(t => tags.add(t));
    } else if (entry.name.endsWith('.md')) {
      const content = fs.readFileSync(fullPath, 'utf8');
      const match = content.match(/tags:\s*\[([^\]]+)\]/);
      if (match) {
        match[1].split(',').map(t => t.trim()).forEach(t => tags.add(t));
      }
    }
  }
  return tags;
}

const allTags = extractTags(SKILLS_DIR);
const sorted = [...allTags].sort();

console.log(`\n=== ${sorted.length} unique tags in vault ===\n`);
sorted.forEach(t => console.log(`  ${t}`));
console.log();
