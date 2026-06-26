// NAV scroll
const nav=document.getElementById('navbar');
window.addEventListener('scroll',()=>{nav.classList.toggle('scrolled',scrollY>50)});

// NAV móvil (hamburguesa)
const navToggle=document.getElementById('navToggle');
if(navToggle){
  navToggle.addEventListener('click',()=>{
    const abierto=nav.classList.toggle('mobile-open');
    navToggle.setAttribute('aria-expanded',abierto?'true':'false');
  });
  document.querySelectorAll('.nav-links a').forEach(a=>{
    a.addEventListener('click',()=>{
      nav.classList.remove('mobile-open');
      navToggle.setAttribute('aria-expanded','false');
    });
  });
}

// Reveal on scroll
const io=new IntersectionObserver(entries=>{
  entries.forEach(e=>{if(e.isIntersecting)e.target.classList.add('in')});
},{threshold:.12});
document.querySelectorAll('.reveal,.rl,.rr').forEach(el=>io.observe(el));

// Counter animation
function animCount(el){
  const tgt=parseInt(el.dataset.target),dur=2200,s=performance.now();
  (function tick(t){
    const p=Math.min((t-s)/dur,1),ease=1-Math.pow(1-p,3);
    const v=Math.floor(ease*tgt);
    el.textContent=v>=1000?(v/1000).toFixed(v>=10000?0:1)+'K':v.toLocaleString('es-CO');
    if(p<1)requestAnimationFrame(tick);
  })(s);
}
const co=new IntersectionObserver(entries=>{
  entries.forEach(e=>{if(e.isIntersecting){animCount(e.target);co.unobserve(e.target)}});
},{threshold:.5});
document.querySelectorAll('.counter').forEach(el=>co.observe(el));

// Parallax hero bg
window.addEventListener('scroll',()=>{
  const bg=document.querySelector('.hero-bg');
  if(bg&&scrollY<innerHeight)bg.style.transform=`translateY(${scrollY*.2}px)`;
});
