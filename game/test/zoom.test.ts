import test from 'node:test';
import assert from 'node:assert/strict';
import { MAX_ZOOM, clampView, onBoard, pinched } from '../src/zoom.ts';

const one = { k: 1, x: 0, y: 0 };

test('what was between the two fingers stays between them', () => {
  const v = pinched(one, { x: 100, y: 200 }, { x: 200, y: 200 }, { x: 50, y: 200 }, { x: 250, y: 200 });
  assert.equal(v.k, 2);
  assert.deepEqual(onBoard({ x: 150, y: 200 }, v), { x: 150, y: 200 });
});

test('zoom stays between 1x and the limit, and the board keeps covering the screen', () => {
  assert.equal(pinched(one, { x: 0, y: 0 }, { x: 10, y: 0 }, { x: 0, y: 0 }, { x: 500, y: 0 }).k, MAX_ZOOM);
  assert.deepEqual(clampView(390, 700, { k: 0.5, x: 40, y: -9 }), { k: 1, x: 0, y: 0 });
  const v = clampView(390, 700, { k: 2, x: 50, y: -5000 });
  assert.deepEqual([v.x, v.y], [0, -840]);
});
