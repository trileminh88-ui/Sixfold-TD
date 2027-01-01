// The painted board: 16 frames of deep evening water under one layer of grass, stone banks and scenery.
import landUrl from './map/land.webp?inline';
import waterUrl from './map/water.webp?inline';
import { ROWS } from './map.ts';

/** Scenery above the first row of the map, in cells (the art has 15 px per cell). */
export const SKY_CELLS = 32 / 15;

const load = (url: string) => {
  const img = new Image();
  img.src = url;
  return img;
};
const land = load(landUrl), water = load(waterUrl);

export function drawMap(ctx: CanvasRenderingContext2D, width: number, cell: number, now: number) {
  ctx.imageSmoothingEnabled = false;
  const frame = Math.floor(now / 140) % 16;
  if (water.complete) ctx.drawImage(water, (frame % 4) * 330, Math.floor(frame / 4) * 450, 330, 450, 0, SKY_CELLS * cell, width, ROWS * cell);
  if (land.complete) ctx.drawImage(land, 0, 0, width, (ROWS + SKY_CELLS) * cell);
}
