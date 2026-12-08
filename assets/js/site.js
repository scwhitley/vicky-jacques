// Dialogs
document.querySelectorAll('[data-open]').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();const d=document.getElementById(b.dataset.open);d&&d.showModal()}));
document.querySelectorAll('dialog').forEach(d=>{d.querySelector('.x')?.addEventListener('click',()=>d.close());d.addEventListener('click',e=>{if(e.target===d)d.close()})});
// Forms: post to Netlify Forms when deployed, always show the thank-you
document.querySelectorAll('form.form').forEach(f=>f.addEventListener('submit',e=>{
  e.preventDefault();const data=new URLSearchParams(new FormData(f)).toString();
  fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:data}).catch(()=>{}).finally(()=>f.classList.add('sent'));
}));
// Mortgage calculator
document.querySelectorAll('.calc').forEach(c=>{
  const q=n=>c.querySelector(`[name=${n}]`),out=c.querySelector('output');
  const run=()=>{const P=+q('price').value*(1-(+q('down').value/100)),r=(+q('rate').value/100)/12,n=(+q('term').value)*12;
    const pi=r?P*r/(1-Math.pow(1+r,-n)):P/n;const tax=(+q('price').value*0.0105)/12,ins=110;
    out.textContent='$'+Math.round(pi+tax+ins).toLocaleString();c.querySelector('[data-pi]').textContent='$'+Math.round(pi).toLocaleString();};
  c.querySelectorAll('input,select').forEach(i=>i.addEventListener('input',run));run();
});
// Listing filters
document.querySelectorAll('[data-filter]').forEach(bar=>{
  const grid=document.querySelector(bar.dataset.filter);
  bar.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>{
    bar.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x===b));
    grid.querySelectorAll('.listing').forEach(l=>{l.style.display=(b.dataset.v==='all'||l.dataset.status===b.dataset.v||l.dataset.area===b.dataset.v)?'':'none'});
  }));
});
// Mobile nav
document.querySelector('.menu-btn')?.addEventListener('click',()=>document.body.classList.toggle('nav-open'));
