import test from 'node:test';
import assert from 'node:assert/strict';
import { tmpdir } from 'node:os';
import { verifyLayout } from '../examples/verify-layout.mjs';

function options() {
  return {
    startUrl: 'https://www.figma.com/proto/example/demo?node-id=1-1&scaling=scale-down&content-scaling=fixed',
    frame: { width: 1920, height: 1080 },
    states: { base: '1:1', menu: '1:2', grid: '1:3', gridMenu: '1:4' },
    points: {
      openLayout: { x: 1296, y: 148 },
      chooseGrid: { x: 1380, y: 328 },
      chooseSingle: { x: 1380, y: 208 },
    },
    evidenceDirectory: tmpdir(),
    fitConfirmed: true,
  };
}

test('prototype example refuses unconfirmed fit before any browser access', async () => {
  const input = options();
  input.fitConfirmed = false;
  await assert.rejects(verifyLayout(null, input), /Confirm visible Fit/i);
  input.fitConfirmed = true;
  input.startUrl = input.startUrl.replace('scale-down', 'min-zoom');
  await assert.rejects(verifyLayout(null, input), /Confirm visible Fit/i);
});

test('prototype example rejects non-Figma targets and invalid node IDs before navigation', async () => {
  const input = options();
  input.startUrl = 'https://example.com/proto/demo?scaling=scale-down&content-scaling=fixed';
  await assert.rejects(verifyLayout(null, input), /authorized HTTPS Figma/i);
  input.startUrl = options().startUrl;
  input.states.grid = 'unknown';
  await assert.rejects(verifyLayout(null, input), /states\.grid/i);
});

test('prototype example rejects off-frame clicks and ambiguous evidence paths', async () => {
  const input = options();
  input.points.chooseGrid.x = 2500;
  await assert.rejects(verifyLayout(null, input), /outside the frame/i);
  input.points = options().points;
  input.evidenceDirectory = 'relative-evidence';
  await assert.rejects(verifyLayout(null, input), /absolute authorized/i);
});
