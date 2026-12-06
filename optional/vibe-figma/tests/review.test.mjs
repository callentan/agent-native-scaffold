import test from 'node:test';
import assert from 'node:assert/strict';
import { mkdtemp, mkdir, writeFile, rm } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { spawnSync } from 'node:child_process';
import { validateReview, validateBundle } from '../scripts/validate.mjs';

function validReview() {
  return {
    schemaVersion: 2,
    verdict: 'verified',
    scope: {
      document: 'Local design fixture',
      inventory: ['home', 'viewer'],
      audited: ['home', 'viewer'],
      depth: 'state-and-component-family',
    },
    baseline: { shuiVersion: '1.37.0-next.2', theme: 'Dark', scale: 'S' },
    fonts: { primary: 'Siemens Sans', glyphsVerified: true, fallbacks: [] },
    layout: {
      mode: 'responsive',
      defaultPreview: { width: 1920, height: 1080 },
      rulesEvidence: ['local:auto-layout-constraints', 'local:breakpoint-policy'],
      viewports: [
        { id: 'preview', width: 1920, height: 1080 },
        { id: 'narrow-short', width: 1366, height: 768 },
        { id: 'wide-tall', width: 2560, height: 1440 },
      ].map(viewport => ({
        ...viewport,
        method: 'frame-resize',
        status: 'pass',
        auditedStates: ['home', 'viewer'],
        evidence: [`local:frame-resize:${viewport.id}`],
      })),
    },
    checks: [
      'component-provenance', 'shui-visuals', 'typography', 'responsive-layout', 'interaction',
      'accessibility-design', 'persistence',
    ].map(id => ({ id, status: 'pass', evidence: [`local:${id}:readback`] })),
    issues: [],
  };
}

test('complete review evidence permits the local release gate', () => {
  assert.deepEqual(validateReview(validReview()), { errors: [], releaseReady: true });
});

test('a default preview without real resize evidence is not release ready', () => {
  const review = validReview();
  delete review.layout;
  const result = validateReview(review);
  assert.equal(result.releaseReady, false);
  assert.ok(result.errors.some(error => /responsive|layout/i.test(error)));
});

test('one preview or width-only coverage cannot prove adaptive width and height', () => {
  const review = validReview();
  review.layout.viewports = review.layout.viewports.slice(0, 1);
  assert.equal(validateReview(review).releaseReady, false);
  review.layout.viewports = [
    { ...review.layout.viewports[0], id: 'preview' },
    { ...review.layout.viewports[0], id: 'narrow', width: 1366 },
    { ...review.layout.viewports[0], id: 'wide', width: 2560 },
  ];
  const result = validateReview(review);
  assert.ok(result.errors.some(error => /shorter/i.test(error)));
  assert.ok(result.errors.some(error => /taller/i.test(error)));
});

test('fitting a fixed frame cannot pass as a responsive frame-resize method', () => {
  const review = validReview();
  for (const viewport of review.layout.viewports) viewport.method = 'presentation-fit';
  const result = validateReview(review);
  assert.equal(result.releaseReady, false);
  assert.ok(result.errors.some(error => /presentation-fit|resize method/i.test(error)));
});

test('responsive acceptance has no fixed 1080p ceiling and honors an approved preview', () => {
  const review = validReview();
  review.layout.defaultPreview = { width: 1440, height: 900 };
  review.layout.viewports[0].width = 1440;
  review.layout.viewports[0].height = 900;
  review.layout.viewports[2].width = 5120;
  review.layout.viewports[2].height = 2160;
  assert.deepEqual(validateReview(review), { errors: [], releaseReady: true });
});

test('every declared viewport needs evidence and the full scoped state coverage', () => {
  const review = validReview();
  review.layout.viewports[1].auditedStates = ['home'];
  assert.ok(validateReview(review).errors.some(error => /viewer|state coverage/i.test(error)));
  review.layout.viewports[1].auditedStates = ['home', 'viewer'];
  review.layout.viewports[1].evidence = [];
  assert.ok(validateReview(review).errors.some(error => /evidence/i.test(error)));
  review.layout.viewports[1].evidence = ['local:resize'];
  review.layout.rulesEvidence = [];
  assert.ok(validateReview(review).errors.some(error => /rulesEvidence/i.test(error)));
});

