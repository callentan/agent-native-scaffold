import { mkdir } from 'node:fs/promises';
import { isAbsolute, join } from 'node:path';
import { fitTransform, framePoint } from '../scripts/geometry.mjs';

export async function verifyLayout(page, options) {
  const { startUrl, frame, states, points, evidenceDirectory, fitConfirmed } = options;
  const url = new URL(startUrl);
  if (url.protocol !== 'https:' || !['figma.com', 'www.figma.com'].includes(url.hostname) ||
      !url.pathname.startsWith('/proto/')) {
    throw new Error('Use an authorized HTTPS Figma prototype URL.');
  }
  if (!fitConfirmed || url.searchParams.get('scaling') !== 'scale-down' ||
      url.searchParams.get('content-scaling') !== 'fixed') {
    throw new Error('Confirm visible Fit width and height with fixed content before running.');
  }
  if (!isAbsolute(evidenceDirectory)) throw new Error('Use an absolute authorized evidence directory.');
  for (const name of ['base', 'menu', 'grid', 'gridMenu']) {
    if (typeof states?.[name] !== 'string' || !/^\d+[-:]\d+$/.test(states[name])) {
      throw new Error(`A measured Figma node ID is required for states.${name}.`);
    }
  }
  fitTransform({ canvas: { x: 0, y: 0, ...frame }, frame, scaling: 'scale-down' });
  for (const name of ['openLayout', 'chooseGrid', 'chooseSingle']) {
    framePoint(fitTransform({
      canvas: { x: 0, y: 0, ...frame }, frame, scaling: 'scale-down',
    }), points?.[name]);
  }
  const nodeId = id => id.replace(':', '-');
  const expectNode = id => page.waitForFunction(expected =>
    new URL(location.href).searchParams.get('node-id') === expected, nodeId(id), { timeout: 10000 });
  await mkdir(evidenceDirectory, { recursive: true });
  await page.goto(startUrl, { waitUntil: 'domcontentloaded' });
  await page.locator('canvas').waitFor({ state: 'visible' });
  await expectNode(states.base);
  async function click(point, expected) {
    const bounds = await page.locator('canvas').boundingBox();
    if (!bounds) throw new Error('The visible prototype canvas has no measured bounds.');
    const transform = fitTransform({ canvas: bounds, frame, scaling: 'scale-down' });
    const target = framePoint(transform, point);
    await page.mouse.move(target.x, target.y);
    await page.mouse.click(target.x, target.y);
    await expectNode(expected);
  }
  const gridEvidence = join(evidenceDirectory, 'grid.png');
  const menuEvidence = join(evidenceDirectory, 'grid-menu.png');
  await click(points.openLayout, states.menu);
  await click(points.chooseGrid, states.grid);
  await page.screenshot({ path: gridEvidence, scale: 'css' });
  await click(points.openLayout, states.gridMenu);
  await page.screenshot({ path: menuEvidence, scale: 'css' });
  await click(points.chooseSingle, states.base);
  return {
    navigation: 'pass',
    visualReview: 'required',
    evidence: [gridEvidence, menuEvidence],
    note: 'Inspect visible pixels and saved design properties before accepting compliance.',
  };
}
