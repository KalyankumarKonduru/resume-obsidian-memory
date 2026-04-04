const fs = require('fs');
const path = require('path');

const VAULT = process.env.OBSIDIAN_VAULT_PATH;
const CANVAS_PATH = path.join(VAULT, 'skill-graph.canvas');

// Role categories and their colors in the canvas
const ROLES = {
  'backend': { color: '1', x: -400 },
  'frontend': { color: '4', x: 0 },
  'fullstack': { color: '2', x: 400 },
  'swe': { color: '6', x: 800 }
};

function buildCanvas() {
  const nodes = [];
  const edges = [];
  let nodeId = 0;

  // Role header nodes
  const roleNodes = {};
  for (const [role, cfg] of Object.entries(ROLES)) {
    const id = `role-${role}`;
    roleNodes[role] = id;
    nodes.push({
      id, type: 'text',
      text: `## ${role.toUpperCase()}`,
      x: cfg.x, y: -200, width: 300, height: 60,
      color: cfg.color
    });
  }

  // Read skill files and create child nodes
  const skillDirs = fs.readdirSync(path.join(VAULT, 'Skills'), { withFileTypes: true });
  for (const dir of skillDirs.filter(d => d.isDirectory())) {
    const files = fs.readdirSync(path.join(VAULT, 'Skills', dir.name));
    for (const file of files.filter(f => f.endsWith('.md'))) {
      const content = fs.readFileSync(
        path.join(VAULT, 'Skills', dir.name, file), 'utf8');
      const match = content.match(/category:\s*"(\w+)"/);
      if (!match) continue;
      const role = match[1];
      const cfg = ROLES[role];
      if (!cfg) continue;
      const id = `skill-${nodeId++}`;
      nodes.push({
        id, type: 'file',
        file: `Skills/${dir.name}/${file}`,
        x: cfg.x + (nodeId % 3) * 220 - 220,
        y: (Math.floor(nodeId / 3)) * 120,
        width: 200, height: 80
      });
      edges.push({ id: `e-${id}`, fromNode: roleNodes[role], toNode: id });
    }
  }

  fs.writeFileSync(CANVAS_PATH, JSON.stringify({ nodes, edges }, null, 2));
  console.log(`Canvas updated: ${nodes.length} nodes, ${edges.length} edges`);
}

buildCanvas();