test('a responsive pass cannot silently skip a planned ultrawide target', () => {
  const review = validReview();
  review.layout.viewports.push({
    id: 'ultrawide', width: 3440, height: 1440,
    method: 'unverified', status: 'unverified', auditedStates: [], evidence: [],
  });
  assert.equal(validateReview(review).releaseReady, false);
  review.verdict = 'verified-with-exceptions';
  review.checks.find(check => check.id === 'typography').status = 'exception';
  review.issues.push({
    id: 'font-review', severity: 'minor', status: 'exception',
    summary: 'Localized font decision pending.', owner: 'Product UX',
    evidence: ['local:font-review'],
  });
  assert.ok(validateReview(review).errors.some(error => /viewport.*unverified|unverified.*viewport/i.test(error)));
});

test('viewport dimensions, target IDs and state lists must be valid and unique', () => {
  for (const width of [0, -1, 1366.5, '1366', NaN, Infinity]) {
    const review = validReview();
    review.layout.viewports[1].width = width;
    assert.ok(validateReview(review).errors.some(error => /dimension|width|integer/i.test(error)));
  }
  const review = validReview();
  review.layout.viewports[1].id = 'preview';
  assert.ok(validateReview(review).errors.some(error => /duplicate/i.test(error)));
  review.layout.viewports[1].id = 'narrow-short';
  review.layout.viewports[1].auditedStates = ['home', 'viewer', 'viewer'];
  assert.ok(validateReview(review).errors.some(error => /duplicate/i.test(error)));
  review.layout.viewports[1].auditedStates = ['home', 'viewer', 'unknown'];
  assert.ok(validateReview(review).errors.some(error => /unknown|inventory/i.test(error)));
});

test('the preview itself must be tested rather than only alternate viewports', () => {
  const review = validReview();
  review.layout.viewports[0].width = 1921;
  assert.ok(validateReview(review).errors.some(error => /default preview/i.test(error)));
});

test('legacy review ledgers require explicit migration to responsive schema 2', () => {
  const review = validReview();
  review.schemaVersion = 1;
  assert.ok(validateReview(review).errors.some(error => /schemaVersion.*2/i.test(error)));
});

test('a linked-component badge alone cannot pass the review gate', () => {
  const review = validReview();
  review.checks = review.checks.filter(c => c.id === 'component-provenance');
  const result = validateReview(review);
  assert.equal(result.releaseReady, false);
  assert.ok(result.errors.some(e => /shui-visuals/.test(e)));
});

test('partial inventory and duplicate coverage cannot become a whole-file pass', () => {
  const review = validReview();
  review.scope.audited = ['home'];
  assert.equal(validateReview(review).releaseReady, false);
  review.scope.audited = ['home', 'home', 'viewer'];
  assert.ok(validateReview(review).errors.some(e => /duplicate/i.test(e)));
});

test('pass claims and repaired defects require separate evidence', () => {
  const review = validReview();
  review.checks[0].evidence = [];
  assert.equal(validateReview(review).releaseReady, false);
  review.checks[0].evidence = ['local:source'];
  review.issues = [{
    id: 'menu-surface', severity: 'major', status: 'fixed',
    summary: 'Replace raw menu chrome.', evidence: ['local:before'],
    retestEvidence: [],
  }];
  assert.equal(validateReview(review).releaseReady, false);
  review.issues[0].retestEvidence = ['local:after-reload', 'local:prototype'];
  assert.equal(validateReview(review).releaseReady, true);
});

test('unapproved font substitution remains an exception, not full compliance', () => {
  const review = validReview();
  review.fonts.fallbacks = [{ family: 'Noto Sans SC', approval: 'pending', evidence: [] }];
  assert.equal(validateReview(review).releaseReady, false);
  review.verdict = 'verified-with-exceptions';
  review.checks.find(c => c.id === 'typography').status = 'exception';
  review.issues.push({
    id: 'font-review', severity: 'major', status: 'exception',
    summary: 'Localized fallback awaits central UX approval.',
    owner: 'Product UX', evidence: ['local:glyph-test'],
  });
  assert.deepEqual(validateReview(review), { errors: [], releaseReady: false });
  review.fonts.fallbacks[0] = {
    family: 'Noto Sans SC', approval: 'approved', evidence: ['local:approval-record'],
  };
  review.fonts.glyphsVerified = false;
  review.verdict = 'verified';
  assert.equal(validateReview(review).releaseReady, false);
});

