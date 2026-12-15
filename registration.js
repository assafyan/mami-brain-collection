(() => {
 'use strict';
 const formUrl='https://docs.google.com/forms/d/e/1FAIpQLScxGVTaisdaWABC0a5WUCx1BaNAwBP-TtzKn7W6IAt1u2F_mQ/viewform';
 let dismissed=false;
 function notice(){
  const box=document.createElement('aside');box.className='registration-note';box.setAttribute('aria-label','Optional registration');
  const text=document.createElement('p');text.textContent='Downloads are free. Please register before downloading to help us understand how MaMI is used. Registration is optional.';
  const actions=document.createElement('div');actions.className='registration-actions';
  const register=document.createElement('a');register.className='button';register.href=formUrl;register.target='_blank';register.rel='noopener noreferrer';register.textContent='Register';register.setAttribute('aria-label','Register (opens in a new tab)');
  const skip=document.createElement('button');skip.type='button';skip.className='button secondary';skip.textContent='Continue without registering';
  skip.addEventListener('click',()=>{dismissed=true;const area=box.parentElement;document.querySelectorAll('.registration-note').forEach(n=>n.remove());const next=area.querySelector('a[download],.collection-download,a[href^="downloads.html"],.download-button:not([disabled])');if(next)next.focus();});
  actions.append(register,skip);box.append(text,actions);return box;
 }
 function insert(){if(dismissed)return;
  const main=document.querySelector('main');if(main&&!main.querySelector(':scope > .registration-note'))main.prepend(notice());
  const dialog=document.querySelector('#download-choose');if(dialog&&dialog.querySelector('a[download]')&&!dialog.querySelector('.registration-note')){const title=dialog.querySelector('h2');if(title)title.after(notice());}
 }
 insert();new MutationObserver(insert).observe(document.body,{childList:true,subtree:true});
})();
