import { defineConfig } from 'vite';
import { viteSingleFile } from 'vite-plugin-singlefile';

// One self-contained HTML file: dist/index.html
export default defineConfig({ base: './', plugins: [viteSingleFile()] });
