import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
const html=await fs.readFile('dist/index.html','utf8');
assert.equal((html.match(/<h1[ >]/g)||[]).length,1,'Dokładnie jeden H1');
assert.ok(html.includes('ul. Mikołaja Kopernika 58 C'));
assert.ok(html.includes('tel:+48887788951'));
for(const id of ['miejsce','okazje','galeria','kontakt'])assert.ok(html.includes(`id="${id}"`),`Sekcja ${id}`);
for(const hit of html.matchAll(/href="#([^"]+)"/g))assert.ok(html.includes(`id="${hit[1]}"`),`Działający odnośnik #${hit[1]}`);
for(const hit of html.matchAll(/(?:src|href)="(\/(?:images|assets)\/[^"?#]+)"/g))await fs.access('dist'+hit[1]);
const ld=JSON.parse(html.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/)[1]);
assert.equal(ld['@graph'][0]['@type'],'EventVenue');
assert.equal(ld['@graph'][1].mainEntity.length,7);
assert.ok(!html.includes('<!--app-->'));
assert.ok(html.includes('Kompleksowa organizacja'));
assert.ok(html.includes('w Białymstoku'));
assert.ok(html.includes('hero-logo'));
assert.ok(html.includes('Przejdź do podsumowania'));
assert.ok(!html.includes('Przygotuj zapytanie SMS')); 
assert.ok(!html.includes('href="/wesela'));
console.log('OK: prerender, nagłówki, dane miejsca, 7 FAQ, sekcje, odnośniki i pliki.');

const canonical=html.match(/<link rel="canonical" href="([^"]+)"/);
assert.ok(canonical,'Canonical w zbudowanym HTML');
const sitemap=await fs.readFile('dist/sitemap.xml','utf8');
const robots=await fs.readFile('dist/robots.txt','utf8');
assert.ok(html.includes('content="index,follow,max-image-preview:large"'));
assert.ok(!html.includes('noindex'),'Strona główna może być indeksowana');
assert.ok(robots.includes('Allow: /')&&!robots.includes('Disallow: /'));
assert.ok(sitemap.includes('<loc>'+canonical[1]+'</loc>'));
assert.ok(robots.includes('Sitemap: '+canonical[1]+'sitemap.xml'));
assert.equal(ld['@graph'][0].url+'/',canonical[1]);
console.log('OK: indeksowanie, canonical, robots.txt, sitemap.xml i spójna domena.');

for (const filename of await fs.readdir('dist/images')) {
 if (!filename.endsWith('.webp')) continue;
 const bytes=await fs.readFile('dist/images/'+filename);
 assert.ok(bytes.length>12, 'Puste lub uszkodzone zdjęcie: '+filename);
 assert.equal(bytes.toString('ascii',0,4),'RIFF','Nagłówek obrazu: '+filename);
 assert.equal(bytes.toString('ascii',8,12),'WEBP','Format obrazu: '+filename);
 assert.equal(bytes.readUInt32LE(4)+8,bytes.length,'Pełny plik obrazu: '+filename);
}
console.log('OK: wszystkie pliki WebP są niepuste i mają poprawny nagłówek oraz rozmiar.');
