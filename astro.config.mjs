import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import { unified } from '@astrojs/markdown-remark';
import remarkBloques from './src/plugins/remark-bloques.mjs';

export default defineConfig({
  site: 'https://gremio.lamaltesa.dev',
  integrations: [sitemap()],
  markdown: { processor: unified({ remarkPlugins: [remarkBloques] }) },
  build: { format: 'directory' },
  // Astro 7 quita por defecto los espacios al estilo JSX y pega palabras entre elementos.
  compressHTML: true,
});
