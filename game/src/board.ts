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
/** The same two pictures, for the guidebook's map page. */
export const MAP_ART = { land: landUrl, water: waterUrl };
const land = load(landUrl), water = load(waterUrl);

export const waterFrame = (now: number) => (water.complete ? Math.floor(now / 140) % 16 : -1);
export function drawWater(ctx: CanvasRenderingContext2D, width: number, cell: number, frame: number) {
  ctx.imageSmoothingEnabled = false;
  if (frame >= 0) ctx.drawImage(water, (frame % 4) * 330, Math.floor(frame / 4) * 450, 330, 450, 0, SKY_CELLS * cell, width, ROWS * cell);
}

export const landReady = () => land.complete;
export function drawLand(ctx: CanvasRenderingContext2D, width: number, cell: number) {
  ctx.imageSmoothingEnabled = false;
  if (land.complete) ctx.drawImage(land, 0, 0, width, (ROWS + SKY_CELLS) * cell);
}
