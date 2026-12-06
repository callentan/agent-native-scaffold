import test from 'node:test';
import assert from 'node:assert/strict';
import { fitTransform, framePoint, outsideTargets, modalMargins } from '../scripts/geometry.mjs';

const frame = { width: 1920, height: 1080 };

test('fit coordinates include letterboxing rather than the canvas origin', () => {
  const transform = fitTransform({
    canvas: { x: 48, y: 60, width: 1824, height: 945 },
    frame,
    scaling: 'scale-down',
  });
  assert.equal(transform.scale, 0.875);
  assert.deepEqual(framePoint(transform, { x: 1700, y: 901 }), { x: 1607.5, y: 848.375 });
});

test('actual-size and unknown fit modes are rejected before coordinates are used', () => {
  for (const scaling of ['min-zoom', 'unknown', undefined]) {
    assert.throws(() => fitTransform({
      canvas: { x: 0, y: 0, width: 960, height: 540 }, frame, scaling,
    }), /fit|scale-down/i);
  }
});

test('fit does not enlarge a small frame on a larger canvas', () => {
  const transform = fitTransform({
    canvas: { x: 10, y: 20, width: 2000, height: 1200 },
    frame: { width: 1000, height: 800 },
    scaling: 'scale-down',
  });
  assert.equal(transform.scale, 1);
  assert.deepEqual(framePoint(transform, { x: 0, y: 0 }), { x: 510, y: 220 });
});

test('invalid geometry and off-frame clicks fail rather than silently clamp', () => {
  for (const width of [0, -1, NaN, Infinity, '1920']) {
    assert.throws(() => fitTransform({
      canvas: { x: 0, y: 0, width, height: 945 }, frame, scaling: 'scale-down',
    }), /finite|positive|number/i);
  }
  const transform = fitTransform({
    canvas: { x: 0, y: 0, ...frame }, frame, scaling: 'scale-down',
  });
  assert.throws(() => framePoint(transform, { x: 1921, y: 0 }), /outside/i);
  assert.throws(() => framePoint(transform, { x: 0, y: -1 }), /outside/i);
});

test('outside-dismiss regions exclude the entire modal interior', () => {
  const regions = outsideTargets({
    frame, dialog: { x: 680, y: 380, width: 560, height: 320 },
  });
  assert.deepEqual(regions, [
    { name: 'top', x: 0, y: 0, width: 1920, height: 380 },
    { name: 'bottom', x: 0, y: 700, width: 1920, height: 380 },
    { name: 'left', x: 0, y: 380, width: 680, height: 320 },
    { name: 'right', x: 1240, y: 380, width: 680, height: 320 },
  ]);
  assert.equal(regions.reduce((sum, r) => sum + r.width * r.height, 0),
    1920 * 1080 - 560 * 320);
  assert.ok(regions.every(r =>
    !(1160 >= r.x && 1160 < r.x + r.width && 656 >= r.y && 656 < r.y + r.height)));
});

test('edge-aligned dialogs have no zero-area dismiss targets', () => {
  assert.deepEqual(outsideTargets({
    frame: { width: 100, height: 100 },
    dialog: { x: 0, y: 0, width: 50, height: 100 },
  }), [{ name: 'right', x: 50, y: 0, width: 50, height: 100 }]);
  assert.throws(() => outsideTargets({
    frame, dialog: { x: 1800, y: 0, width: 200, height: 300 },
  }), /inside/i);
});

test('a centered 960px modal fails the 80px SHUI outer-margin gate', () => {
  const result = modalMargins({
    frame, dialog: { x: 400, y: 60, width: 1120, height: 960 },
  });
  assert.equal(result.pass, false);
  assert.deepEqual(result.margins, { top: 60, right: 400, bottom: 60, left: 400 });
});

test('a centered 920px modal passes and measures every edge', () => {
  assert.deepEqual(modalMargins({
    frame, dialog: { x: 400, y: 80, width: 1120, height: 920 },
  }), {
    pass: true,
    minimum: 80,
    margins: { top: 80, right: 400, bottom: 80, left: 400 },
  });
  assert.throws(() => modalMargins({
    frame, dialog: { x: 400, y: 80, width: 1120, height: 920 }, minimum: -1,
  }), /nonnegative/i);
});

test('modal margin checks use the current viewport, not a universal 920px limit', () => {
  assert.equal(modalMargins({
    frame: { width: 1366, height: 768 },
    dialog: { x: 123, y: 80, width: 1120, height: 608 },
  }).pass, true);
  assert.equal(modalMargins({
    frame: { width: 1920, height: 800 },
    dialog: { x: 400, y: 80, width: 1120, height: 640 },
  }).pass, true);
  assert.equal(modalMargins({
    frame: { width: 2560, height: 1440 },
    dialog: { x: 720, y: 80, width: 1120, height: 1280 },
  }).pass, true);
  assert.throws(() => modalMargins({
    frame: { width: 1366, height: 768 },
    dialog: { x: 123, y: 80, width: 1120, height: 920 },
  }), /inside/i);
});
