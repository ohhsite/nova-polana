import fs from 'node:fs/promises';
import { render, site, faq } from '../.ssr/entry-server.js';
const raw=process.env.SITE_URL?.trim()||site.url||'https://nova-polana.pl';
let url='';
if(raw){const parsed=new URL(raw);if(parsed.protocol!=='https:'||parsed.pathname!=='/'||parsed.search||parsed.hash)throw Error('SITE_URL musi być adresem głównym domeny HTTPS, np. https://twoja-domena.pl');url=parsed.origin;}
if(!url)throw Error('Brak poprawnej domeny. Publikacja została zatrzymana, aby nie wygenerować blokady indeksowania.');
const template=await fs.readFile('dist/index.html','utf8');
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const title='Imprezy okolicznościowe Białystok — Nova Polana';
const description='Kompleksowa organizacja imprez okolicznościowych w Białymstoku. Wesela, poprawiny, urodziny i imprezy firmowe. Nova Polana, Kopernika 58 C. Tel. 887 788 951.';
const schema={'@context':'https://schema.org','@graph':[{'@type':'EventVenue',name:site.name,telephone:site.phoneHref,address:{'@type':'PostalAddress',streetAddress:site.address,addressLocality:site.city,addressCountry:'PL'},description,hasMap:site.maps,...(url?{'@id':url+'/#venue',url,image:url+'/images/wesele-1280.webp'}:{}),amenityFeature:['Namioty imprezowe','Grill','Miejsce na ognisko','Sauna','Jacuzzi','Atrakcje dla dzieci'].map(name=>({'@type':'LocationFeatureSpecification',name,value:true}))},{'@type':'FAQPage',mainEntity:faq.map(([name,text])=>({'@type':'Question',name,acceptedAnswer:{'@type':'Answer',text}}))},...(url?[{'@type':'WebSite','@id':url+'/#website',url,name:site.name,inLanguage:'pl-PL'}]:[])]};
const seo=`<title>${esc(title)}</title><meta name="description" content="${esc(description)}"><meta name="robots" content="${url?'index,follow,max-image-preview:large':'noindex,follow'}"><meta property="og:locale" content="pl_PL"><meta property="og:type" content="website"><meta property="og:site_name" content="${esc(site.name)}"><meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(description)}">${url?`<link rel="canonical" href="${url}/"><meta property="og:url" content="${url}/"><meta property="og:image" content="${url}/images/wesele-1280.webp"><meta name="twitter:card" content="summary_large_image">`:''}<link rel="icon" href="/favicon.svg" type="image/svg+xml"><script type="application/ld+json">${JSON.stringify(schema).replace(/</g,'\\u003c')}</script>`;
await fs.writeFile('dist/index.html',template.replace('<!--seo-->',seo).replace('<!--app-->',render('/')));
const errorSeo='<title>Nie znaleziono strony — Nova Polana</title><meta name="robots" content="noindex,follow">';
await fs.writeFile('dist/404.html',template.replace('<!--seo-->',errorSeo).replace('<!--app-->',render('/404/')));
await fs.writeFile('dist/robots.txt',`User-agent: *\n${url?'Allow: /':'Disallow: /'}\n${url?'Sitemap: '+url+'/sitemap.xml\n':''}`);
if(url)await fs.writeFile('dist/sitemap.xml',`<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>${esc(url)}/</loc></url></urlset>`);
else console.warn('Wersja demonstracyjna: noindex. Ustaw SITE_URL i zbuduj ponownie przed publikacją.');
console.log('Gotowa strona one page i strona 404.');
