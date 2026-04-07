const fs = require('fs');
const path = require('path');

const VAULT = process.env.OBSIDIAN_VAULT_PATH;
if (!VAULT) { console.error("Set OBSIDIAN_VAULT_PATH env var"); process.exit(1); }

const CANVAS_PATH = path.join(VAULT, 'skill-graph.canvas');
const INDEX_PATH  = path.join(VAULT, 'skill-index.json');

const ROLES = {
  'backend':        { color: '1', x: -400, y: -200 },
  'frontend':       { color: '4', x: 0,    y: -200 },
  'fullstack':      { color: '2', x: 400,  y: -200 },
  'swe':            { color: '6', x: 800,  y: -200 },
  'infrastructure': { color: '3', x: -400, y: 400  },
  'testing':        { color: '5', x: 0,    y: 400  },
  'domains':        { color: '0', x: 400,  y: 400  }
};

// Parse simple YAML frontmatter (handles inline arrays and quoted strings)
function parseFrontmatter(content) {
  const match = content.match(/^---\n([\s\S]*?)\n---/);
  if (!match) return {};
  const fm = {};
  for (const line of match[1].split('\n')) {
    const kv = line.match(/^(\w+):\s*(.+)/);
    if (!kv) continue;
    const [, key, val] = kv;
    const arrMatch = val.match(/^\[(.*)\]$/);
    if (arrMatch) {
      fm[key] = arrMatch[1].split(',').map(s => s.trim().replace(/^["']|["']$/g, ''));
    } else {
      fm[key] = val.replace(/^["']|["']$/g, '').trim();
    }
  }
  return fm;
}

// Extract bullet items from a markdown section by heading
function parseSection(content, heading) {
  const regex = new RegExp(`## ${heading}\\n([\\s\\S]*?)(?=\\n##|$)`);
  const match = content.match(regex);
  if (!match) return [];
  return match[1].split('\n')
    .map(l => l.replace(/^-\s*/, '').trim())
    .filter(Boolean);
}

const nodes = [], edges = [];
const roleNodes = {};
const skillIndex = {};
const roleCounters = {};

// Canvas role header nodes
for (const [role, cfg] of Object.entries(ROLES)) {
  const id = `role-${role}`;
  roleNodes[role] = id;
  roleCounters[role] = 0;
  nodes.push({ id, type: 'text', text: `## ${role.toUpperCase()}`,
    x: cfg.x, y: cfg.y, width: 280, height: 60, color: cfg.color });
}

const skillsRoot = path.join(VAULT, 'Skills');

if (fs.existsSync(skillsRoot)) {
  for (const dir of fs.readdirSync(skillsRoot, { withFileTypes: true }).filter(d => d.isDirectory())) {
    const isGapDir = dir.name === 'Gaps';

    for (const file of fs.readdirSync(path.join(skillsRoot, dir.name)).filter(f => f.endsWith('.md'))) {
      const filePath = `Skills/${dir.name}/${file}`;
      const content  = fs.readFileSync(path.join(skillsRoot, dir.name, file), 'utf8');
      const fm       = parseFrontmatter(content);
      const tags     = Array.isArray(fm.tags) ? fm.tags : (fm.tags ? [fm.tags] : []);
      const isGap    = isGapDir || tags.includes('skill/gap');

      // Index entry — this is what Claude reads instead of every individual skill file
      skillIndex[filePath] = {
        skill:        fm.skill || path.basename(file, '.md'),
        category:     fm.category || dir.name,
        proficiency:  fm.proficiency || 'unknown',
        tags,
        jd_keywords:  parseSection(content, 'JD keywords this covers'),
        is_gap:       isGap,
      };

      // Canvas nodes only for confirmed (non-gap) skills
      if (!isGap) {
        const role = (fm.category || dir.name).toLowerCase().replace('-', '');
        const cfg  = ROLES[role] || ROLES['swe'];
        const n    = roleCounters[role] ?? 0;
        roleCounters[role] = n + 1;
        const id   = `skill-${filePath.replace(/[^a-z0-9]/gi, '-')}`;
        const colOffset = (n % 3) * 220 - 220;
        const rowOffset = Math.floor(n / 3) * 120;

        nodes.push({ id, type: 'file', file: filePath,
          x: cfg.x + colOffset, y: cfg.y + 120 + rowOffset,
          width: 200, height: 80 });

        if (roleNodes[role]) {
          edges.push({ id: `e-${id}`, fromNode: roleNodes[role], toNode: id });
        }
      }
    }
  }
}

fs.writeFileSync(CANVAS_PATH, JSON.stringify({ nodes, edges }, null, 2));
fs.writeFileSync(INDEX_PATH,  JSON.stringify(skillIndex, null, 2));

const confirmed = Object.values(skillIndex).filter(s => !s.is_gap).length;
const gaps      = Object.values(skillIndex).filter(s => s.is_gap).length;
console.log(`Canvas updated  — ${nodes.length} nodes, ${edges.length} edges → ${CANVAS_PATH}`);
console.log(`Index  updated  — ${confirmed} confirmed skills, ${gaps} gaps → ${INDEX_PATH}`);
