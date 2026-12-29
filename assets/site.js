const byId=id=>document.getElementById(id);
const menu=byId('menu'),nav=byId('nav'),toggle=byId('toggle'),choices=byId('choices');
function dropdown(open){
  toggle.setAttribute('aria-expanded',String(open));
  choices.hidden=!open;
}
function mobile(open){
  menu.setAttribute('aria-expanded',String(open));
  nav.classList.toggle('open',open);
  dropdown(false);
}
menu.onclick=()=>mobile(!nav.classList.contains('open'));
toggle.onclick=()=>dropdown(choices.hidden);
for(const type of ['click','focusin'])document.addEventListener(type,event=>{
  if(!event.target.closest('.drop'))dropdown(false);
  if(!event.target.closest('nav,#menu'))mobile(false);
});
document.addEventListener('keydown',event=>{
  if(event.key!=='Escape')return;
  if(!choices.hidden){ dropdown(false);toggle.focus() }
  else if(nav.classList.contains('open')){mobile(false);menu.focus()}
});
const form=document.querySelector('form');
if(form){
  const choice=byId(new URLSearchParams(location.search).get('service'));
  if(choice?.tagName==='OPTION')choice.selected=true;
  const send=byId('submit'),draft=byId('draft'),message=form.elements.requirements;
  const direct=false;
  send.disabled=false;
  form.oninput=()=>{
    message.setCustomValidity(message.value.trim()?'':'Please describe your requirements.');
    draft.hidden=true;
  };
  if(!direct){
    byId('notice').textContent='This opens a draft in your email app. Review it and press Send there. Please leave out confidential details.';
    send.textContent='Prepare email';
    form.onsubmit=event=>{
      event.preventDefault();
      const d=Object.fromEntries(new FormData(form));
      const body=['Name: '+d.name,'Business email: '+d.email,'Company: '+d.company,'Service: '+d.service,'',d.requirements].join('\n');
      draft.querySelector('textarea').value=body;
      draft.hidden=false;
      location.href='mailto:info@levionresources.com?subject='+encodeURIComponent('Inquiry about '+d.service)+'&body='+encodeURIComponent(body);
    };
  }
}
