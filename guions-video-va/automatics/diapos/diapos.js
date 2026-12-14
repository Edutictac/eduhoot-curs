// diapo(n, k): mostra la diapositiva n (1, 2…) i, dins, els elements data-f amb índex < k (tots si k no s'indica).
function diapo(n, k){
  document.querySelectorAll('section').forEach((s,i)=>{
    s.classList.toggle('on', i===n-1);
    if (i===n-1) s.querySelectorAll('[data-f]').forEach((e,j)=>e.classList.toggle('amagat', k!==undefined && j>=k));
  });
}
document.addEventListener('DOMContentLoaded',()=>{ const m=location.hash.match(/(\d+)(?:\.(\d+))?/); diapo(m?+m[1]:1, m&&m[2]!==undefined?+m[2]:undefined); });