test('a declared exception needs an owner and cannot be an open blocker', () => {
  const review = validReview();
  review.verdict = 'verified-with-exceptions';
  review.checks[0].status = 'exception';
  review.issues = [{
    id: 'exception', severity: 'blocker', status: 'exception',
    summary: 'Unusable modal.', evidence: ['local:failure'],
  }];
  const result = validateReview(review);
  assert.equal(result.releaseReady, false);
  assert.ok(result.errors.some(e => /owner/i.test(e)));
  assert.ok(result.errors.some(e => /blocker/i.test(e)));
});

test('an exception verdict cannot conceal failed checks or uninspected states', () => {
  const review = validReview();
  review.verdict = 'verified-with-exceptions';
  review.checks[0].status = 'exception';
  review.issues = [{
    id: 'font-exception', severity: 'minor', status: 'exception',
    summary: 'Documented localized font decision.', owner: 'Product UX',
    evidence: ['local:exception'],
  }];
  review.scope.audited = ['home'];
  review.checks[1].status = 'fail';
  review.issues.push({
    id: 'modal-blocker', severity: 'blocker', status: 'open',
    summary: 'Dialog interior triggers dismissal.', evidence: ['local:click-through'],
  });
  const result = validateReview(review);
  assert.ok(result.errors.some(e => /inventoried|uninspected/i.test(e)));
  assert.ok(result.errors.some(e => /fail|unverified/i.test(e)));
  assert.ok(result.errors.some(e => /open blocker/i.test(e)));
});

test('a still-open issue cannot hide behind an unrelated owned exception', () => {
  const review = validReview();
  review.verdict = 'verified-with-exceptions';
  review.checks[0].status = 'exception';
  review.issues = [{
    id: 'owned-exception', severity: 'minor', status: 'exception',
    summary: 'Approved scope exception.', owner: 'Product UX', evidence: ['local:decision'],
  }, {
    id: 'unfixed-label', severity: 'minor', status: 'open',
    summary: 'Action label is truncated.', evidence: ['local:cropped-label'],
  }];
  assert.ok(validateReview(review).errors.some(e => /open issues/i.test(e)));
});

test('malformed, empty and wrong-type ledgers return diagnostics without crashing', () => {
  for (const input of [null, [], {}, { schemaVersion: 1, checks: 'pass' }]) {
    const result = validateReview(input);
    assert.ok(result.errors.length > 0);
    assert.equal(result.releaseReady, false);
  }
});

test('bundle validation detects broken and escaping local links', async t => {
  const root = await mkdtemp(join(tmpdir(), 'vibe-figma-test-'));
  t.after(() => rm(root, { recursive: true, force: true }));
  await writeFile(join(root, 'SKILL.md'),
    '---\nname: vibe-figma\ndescription: Use when designing in Figma with SHUI.\n---\n# Vibe Figma\n\n[Guide](references/guide.md)\n');
  let result = await validateBundle(root);
  assert.ok(result.errors.some(e => /guide\.md/.test(e)));
  await mkdir(join(root, 'references'));
  await writeFile(join(root, 'references', 'guide.md'), '# Guide\n\nRead on demand.\n');
  result = await validateBundle(root);
  assert.deepEqual(result.errors, []);
  await writeFile(join(root, 'references', 'guide.md'), '# Guide\n\n[Outside](../../secrets.txt)\n');
  result = await validateBundle(root);
  assert.ok(result.errors.some(e => /outside|escape/i.test(e)));
});

test('CLI has actionable nonzero exits for malformed and incomplete reviews', async t => {
  const root = await mkdtemp(join(tmpdir(), 'vibe-review-cli-'));
  t.after(() => rm(root, { recursive: true, force: true }));
  const file = join(root, 'review.json');
  const script = resolve(import.meta.dirname, '..', 'scripts', 'validate.mjs');
  await writeFile(file, '{bad-json');
  let result = spawnSync(process.execPath, [script, 'review', file], {
    cwd: root, encoding: 'utf8', shell: false,
  });
  assert.equal(result.status, 1);
  assert.match(result.stderr, /JSON|parse/i);
  const review = validReview();
  review.verdict = 'incomplete';
  await writeFile(file, JSON.stringify(review));
  result = spawnSync(process.execPath, [script, 'review', file, '--release'], {
    cwd: root, encoding: 'utf8', shell: false,
  });
  assert.equal(result.status, 2);
  assert.match(result.stdout, /"releaseReady": false/);
});
