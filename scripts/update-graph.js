const fs = require('fs');
const path = require('path');

const VAULT = process.env.OBSIDIAN_VAULT_PATH || path.join(__dirname, '..');
const CANVAS_PATH = path.join(VAULT, 'skill-graph.canvas');

// Role categories, canvas colors, and layout positions
const ROLES = {
  'backend':        { color: '1', x: -400, y: -200 },
  'frontend':       { color: '4', x: 0,    y: -200 },
  'fullstack':      { color: '2', x: 400,  y: -200 },
  'swe':            { color: '6', x: 800,  y: -200 },
  'infrastructure': { color: '3', x: -400, y: 400  },
  'testing':        { color: '5', x: 0,    y: 400  },
  'domains':        { color: '0', x: 400,  y: 400  }
};

// Map directory names to role categories
const DIR_TO_ROLE = {
  'backend': 'backend',
  'frontend': 'frontend',
  'full-stack': 'fullstack',
  'SWE-General': 'swe',
  'infrastructure': 'infrastructure',
  'testing': 'testing',
  'domains': 'domains'
};

function buildCanvas() {
  const nodes = [];
  const edges = [];
  let nodeId = 0;

  // Create role header nodes
  const roleNodes = {};
  for (const [role, cfg] of Object.entries(ROLES)) {
    const id = `role-${role}`;
    roleNodes[role] = id;
    nodes.push({
      id,
      type: 'text',
      text: `## ${role.toUpperCase()}`,
      x: cfg.x,
      y: cfg.y,
      width: 280,
      height: 60,
      color: cfg.color
    });
  }

  // Read skill files and create child nodes
  const skillsDir = path.join(VAULT, 'Skills');
  const dirs = fs.readdirSync(skillsDir, { withFileTypes: true });

  for (const dir of dirs.filter(d => d.isDirectory() && d.name !== 'Gaps')) {
    const role = DIR_TO_ROLE[dir.name];
    if (!role) continue;

    const cfg = ROLES[role];
    const files = fs.readdirSync(path.join(skillsDir, dir.name));

    for (const file of files.filter(f => f.endsWith('.md'))) {
      const id = `skill-${nodeId}`;
      const colOffset = (nodeId % 3) * 220 - 220;
      const rowOffset = Math.floor(nodeId / 3) * 120;

      nodes.push({
        id,
        type: 'file',
        file: `Skills/${dir.name}/${file}`,
        x: cfg.x + colOffset,
        y: cfg.y + 120 + rowOffset,
        width: 200,
        height: 80
      });

      edges.push({
        id: `e-${id}`,
        fromNode: roleNodes[role],
        toNode: id
      });

      nodeId++;
    }
  }

  // Add gap nodes (if any exist)
  const gapsDir = path.join(skillsDir, 'Gaps');
  if (fs.existsSync(gapsDir)) {
    const gapFiles = fs.readdirSync(gapsDir).filter(f => f.endsWith('.md'));
    if (gapFiles.length > 0) {
      const gapHeaderId = 'role-gaps';
      nodes.push({
        id: gapHeaderId,
        type: 'text',
        text: '## GAPS',
        x: 800,
        y: 400,
        width: 280,
        height: 60,
        color: '6'
      });

      for (const file of gapFiles) {
        const id = `gap-${nodeId}`;
        nodes.push({
          id,
          type: 'file',
          file: `Skills/Gaps/${file}`,
          x: 800 + (nodeId % 3) * 220 - 220,
          y: 520 + Math.floor(nodeId / 3) * 120,
          width: 200,
          height: 80
        });
        edges.push({ id: `e-${id}`, fromNode: gapHeaderId, toNode: id });
        nodeId++;
      }
    }
  }

  fs.writeFileSync(CANVAS_PATH, JSON.stringify({ nodes, edges }, null, 2));
  console.log(`Canvas updated: ${nodes.length} nodes, ${edges.length} edges`);
}

buildCanvas();
