(function(){
"use strict";
// Impostare a true solo dopo aver collegato il database in Vercel (variabili UPSTASH_/KV_).
var LEAD_ENABLED=false;
// URL dell'app web Google Apps Script (finisce con /exec). Vuoto = invio non attivo.
var ENDPOINT="https://script.google.com/macros/s/AKfycbxzo23eqVE4_pBIL5WEAyvQi_FdNqHRn_KCauAKXwtf7qkB99aSSPYH7ljF6FbcimliNg/exec";
var T={
it:{ck:"Questo sito usa cookie tecnici e, solo con il tuo consenso, contenuti esterni (Instagram) che possono profilare. Puoi cambiare scelta quando vuoi dal link Cookie in fondo alla pagina. <a href=\"/privacy/\">Privacy</a>",ok:"ACCETTA",no:"SOLO NECESSARI",cookie:"Cookie",
 h:"Prima di scaricare",p:"Tutte le risorse del sito sono scaricabili gratuitamente. Lascia i tuoi dati per tenerci in contatto.",n:"Nome",c:"Cognome",e:"Email",
 cons:"Acconsento a ricevere comunicazioni future da Cantàmmo a Gesù! Posso revocare il consenso in ogni momento.",go:"INVIA E SCARICA",skip:"Scarica senza lasciare i dati",err:"Controlla i campi e riprova.",srv:"Invio non riuscito. Riprova tra poco.",dl:"Scarica il file"},
en:{ck:"This site uses technical cookies and, only with your consent, external content (Instagram) that may profile you. You can change your choice any time from the Cookie link at the bottom of the page. <a href=\"/privacy/\">Privacy</a>",ok:"ACCEPT",no:"NECESSARY ONLY",cookie:"Cookie",
 h:"Before you download",p:"All the resources on the site are free to download. Leave your details to keep in touch.",n:"First name",c:"Last name",e:"Email",
 cons:"I agree to receive future communications from Cantàmmo a Gesù! I can withdraw my consent at any time.",go:"SEND AND DOWNLOAD",skip:"Download without leaving my details",err:"Check the fields and try again.",srv:"Could not send. Please try again shortly.",dl:"Download the file"},
es:{ck:"Este sitio usa cookies técnicas y, solo con tu consentimiento, contenidos externos (Instagram) que pueden crear perfiles. Podés cambiar tu elección cuando quieras desde el enlace Cookie al pie de la página. <a href=\"/privacy/\">Privacidad</a>",ok:"ACEPTAR",no:"SOLO NECESARIAS",cookie:"Cookie",
 h:"Antes de descargar",p:"Todos los recursos del sitio se pueden descargar gratis. Dejá tus datos para mantenernos en contacto.",n:"Nombre",c:"Apellido",e:"Email",
 cons:"Acepto recibir comunicaciones futuras de Cantàmmo a Gesù! Puedo retirar mi consentimiento en cualquier momento.",go:"ENVIAR Y DESCARGAR",skip:"Descargar sin dejar mis datos",err:"Revisá los campos e intentá de nuevo.",srv:"No se pudo enviar. Intentá de nuevo en un momento.",dl:"Descargar el archivo"}};
var L=(document.documentElement.lang||navigator.language||"it").slice(0,2);if(!T[L])L="it";var t=T[L];
function get(k){try{return localStorage.getItem(k)}catch(e){return null}}
function set(k,v){try{localStorage.setItem(k,v)}catch(e){}}
function el(tag,cls,html){var x=document.createElement(tag);if(cls)x.className=cls;if(html!=null)x.innerHTML=html;return x}
function loadIG(){if(document.getElementById("igjs"))return;var s=document.createElement("script");s.id="igjs";s.async=true;s.src="https://www.instagram.com/embed.js";document.body.appendChild(s)}
var bar;
function closeBar(){if(bar){bar.remove();bar=null}}
function showBar(){closeBar();bar=el("div","ckbar");bar.setAttribute("role","dialog");bar.setAttribute("aria-label","Cookie");
 bar.innerHTML='<p>'+t.ck+'</p><div class="ckbtns"><button type="button" class="ckno">'+t.no+'</button><button type="button" class="ckok">'+t.ok+'</button></div>';
 bar.querySelector(".ckok").onclick=function(){set("cag_cookie","all");closeBar();loadIG()};
 bar.querySelector(".ckno").onclick=function(){set("cag_cookie","necessary");closeBar()};
 document.body.appendChild(bar)}
function initCookies(){var c=get("cag_cookie");if(c==="all")loadIG();else if(!c)showBar();
 var f=document.querySelector("footer p");if(f){var a=el("a","ckl",t.cookie);a.href="#";a.onclick=function(ev){ev.preventDefault();showBar()};f.appendChild(document.createTextNode(" · "));f.appendChild(a)}}
function download(href){var a=document.createElement("a");a.href=href;a.target="_blank";a.rel="noopener";document.body.appendChild(a);a.click();a.remove()}
function modal(href){var o=el("div","ldov");o.setAttribute("role","dialog");o.setAttribute("aria-modal","true");
 o.innerHTML='<form class="ldbox" novalidate><h3>'+t.h+'</h3><p>'+t.p+'</p>'+
 '<label>'+t.n+'<input name="nome" autocomplete="given-name" required maxlength="80"></label>'+
 '<label>'+t.c+'<input name="cognome" autocomplete="family-name" required maxlength="80"></label>'+
 '<label>'+t.e+'<input name="email" type="email" autocomplete="email" required maxlength="160"></label>'+
 '<input name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">'+
 '<label class="chk"><input name="consent" type="checkbox" required><span>'+t.cons+'</span></label>'+
 '<p class="lderr" hidden></p><button type="submit" class="ldgo">'+t.go+'</button><button type="button" class="ldskip">'+t.skip+'</button></form>';
 (document.querySelector("dialog[open]")||document.body).appendChild(o);var f=o.querySelector("form"),er=o.querySelector(".lderr");f.nome.focus();
 function done(v){set("cag_lead",v);o.remove();download(href)}
 o.querySelector(".ldskip").onclick=function(){done("skip")};
 o.addEventListener("click",function(ev){if(ev.target===o)o.remove()});
 f.onsubmit=function(ev){ev.preventDefault();er.hidden=true;
  if(!f.nome.value.trim()||!f.cognome.value.trim()||!f.email.checkValidity()||!f.email.value||!f.consent.checked){er.textContent=t.err;er.hidden=false;return}
  var btn=f.querySelector(".ldgo");btn.disabled=true;
  fetch(ENDPOINT,{method:"POST",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify({nome:f.nome.value,cognome:f.cognome.value,email:f.email.value,website:f.website.value,consent:true,lang:L,file:href})})
  .then(function(r){return r.json().catch(function(){return{ok:false}})}).then(function(j){if(j&&j.ok)done("ok");else{btn.disabled=false;er.textContent=t.srv;er.hidden=false}})
  .catch(function(){btn.disabled=false;er.textContent=t.srv;er.hidden=false})}}
function initLead(){if(!ENDPOINT)return;if(!LEAD_ENABLED&&!/[?&]lead=1\b/.test(location.search))return;document.addEventListener("click",function(ev){var a=ev.target.closest&&ev.target.closest('a[href^="/scores/"]');if(!a||get("cag_lead"))return;ev.preventDefault();modal(a.getAttribute("href"))})}
function init(){initCookies();initLead()}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",init);else init();
})();
