import { readFile, readdir, realpath, stat } from 'node:fs/promises';
import { dirname, extname, isAbsolute, relative, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const requiredChecks = [
  'component-provenance', 'shui-visuals', 'typography', 'responsive-layout', 'interaction',
  'accessibility-design', 'persistence',
];
const text = value => typeof value === 'string' && value.trim().length > 0;
const object = value => value !== null && typeof value === 'object' && !Array.isArray(value);
const stringList = value => Array.isArray(value) && value.every(text);
const proof = value => stringList(value) && value.length > 0;
const unique = list => new Set(list).size === list.length;
const viewportSize = value => object(value) &&
  Number.isSafeInteger(value.width) && value.width > 0 &&
  Number.isSafeInteger(value.height) && value.height > 0;

export function validateReview(review) {
  const errors = [];
  const bad = message => errors.push(message);
  if (!object(review)) return { errors: ['The review must be an object.'], releaseReady: false };
  if (review.schemaVersion !== 2) bad('schemaVersion must be 2; migrate older reviews to the current template.');
  if (!['incomplete', 'verified-with-exceptions', 'verified'].includes(review.verdict)) {
    bad('verdict must be incomplete, verified-with-exceptions, or verified.');
  }
  const scope = object(review.scope) ? review.scope : {};
  const inventory = stringList(scope.inventory) ? scope.inventory : [];
  const audited = stringList(scope.audited) ? scope.audited : [];
  if (!text(scope.document)) bad('scope.document is required.');
  if (!text(scope.depth)) bad('scope.depth must state the inspection depth.');
  if (!stringList(scope.inventory)) bad('scope.inventory must be a string array.');
  if (!stringList(scope.audited)) bad('scope.audited must be a string array.');
  if (!unique(inventory) || !unique(audited)) bad('Coverage contains duplicate state IDs.');
  if (audited.some(id => !inventory.includes(id))) bad('Audited states must exist in the inventory.');
  const complete = inventory.length > 0 && inventory.every(id => audited.includes(id));
  const baseline = object(review.baseline) ? review.baseline : {};
  for (const name of ['shuiVersion', 'theme', 'scale']) {
    if (!text(baseline[name])) bad(`baseline.${name} is required.`);
  }
  const checks = Array.isArray(review.checks) ? review.checks : [];
  if (!Array.isArray(review.checks)) bad('checks must be an array.');
  for (const id of requiredChecks) {
    if (checks.filter(check => object(check) && check.id === id).length !== 1) {
      bad(`Exactly one ${id} check is required.`);
    }
  }
  for (const check of checks) {
    if (!object(check)) {
      bad('Each check must be an object.');
      continue;
    }
    if (!requiredChecks.includes(check.id)) bad(`Unknown check: ${check.id}.`);
    if (!['pass', 'fail', 'unverified', 'exception'].includes(check.status)) {
      bad(`Invalid status for ${check.id}.`);
    }
    if (!stringList(check.evidence)) bad(`${check.id} evidence must be a string array.`);
    if (['pass', 'fail', 'exception'].includes(check.status) && !proof(check.evidence)) {
      bad(`${check.id} needs evidence for its ${check.status} claim.`);
    }
  }
  const layout = object(review.layout) ? review.layout : {};
  if (layout.mode !== 'responsive') bad('layout.mode must be responsive; preview dimensions are not layout limits.');
  if (!viewportSize(layout.defaultPreview)) {
    bad('layout.defaultPreview dimensions must be positive integer viewport pixels.');
  }
  if (!stringList(layout.rulesEvidence)) bad('layout.rulesEvidence must be a string array.');
  const viewports = Array.isArray(layout.viewports) ? layout.viewports : [];
  if (!Array.isArray(layout.viewports)) bad('layout.viewports must be an array.');
  const viewportIds = viewports.filter(object).map(viewport => viewport.id);
  if (!unique(viewportIds)) bad('Viewport targets contain duplicate IDs.');
  const sizes = viewports.filter(viewportSize).map(viewport => `${viewport.width}x${viewport.height}`);
  if (!unique(sizes)) bad('Viewport targets contain duplicate dimensions.');
  for (const viewport of viewports) {
    if (!object(viewport)) {
      bad('Each viewport target must be an object.');
      continue;
    }
    if (!text(viewport.id)) bad('Each viewport target needs an ID.');
    if (!viewportSize(viewport)) bad(`${viewport.id} dimensions must be positive integers.`);
    if (!['frame-resize', 'breakpoint-variant', 'presentation-fit', 'unverified'].includes(viewport.method)) {
      bad(`Invalid viewport resize method: ${viewport.id}.`);
    }
    if (!['pass', 'fail', 'unverified'].includes(viewport.status)) bad(`Invalid viewport status: ${viewport.id}.`);
    const auditedStates = stringList(viewport.auditedStates) ? viewport.auditedStates : [];
    if (!stringList(viewport.auditedStates)) bad(`${viewport.id} auditedStates must be a string array.`);
    if (!unique(auditedStates)) bad(`${viewport.id} state coverage contains duplicate IDs.`);
    if (auditedStates.some(id => !inventory.includes(id))) bad(`${viewport.id} includes states outside the inventory.`);
    if (!stringList(viewport.evidence)) bad(`${viewport.id} evidence must be a string array.`);
    if (['pass', 'fail'].includes(viewport.status) && !proof(viewport.evidence)) {
      bad(`${viewport.id} needs evidence for its viewport ${viewport.status} claim.`);
    }
    if (viewport.status === 'pass') {
      if (!['frame-resize', 'breakpoint-variant'].includes(viewport.method)) {
        bad(`${viewport.id}: ${viewport.method} is not a responsive resize method.`);
      }
      const missing = inventory.filter(id => !auditedStates.includes(id));
      if (missing.length) bad(`${viewport.id} is missing state coverage: ${missing.join(', ')}.`);
    }
  }
  const layoutClaimed = checks.some(check => object(check) &&
    check.id === 'responsive-layout' && check.status === 'pass') ||
    ['verified', 'verified-with-exceptions'].includes(review.verdict);
  if (layoutClaimed) {
    if (!proof(layout.rulesEvidence)) bad('Responsive acceptance needs layout.rulesEvidence.');
    if (!viewports.length || viewports.some(viewport => !object(viewport) || viewport.status !== 'pass')) {
      bad('All declared viewport targets must pass; failed or unverified viewport checks require an incomplete verdict.');
    }
    if (viewportSize(layout.defaultPreview)) {
      const preview = layout.defaultPreview;
      const validSizes = viewports.filter(viewportSize);
      if (!validSizes.some(viewport => viewport.width === preview.width && viewport.height === preview.height)) {
        bad('The default preview itself needs a tested viewport target.');
      }
      for (const [dimension, direction, label] of [
        ['width', -1, 'narrower'], ['width', 1, 'wider'],
        ['height', -1, 'shorter'], ['height', 1, 'taller'],
      ]) {
        if (!validSizes.some(viewport => direction * (viewport[dimension] - preview[dimension]) > 0)) {
          bad(`Responsive acceptance needs a ${label} viewport than the default preview.`);
        }
      }
    }
  }
  const fonts = object(review.fonts) ? review.fonts : {};
  if (!text(fonts.primary)) bad('fonts.primary is required.');
  if (typeof fonts.glyphsVerified !== 'boolean') bad('fonts.glyphsVerified must be boolean.');
  const fallbacks = Array.isArray(fonts.fallbacks) ? fonts.fallbacks : [];
  if (!Array.isArray(fonts.fallbacks)) bad('fonts.fallbacks must be an array.');
  for (const font of fallbacks) {
    if (!object(font) || !text(font.family) ||
        !['pending', 'approved', 'rejected'].includes(font.approval) ||
        !stringList(font.evidence)) {
      bad('Each fallback needs family, approval, and evidence fields.');
    } else if (font.approval === 'approved' && !proof(font.evidence)) {
      bad(`${font.family} approval needs evidence.`);
    }
  }
  const fontsReady = fonts.primary === 'Siemens Sans' && fonts.glyphsVerified === true &&
    fallbacks.every(font => object(font) && font.approval === 'approved' && proof(font.evidence));
  const issues = Array.isArray(review.issues) ? review.issues : [];
  if (!Array.isArray(review.issues)) bad('issues must be an array.');
  const issueIds = issues.filter(object).map(issue => issue.id);
  if (!unique(issueIds)) bad('Issues contain duplicate IDs.');
  for (const issue of issues) {
    if (!object(issue)) {
      bad('Each issue must be an object.');
      continue;
    }
    if (!text(issue.id) || !text(issue.summary)) bad('Each issue needs an ID and summary.');
    if (!['blocker', 'major', 'minor'].includes(issue.severity)) bad(`Invalid severity: ${issue.id}.`);
    if (!['open', 'fixed', 'exception'].includes(issue.status)) bad(`Invalid issue status: ${issue.id}.`);
    if (!proof(issue.evidence)) bad(`${issue.id} needs original observation evidence.`);
    if (issue.status === 'fixed' && !proof(issue.retestEvidence)) {
      bad(`${issue.id} needs retestEvidence before it can be fixed.`);
    }
    if (issue.status === 'exception' && !text(issue.owner)) bad(`${issue.id} exception needs an owner.`);
    if (issue.status === 'exception' && issue.severity === 'blocker') {
      bad(`${issue.id} is a blocker and cannot be waived as an exception.`);
    }
  }
  const anyException = checks.some(check => object(check) && check.status === 'exception') ||
    issues.some(issue => object(issue) && issue.status === 'exception');
  if (anyException && review.verdict === 'verified') bad('Exceptions prevent a clean verified verdict.');
  if (review.verdict === 'verified-with-exceptions') {
    if (!complete) bad('An exception verdict still requires every inventoried state to be audited.');
    if (checks.some(check => !object(check) || ['fail', 'unverified'].includes(check.status))) {
      bad('Failed or unverified checks require an incomplete verdict.');
    }
    if (issues.some(issue => object(issue) &&
        issue.status === 'open' && issue.severity === 'blocker')) {
      bad('An open blocker requires an incomplete verdict.');
    }
    if (issues.some(issue => object(issue) && issue.status === 'open')) {
      bad('Open issues must be fixed or explicitly triaged before an exception verdict.');
    }
    if (!anyException) bad('verified-with-exceptions must name an actual exception.');
    if (!issues.some(issue => object(issue) && issue.status === 'exception')) {
      bad('Every exception verdict needs an owned issue record.');
    }
    if (!fontsReady && !checks.some(check => object(check) &&
        check.id === 'typography' && check.status === 'exception')) {
      bad('Unresolved fonts require an explicit typography exception.');
    }
  }
  if (review.verdict === 'verified') {
    if (!complete) bad('A verified verdict requires every inventoried state to be audited.');
    if (checks.some(check => !object(check) || check.status !== 'pass')) {
      bad(`A verified verdict requires all ${requiredChecks.length} checks to pass.`);
    }
    if (!fontsReady) bad('A verified verdict requires approved SHUI fonts and verified glyphs.');
    if (issues.some(issue => !object(issue) || issue.status !== 'fixed')) {
      bad('Open issues or exceptions prevent a verified verdict.');
    }
  }
  return { errors, releaseReady: errors.length === 0 && review.verdict === 'verified' };
}

function inside(root, path) {
  const part = relative(root, path);
  return part !== '..' && !part.startsWith('..\\') && !part.startsWith('../') && !isAbsolute(part);
}

export async function validateBundle(directory) {
  const root = await realpath(directory);
  const errors = [];
  const files = [];
  async function walk(path) {
    for (const entry of await readdir(path, { withFileTypes: true })) {
      const full = resolve(path, entry.name);
      if (entry.isSymbolicLink()) {
        errors.push(`Symlinks are not portable: ${relative(root, full)}.`);
      } else if (entry.isDirectory()) {
        await walk(full);
      } else {
        files.push(full);
      }
    }
  }
  await walk(root);
  const entryPath = resolve(root, 'SKILL.md');
  if (!files.includes(entryPath)) return { errors: ['SKILL.md is missing.'], files: files.length };
  const entry = await readFile(entryPath, 'utf8');
  const frontmatter = entry.match(/^---\r?\n([\s\S]*?)\r?\n---(?:\r?\n|$)/);
  if (!frontmatter) {
    errors.push('SKILL.md requires YAML frontmatter.');
  } else {
    const metadata = Object.fromEntries(frontmatter[1].split(/\r?\n/).map(line => {
      const split = line.indexOf(':');
      return [line.slice(0, split).trim(), line.slice(split + 1).trim()];
    }));
    if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(metadata.name || '')) errors.push('Invalid skill name.');
    if (!metadata.description?.startsWith('Use when')) errors.push('Description must start with Use when.');
    if (frontmatter[1].length > 1024) errors.push('Frontmatter exceeds 1024 characters.');
  }
  const words = entry.match(/\S+/g)?.length || 0;
  if (words > 500) errors.push(`SKILL.md exceeds the 500-word entry budget: ${words}.`);
  for (const path of files) {
    if (!['.md', '.mjs', '.js', '.json', '.txt'].includes(extname(path))) continue;
    const content = await readFile(path, 'utf8');
    if (/[^\x00-\x7f]/.test(content)) errors.push(`Non-ASCII text needs review: ${relative(root, path)}.`);
    if (extname(path) !== '.md') continue;
    for (const match of content.matchAll(/\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)/g)) {
      const href = match[1];
      if (/^(?:https?:|mailto:|#)/.test(href)) continue;
      const target = resolve(dirname(path), decodeURIComponent(href.split('#')[0]));
      if (!inside(root, target)) {
        errors.push(`Link escapes outside the bundle: ${href}.`);
        continue;
      }
      try {
        await stat(target);
      } catch (error) {
        if (error.code !== 'ENOENT') throw error;
        errors.push(`Broken local link in ${relative(root, path)}: ${href}.`);
      }
    }
  }
  return { errors, files: files.length, entryWords: words };
}

async function main(args) {
  const [mode, input, ...flags] = args;
  if (!['bundle', 'review'].includes(mode) || flags.some(flag => flag !== '--release')) {
    throw new Error('Usage: node validate.mjs bundle [directory] | review <file.json> [--release]');
  }
  if (mode === 'bundle' && flags.length) throw new Error('--release applies to reviews only.');
  if (mode === 'review' && !input) throw new Error('A review JSON file is required.');
  const result = mode === 'bundle'
    ? await validateBundle(resolve(input || resolve(dirname(fileURLToPath(import.meta.url)), '..')))
    : validateReview(JSON.parse(await readFile(resolve(input), 'utf8')));
  console.log(JSON.stringify(result, null, 2));
  if (result.errors.length) process.exitCode = 1;
  else if (flags.includes('--release') && !result.releaseReady) process.exitCode = 2;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  main(process.argv.slice(2)).catch(error => {
    console.error(`vibe-figma: ${error.message}`);
    process.exitCode = 1;
  });
}
