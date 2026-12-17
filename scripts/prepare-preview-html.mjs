import { readFile, writeFile } from 'node:fs/promises';

const directory = new URL('../dist/void-preview/browser/', import.meta.url);

const indexPath = new URL('index.html', directory);
const shellPath = new URL('app-shell.html', directory);

const html = await readFile(indexPath, 'utf8');

const viewportTags = html.match(
  /<meta\b[^>]*\bname\s*=\s*(?:"viewport"|'viewport'|viewport(?=\s|\/?>))[^>]*>/gi,
);

if (viewportTags?.length !== 1) {
  throw new Error('Expected exactly one viewport meta tag.');
}

if (/\bimagesrcset\s*=/i.test(html)) {
  throw new Error('Unexpected image preload in the shared HTML.');
}

const heroPreload = [
  '<link rel="preload"',
  'as="image"',
  'type="image/webp"',
  'imagesrcset="/assets/landing/branding/logo-320.webp 320w, /assets/landing/branding/logo-640.webp 640w, /assets/landing/branding/logo-1280.webp 1280w"',
  'imagesizes="(max-width: 43rem) calc(100vw - 3rem), 40rem"',
  'fetchpriority="high">',
].join(' ');

const viewport = viewportTags[0];

const landingHtml = html.replace(viewport, `${viewport}\n${heroPreload}`);

await writeFile(shellPath, html, 'utf8');
await writeFile(indexPath, landingHtml, 'utf8');

console.log('Preview HTML prepared:');
console.log('  index.html: shared fonts and hero image preload');
console.log('  app-shell.html: shared fonts only');
