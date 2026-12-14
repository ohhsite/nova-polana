/* ===== Nova Polana – ustawienia ===== */
const NP = {
  email:   'novapolanagc@gmail.com',
  phone:   '+48 887 788 951',
  formKey: '',   // klucz Web3Forms (web3forms.com) – wtedy formularz wysyła maile sam; pusty = otwiera gotowego maila
};

/* menu */
(function(){
  const hdr=document.querySelector('.hdr'), nav=document.getElementById('nav'), b=document.querySelector('.burger');
  const onScroll=()=>hdr.classList.toggle('solid',scrollY>40); onScroll(); addEventListener('scroll',onScroll,{passive:true});
  if(b) b.addEventListener('click',()=>{const o=nav.classList.toggle('open');b.setAttribute('aria-expanded',o);});
  nav.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>{nav.classList.remove('open');b&&b.setAttribute('aria-expanded',false);}));
})();

/* pojawianie się */
(function(){
  const els=document.querySelectorAll('.rv');
  if(!('IntersectionObserver' in window)){els.forEach(e=>e.classList.add('in'));return;}
  const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}}),{threshold:.1});
  els.forEach(e=>io.observe(e));
})();

/* śnieg (strona choinek) */
(function(){
  const c=document.getElementById('snow'); if(!c||matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const x=c.getContext('2d'); let w,h,f=[];
  const rs=()=>{w=c.width=c.offsetWidth;h=c.height=c.offsetHeight;f=Array.from({length:Math.round(w/12)},()=>({x:Math.random()*w,y:Math.random()*h,r:1+Math.random()*3,s:.3+Math.random()*1,d:Math.random()*6}));};
  rs(); addEventListener('resize',rs);
  (function t(){x.clearRect(0,0,w,h);x.fillStyle='rgba(255,255,255,.75)';f.forEach(p=>{p.y+=p.s;p.x+=Math.sin((p.y+p.d*40)/60)*.4;if(p.y>h){p.y=-5;p.x=Math.random()*w;}x.beginPath();x.arc(p.x,p.y,p.r,0,7);x.fill();});requestAnimationFrame(t);})();
})();

/* galeria */
(function(){
  const g=document.querySelector('.gal'), d=document.getElementById('lb'); if(!g||!d) return;
  const items=[...g.querySelectorAll('button')], img=d.querySelector('img'), cap=d.querySelector('p'); let i=0;
  const show=n=>{i=(n+items.length)%items.length;const b=items[i];img.src=b.dataset.full;img.alt=b.dataset.alt;cap.textContent=b.dataset.alt;};
  items.forEach((b,n)=>b.addEventListener('click',()=>{show(n);d.showModal();}));
  d.querySelector('.x').onclick=()=>d.close(); d.querySelector('.pv').onclick=()=>show(i-1); d.querySelector('.nx').onclick=()=>show(i+1);
  d.addEventListener('click',e=>{if(e.target===d)d.close();});
  d.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1);});
})();

/* formularz zapytania */
(function(){
  const f=document.getElementById('askForm'); if(!f) return;
  const msg=document.getElementById('askMsg'), TO=NP.email;
  const q=new URLSearchParams(location.search).get('temat'); if(q&&f.elements.Temat){[...f.elements.Temat.options].forEach(o=>{if(o.value===q)o.selected=true;});}
  const show=(t,ok)=>{msg.hidden=false;msg.className='sf-msg '+(ok?'ok':'err');msg.innerHTML=t;};
  const body=()=>['Imię i nazwisko','Telefon','email','Temat','Termin','Liczba gości','Wiadomość']
    .filter(n=>f.elements[n]).map(n=>(n==='email'?'E-mail':n)+': '+(f.elements[n].value||'–')).join('\n');
  const mailto=()=>'mailto:'+TO+'?subject='+encodeURIComponent('Zapytanie ze strony – '+f.elements.Temat.value)+'&body='+encodeURIComponent('Dzień dobry,\n\n'+body()+'\n\nWyrażam zgodę na kontakt w sprawie zapytania.');
  f.addEventListener('submit',async e=>{
    e.preventDefault();
    if(!f.checkValidity()){f.reportValidity();return;}
    if(f.elements.botcheck.checked) return;
    if(!NP.formKey){
      const link=mailto(); location.href=link;
      show('Otworzyliśmy gotową wiadomość w Twojej poczcie – wystarczy kliknąć „Wyślij”. Nie otworzyła się? <a href="'+link+'">Kliknij tutaj</a> albo zadzwoń: <a href="tel:+48887788951">887 788 951</a>.',true);
      return;
    }
    const b=f.querySelector('button[type=submit]'); b.disabled=true; b.textContent='Wysyłanie…';
    const ac=new AbortController(), t=setTimeout(()=>ac.abort(),20000);
    try{
      const d=new FormData(f); d.append('access_key',NP.formKey); d.append('subject','Zapytanie ze strony – '+f.elements.Temat.value); d.append('replyto',f.elements.email.value);
      const r=await fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Accept':'application/json'},body:d,signal:ac.signal});
      const j=await r.json().catch(()=>({}));
      if(!r.ok||!j.success) throw new Error(j.message||r.status);
      f.reset(); f.hidden=true; show('Dziękujemy! Wiadomość dotarła – odezwiemy się najszybciej, jak to możliwe.',true);
    }catch(err){
      show('Nie udało się wysłać formularza automatycznie. <a href="'+mailto()+'">Wyślij wiadomość mailem</a> (treść uzupełni się sama) albo zadzwoń: <a href="tel:+48887788951">887 788 951</a>.',false);
    }finally{clearTimeout(t);b.disabled=false;b.textContent='Wyślij zapytanie';}
  });
})();
