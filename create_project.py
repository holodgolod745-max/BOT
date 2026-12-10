#!/usr/bin/env python3
"""Создаёт весь проект Nebula Link в папке nebula-link.
Запуск: python create_project.py"""
import os

ROOT = "nebula-link"
FILES = {
    "package.json": r'''{
  "name": "nebula-link",
  "version": "1.0.0",
  "private": true,
  "dependencies": {
    "@capacitor/android": "^6.1.2",
    "@capacitor/cli": "^6.1.2",
    "@capacitor/core": "^6.1.2",
    "@capacitor/filesystem": "^6.0.1",
    "@capacitor/share": "^6.0.2",
    "@capacitor-community/bluetooth-le": "^6.1.0"
  }
}
''',
    "capacitor.config.json": r'''{
  "appId": "com.nebula.link",
  "appName": "Nebula Link",
  "webDir": "www",
  "android": { "backgroundColor": "#05060a" }
}
''',
    ".gitignore": r'''node_modules
android
''',
    "README.md": r'''# Nebula Link
1. Создайте репозиторий на GitHub и загрузите все файлы этого архива (включая папку .github).
2. Вкладка Actions → Build APK → Run workflow (или просто push в main).
3. Скачайте артефакт nebula-link-apk, распакуйте и установите app-debug.apk на Android.
4. При первом запуске разрешите Bluetooth и геолокацию (нужны для поиска устройств).
''',
    "www/index.html": r'''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#05060a"><title>Nebula Link</title>
<style>
:root{--bg:#05060a;--card:rgba(255,255,255,.06);--bd:rgba(255,255,255,.11);--tx:#f3f5fa;--mut:#9aa3b5;--ac:#fff;--acx:#05060a;--ok:#4ade80;--bad:#f87171;--gold:#fbbf24}
:root.light{--bg:#eef1f7;--card:rgba(255,255,255,.72);--bd:rgba(0,0,0,.08);--tx:#10131a;--mut:#5d6677;--ac:#10131a;--acx:#fff}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{margin:0;height:100%;background:var(--bg);color:var(--tx);font:16px system-ui,Roboto,sans-serif;transition:background .4s}
body{padding-top:env(safe-area-inset-top);overflow:hidden}
canvas{position:fixed;inset:0;z-index:0}
.au{position:fixed;inset:0;z-index:0;overflow:hidden;filter:blur(70px);opacity:.5}.light .au{opacity:.3}
.au i{position:absolute;border-radius:50%;width:70vmax;height:70vmax;animation:drift 18s ease-in-out infinite alternate}
.au i:nth-child(1){background:#4f46e5;left:-30vmax;top:-25vmax}.au i:nth-child(2){background:#0891b2;right:-35vmax;top:30vh;animation-duration:24s}.au i:nth-child(3){background:#a21caf;left:-10vmax;bottom:-45vmax;animation-duration:30s}
@keyframes drift{to{transform:translate(12vmax,8vmax) scale(1.2)}}
#app{position:relative;z-index:1;height:100%;display:flex;flex-direction:column;max-width:560px;margin:auto}
header{display:flex;align-items:center;padding:14px 18px 10px}
.htitle{flex:1;display:flex;align-items:center;gap:9px;font-size:25px;font-weight:800;letter-spacing:-.5px}
.htitle b{display:inline-block;animation:tw 3s ease-in-out infinite}
@keyframes tw{50%{transform:rotate(90deg) scale(1.15)}}
.hdot{width:9px;height:9px;border-radius:50%;background:var(--bd);transition:.3s;flex:none}
.hdot.on{background:var(--ok);box-shadow:0 0 9px var(--ok)}
.ib{width:46px;height:46px;border-radius:16px;background:var(--card);border:1px solid var(--bd);color:var(--tx);font-size:19px;transition:transform .15s}
button:active{transform:scale(.94)}
main{flex:1;overflow-y:auto;padding:4px 18px 118px;scrollbar-width:none}
section{display:none}section.on{display:block;animation:fi .35s}
@keyframes fi{from{opacity:0;transform:translateY(10px)}}
@keyframes up{from{opacity:0;transform:translateY(22px) scale(.97)}}
.card{background:var(--card);border:1px solid var(--bd);border-radius:26px;padding:18px;margin-bottom:14px;backdrop-filter:blur(20px);-webkit-backdrop-filter:blur(20px);animation:up .6s cubic-bezier(.2,.8,.2,1) backwards}
section.on>*:nth-child(2){animation-delay:.07s}section.on>*:nth-child(3){animation-delay:.14s}section.on>*:nth-child(4){animation-delay:.21s}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:14px}.grid .card{margin:0}.grid .card:nth-child(2){animation-delay:.07s}.grid .card:nth-child(3){animation-delay:.14s}.grid .card:nth-child(4){animation-delay:.21s}
#hero{display:flex;flex-direction:column;align-items:center;gap:14px;text-align:center}
.herow{display:flex;align-items:center;gap:18px;width:100%}
.radar{position:relative;width:120px;height:120px;flex:none}
.ring{position:absolute;inset:0;border-radius:50%;border:1.5px solid var(--ok);opacity:0}
.scan .ring{animation:ping 2.6s ease-out infinite}.ring:nth-child(2){animation-delay:.87s}.ring:nth-child(3){animation-delay:1.74s}
@keyframes ping{0%{transform:scale(.55);opacity:.9}100%{transform:scale(1.2);opacity:0}}
.sweep{position:absolute;inset:4px;border-radius:50%;background:conic-gradient(rgba(74,222,128,.55),transparent 30%);opacity:0;transition:opacity .5s}
.scan .sweep{opacity:1;animation:spin 2.4s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}
.pw{position:absolute;left:22px;top:22px;width:76px;height:76px;border-radius:50%;border:1px solid var(--bd);background:radial-gradient(circle at 35% 30%,rgba(255,255,255,.3),rgba(255,255,255,.05));color:var(--tx);font-size:32px;transition:.35s}
.scan .pw{color:var(--ok);box-shadow:0 0 30px rgba(74,222,128,.45)}
.herotx{flex:1;text-align:left}
.big{font-size:20px;font-weight:700}.mut{color:var(--mut);font-size:14px}
.lbl{color:var(--mut);font-size:15px;margin-bottom:6px}.val{font-size:34px;font-weight:800}.val small{font-size:15px;color:var(--mut);font-weight:600}
.hacts{display:flex;gap:10px;width:100%}.hacts .btn{flex:1;padding:11px}
.dev{display:flex;align-items:center;gap:12px}.ic{font-size:30px}.i{flex:1;min-width:0}.n{font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.d{font-weight:800;font-size:18px;white-space:nowrap}
.bars{display:inline-flex;gap:2px;align-items:flex-end;height:13px;margin-right:6px;vertical-align:middle}.bars i{width:4px;border-radius:1px;background:var(--bd);transition:.4s}.bars i:nth-child(1){height:5px}.bars i:nth-child(2){height:8px}.bars i:nth-child(3){height:11px}.bars i:nth-child(4){height:14px}.bars i.on{background:var(--ok)}
.star{background:none;border:0;font-size:22px;color:var(--mut);padding:4px;transition:.3s}.star.on{color:var(--gold);transform:scale(1.15)}
.dc.fav{border-color:rgba(251,191,36,.4)}
.btn{border:0;border-radius:16px;background:var(--ac);color:var(--acx);font:700 15px system-ui;padding:13px 18px}.btn.g{background:transparent;color:var(--tx);border:1px solid var(--bd)}
.acts{display:flex;gap:10px;margin-top:12px}.acts .btn{flex:1;padding:11px}
.st{font-size:13px;margin-top:8px;color:var(--mut);min-height:0}.ok{color:var(--ok)}.bad{color:var(--bad)}
input[type=text]{width:100%;background:var(--card);border:1px solid var(--bd);color:var(--tx);border-radius:16px;padding:13px 16px;font:inherit;outline:0}
input[type=range]{width:100%;accent-color:var(--ok)}label{display:block;margin:14px 0 6px;color:var(--mut);font-size:14px}
.row2{display:flex;gap:10px;margin-bottom:10px}.row2 input[type=text]{flex:1}.row2 .btn{flex:none}
.rad{position:relative;width:min(100%,340px);aspect-ratio:1;margin:6px auto 12px}
.rr{position:absolute;border-radius:50%;border:1px dashed var(--bd)}.rr span{position:absolute;top:-9px;left:50%;transform:translateX(-50%);font-size:10px;color:var(--mut);background:transparent;padding:0 3px}
.rad .sweep{inset:0;opacity:1;animation:spin 4s linear infinite}
.me{position:absolute;left:50%;top:50%;width:16px;height:16px;margin:-8px;border-radius:50%;background:var(--ac);box-shadow:0 0 0 6px rgba(255,255,255,.15)}
.dot{position:absolute;transform:translate(-50%,-50%);transition:left .9s,top .9s;text-align:center;font-size:26px;animation:pop .5s backwards;z-index:2}.dot b{display:block;font-size:10px;max-width:74px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:600}
@keyframes pop{from{transform:translate(-50%,-50%) scale(0)}}
.h{display:flex;justify-content:space-between;padding:9px 0;border-bottom:1px solid var(--bd);font-size:14px}.h:last-child{border:0}
.sw{display:flex;justify-content:space-between;align-items:center;padding:11px 0;border-bottom:1px solid var(--bd)}.sw:last-child{border:0}
.sw span{font-size:15.5px}
.sw input{display:none}
.sw .tr{width:46px;height:27px;border-radius:20px;background:var(--bd);position:relative;transition:.3s;flex:none}
.sw .tr:before{content:'';position:absolute;width:21px;height:21px;border-radius:50%;background:var(--ac);top:3px;left:3px;transition:.3s}
.sw input:checked+.tr{background:var(--ok)}
.sw input:checked+.tr:before{transform:translateX(19px);background:#07110a}
.note{font-size:13px;color:var(--mut);line-height:1.5;margin-top:10px}
.sec{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--mut);font-weight:700;margin:4px 0 10px}
nav{position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));max-width:536px;margin:auto;display:flex;justify-content:space-between;padding:9px 10px;background:var(--card);border:1px solid var(--bd);border-radius:30px;backdrop-filter:blur(24px);-webkit-backdrop-filter:blur(24px);z-index:5;animation:up .7s .3s backwards}
nav button{border:0;background:none;color:var(--mut);padding:0;display:flex;flex-direction:column;align-items:center;gap:3px}
.ic2{width:38px;height:38px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:18px;transition:.3s;color:var(--mut)}
nav button.on .ic2{background:var(--ac);color:var(--acx)}
.lbl2{font-size:9.5px;font-weight:600;color:var(--mut);transition:.3s}
nav button.on .lbl2{color:var(--tx)}
#toast{position:fixed;top:calc(84px + env(safe-area-inset-top));left:50%;transform:translateX(-50%) scale(.9);width:80%;max-width:380px;background:#0e1230;color:#fff;border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:20px;text-align:center;font-size:16px;font-weight:600;opacity:0;pointer-events:none;transition:.3s;z-index:20;box-shadow:0 20px 60px #000a}
#toast.on{opacity:1;transform:translateX(-50%) scale(1);pointer-events:auto}
.empty{text-align:center;color:var(--mut);padding:30px 10px}
</style></head><body><canvas id="bg"></canvas><div class="au"><i></i><i></i><i></i></div>
<div id="app">
<header><div class="htitle"><b>✦</b> Nebula Link<span class="hdot" id="hdot"></span></div><button class="ib" id="theme">☀</button></header>
<main>
<section id="s0" class="on">
 <div class="grid"><div class="card"><div class="lbl">⌕ Найдено</div><div class="val" id="c1">0</div></div><div class="card"><div class="lbl">◎ Ближайшее</div><div class="val" id="c2">—</div></div><div class="card"><div class="lbl">★ Избранные</div><div class="val" id="c3">0</div></div><div class="card"><div class="lbl">⇪ Отправлено</div><div class="val" id="c4">0</div></div></div>
 <div class="card" id="hero">
  <div class="herow">
   <div class="radar"><div class="ring"></div><div class="ring"></div><div class="ring"></div><div class="sweep"></div><button class="pw" id="pw">⏻</button></div>
   <div class="herotx"><div class="big" id="hs">Поиск выключен</div><div class="mut" id="hh">Нажмите, чтобы искать устройства рядом</div></div>
  </div>
  <div class="hacts"><button class="btn g" id="toRadar">◎ Радар</button><button class="btn g" id="toShare">⇪ Отправить</button></div>
 </div>
 <div class="card dev" id="near"><div class="ic">📡</div><div class="i"><div class="n">Ближайшее устройство</div><div class="mut">Пока не найдено</div></div></div>
</section>
<section id="s1"><div class="card"><div class="rad" id="rad"><div class="sweep"></div></div><div class="mut" style="text-align:center" id="ri">Нажмите на устройство на радаре</div><div class="note">Радар показывает только Bluetooth LE устройства — см. вкладку «Опции» → «Почему устройство не видно».</div></div></section>
<section id="s2">
 <div class="row2"><input type="text" id="q" placeholder="🔍 Поиск устройства"><button class="btn g" id="sort">↕</button></div>
 <div class="row2"><button class="btn g" id="copy" style="flex:1">📋 Копировать</button><button class="btn g" id="clr" style="flex:1">🗑 Сбросить</button></div>
 <div id="list"></div><div class="empty" id="emp">Устройств пока нет.<br>Включите поиск на главной.</div>
</section>
<section id="s3">
 <div class="card"><div class="lbl">История отправок</div><div id="hist"></div><div class="acts"><button class="btn g" id="clh">Очистить историю</button></div></div>
 <div class="card"><div class="lbl">Файл для отправки</div><div class="big" id="fn">Не выбран</div><div class="acts"><button class="btn" id="pick">📎 Выбрать файл</button></div><input type="file" id="file" hidden></div>
 <div class="note">Откроется системное меню: Nearby Share, Bluetooth, Wi‑Fi Direct, Cast и другие приложения. Выберите там проектор, ТВ или другое устройство — так можно отправить файл даже на устройство, которого нет в списке радара.</div>
</section>
<section id="s4">
 <div class="card"><div class="sec">Калибровка расстояния</div><div class="lbl">Сигнал на 1 м (dBm): <b id="tv"></b></div><input type="range" id="tx" min="-80" max="-40"><label>Затухание среды: <b id="nv"></b></label><input type="range" id="nn" min="20" max="40"><div class="note">Встаньте в 1 м от устройства и подберите значения, чтобы показывало ≈ 1 м.</div></div>
 <div class="card"><div class="sec">Оповещения</div><div class="lbl">📍 Оповещать на расстоянии: <b id="av"></b></div><input type="range" id="al" min="0" max="20"><div class="note">Вибрация и уведомление, когда устройство ближе заданной дистанции.</div></div>
 <div class="card"><div class="sec">Вид и данные</div>
  <label class="sw"><span>Скрывать устройства без имени</span><input type="checkbox" id="named"><span class="tr"></span></label>
  <label class="sw"><span>Вибрация</span><input type="checkbox" id="vib"><span class="tr"></span></label>
 </div>
 <div class="card"><div class="sec">Почему устройство не видно</div><div class="note">Поиск использует Bluetooth LE (BLE) — он находит колонки, наушники, фитнес-браслеты и часть ТВ/саундбаров. Большинство проекторов подключаются по HDMI/VGA и вообще не передают никакого беспроводного сигнала — их не найдёт ни одно приложение. Устройства с классическим Bluetooth (без LE) и экраны, принимающие сигнал через Wi‑Fi Direct/Miracast/Chromecast, тоже не видны в BLE‑поиске — для них используйте системное меню «Отправить» на вкладке «Отправка»: там подключены все протоколы, которые поддерживает сам телефон.</div></div>
</section>
</main>
<nav id="nav">
 <button class="on" data-t="0"><span class="ic2">⏻</span><span class="lbl2">Главная</span></button>
 <button data-t="2"><span class="ic2">📟</span><span class="lbl2">Список</span></button>
 <button data-t="1"><span class="ic2">◎</span><span class="lbl2">Радар</span></button>
 <button data-t="3"><span class="ic2">⇪</span><span class="lbl2">Отправка</span></button>
 <button data-t="4"><span class="ic2">⚙</span><span class="lbl2">Опции</span></button>
</nav>
</div><div id="toast"></div>
<script>
const $=i=>document.getElementById(i);
const BLE=window.Capacitor&&Capacitor.Plugins&&Capacitor.Plugins.BluetoothLe;
const S=Object.assign({tx:-59,n:25,light:false,named:false,sort:'d',alert:0,vib:true,fav:{},names:{},hist:[]},(()=>{try{return JSON.parse(localStorage.getItem('nl2')||'{}')}catch{return{}}})());
const save=()=>{try{localStorage.setItem('nl2',JSON.stringify(S))}catch{}};
const vib=p=>{if(S.vib&&navigator.vibrate)navigator.vibrate(p)};
const devs=new Map(),els=new Map(),dots=new Map();let scanning=false,file=null,tt,dt,rt,restartT=0;
function toast(m){$('toast').textContent=m;$('toast').classList.add('on');clearTimeout(tt);tt=setTimeout(()=>$('toast').classList.remove('on'),4500)}
$('toast').onclick=()=>$('toast').classList.remove('on');
const icon=n=>{n=(n||'').toLowerCase();return/proj|проект|epson|benq|optoma|viewsonic/.test(n)?'📽️':/tv|lg|samsung|sony|bravia|тв|roku|cast|box/.test(n)?'📺':/jbl|speaker|колонк|bose|sound|buds|head/.test(n)?'🔊':/watch|band/.test(n)?'⌚':/print/.test(n)?'🖨️':'📟'};
const nm=d=>S.names[d.id]||d.name||'Без имени';
const dist=(r,t)=>Math.pow(10,((t??S.tx)-r)/(S.n/2));
const fmt=d=>d<1?Math.round(d*100)+' см':d<10?d.toFixed(1)+' м':Math.round(d)+' м';
const SORTS={d:'↕ Расст.',s:'↕ Сигнал',n:'↕ Имя'};
function items(){const q=$('q').value.trim().toLowerCase();
 return[...devs.values()].filter(d=>(!S.named||d.name)&&(!q||nm(d).toLowerCase().includes(q))).sort((a,b)=>(!!S.fav[b.id]-!!S.fav[a.id])||(S.sort==='n'?nm(a).localeCompare(nm(b)):S.sort==='s'?b.rssi-a.rssi:a.d-b.d))}
function chk(d){if(!S.alert)return;if(d.d<=S.alert&&!d.al){d.al=1;vib([90,60,90]);toast('📍 '+nm(d)+' рядом: '+fmt(d.d))}else if(d.d>S.alert+1)d.al=0}
function card(d){const c=document.createElement('div');c.className='card dc';
 c.innerHTML='<div class="dev"><div class="ic"></div><div class="i"><div class="n"></div><div class="mut"><span class="bars"><i></i><i></i><i></i><i></i></span><span class="r"></span></div></div><div class="d"></div><button class="star">☆</button></div><div class="acts"><button class="btn g" data-c></button><button class="btn" data-s>Отправить</button></div><div class="st"></div>';
 c.onanimationend=()=>{c.style.animation='none'};
 c.querySelector('.n').onclick=()=>{const a=prompt('Название устройства',nm(d));if(a!==null){if(a.trim())S.names[d.id]=a.trim();else delete S.names[d.id];save();render()}};
 c.querySelector('.star').onclick=()=>{if(S.fav[d.id])delete S.fav[d.id];else S.fav[d.id]=1;vib(25);save();render()};
 c.querySelector('[data-c]').onclick=()=>conn(d);c.querySelector('[data-s]').onclick=()=>send(d);return c}
function upd(c,d){const q=s=>c.querySelector(s);q('.ic').textContent=icon(d.name);q('.n').textContent=nm(d);q('.r').textContent=d.rssi+' dBm';q('.d').textContent='≈ '+fmt(d.d);
 const k=d.rssi>-55?4:d.rssi>-67?3:d.rssi>-80?2:1;c.querySelectorAll('.bars i').forEach((e,i)=>e.classList.toggle('on',i<k));
 q('.star').textContent=S.fav[d.id]?'★':'☆';q('.star').classList.toggle('on',!!S.fav[d.id]);c.classList.toggle('fav',!!S.fav[d.id]);
 q('[data-c]').textContent=d.on?'Отключить':'Подключить';const s=q('.st');s.textContent=d.st||'';s.className='st '+(d.cls||'')}
const hash=s=>{let h=0;for(const ch of s)h=(h*31+ch.charCodeAt(0))>>>0;return h};
function render(){const a=items();
 $('c1').textContent=a.length;$('c3').textContent=Object.keys(S.fav).length;$('c4').textContent=S.hist.length;
 const n=$('near');
 if(a[0]){const m=fmt(a[0].d).split(' ');$('c2').innerHTML=m[0]+' <small>'+m[1]+'</small>';n.innerHTML='<div class="ic"></div><div class="i"><div class="n"></div><div class="mut"></div></div><div class="d"></div>';n.children[0].textContent=icon(a[0].name);n.querySelector('.n').textContent=nm(a[0]);n.querySelector('.mut').textContent='Сигнал '+a[0].rssi+' dBm';n.querySelector('.d').textContent='≈ '+fmt(a[0].d)}
 else{$('c2').textContent='—';n.innerHTML='<div class="ic">📡</div><div class="i"><div class="n">Ближайшее устройство</div><div class="mut">Пока не найдено</div></div>'}
 const L=$('list'),ids=new Set(a.map(d=>d.id));$('emp').style.display=a.length?'none':'block';
 els.forEach((c,id)=>{if(!ids.has(id)){c.remove();els.delete(id)}});
 a.forEach((d,i)=>{let c=els.get(d.id);if(!c){c=card(d);els.set(d.id,c)}upd(c,d);if(L.children[i]!==c)L.insertBefore(c,L.children[i]||null)});
 const R=$('rad');dots.forEach((e,id)=>{if(!ids.has(id)){e.remove();dots.delete(id)}});
 a.forEach(d=>{let e=dots.get(d.id);if(!e){e=document.createElement('div');e.className='dot';e.innerHTML='<div></div><b></b>';e.onclick=()=>{$('ri').textContent=nm(d)+' · '+fmt(d.d)+' · '+d.rssi+' dBm';vib(20)};R.appendChild(e);dots.set(d.id,e)}
  const r=Math.min(1,Math.log10(1+d.d)/Math.log10(21))*.46,ang=((Math.imul(hash(d.id),2654435761)>>>0)%360)*Math.PI/180;
  e.style.left=50+100*r*Math.cos(ang)+'%';e.style.top=50+100*r*Math.sin(ang)+'%';e.children[0].textContent=icon(d.name);e.children[1].textContent=nm(d)});
 const h=$('hist');h.innerHTML=S.hist.length?'':'<div class="mut">Пока пусто</div>';S.hist.slice(0,8).forEach(x=>{const r=document.createElement('div');r.className='h';r.innerHTML='<span></span><span class="mut"></span>';r.children[0].textContent=x.f+' → '+x.d;r.children[1].textContent=x.t;h.appendChild(r)})}
const sched=()=>{if(!rt)rt=setTimeout(()=>{rt=0;render()},500)};
[[1,'1м'],[3,'3м'],[10,'10м'],[20,'20м']].forEach(([m,t])=>{const r=Math.min(1,Math.log10(1+m)/Math.log10(21))*.92*100,e=document.createElement('div');e.className='rr';e.style.cssText='width:'+r+'%;height:'+r+'%;left:'+(100-r)/2+'%;top:'+(100-r)/2+'%';e.innerHTML='<span>'+t+'</span>';$('rad').prepend(e)});
$('rad').insertAdjacentHTML('beforeend','<div class="me"></div>');
function onDev(r){const id=r.device.deviceId,o=devs.get(id)||{id,st:''},rs=o.rssi?Math.round(o.rssi*.6+r.rssi*.4):r.rssi;
 Object.assign(o,{name:r.localName||r.device.name||o.name,rssi:rs,d:dist(rs,r.txPower&&r.txPower>-127?r.txPower:undefined),seen:Date.now()});devs.set(id,o);chk(o)}
function ui(){$('hero').classList.toggle('scan',scanning);$('hdot').classList.toggle('on',scanning);$('hs').textContent=scanning?'Идёт поиск…':'Поиск выключен';$('hh').textContent=scanning?'Радар обновляется в реальном времени':'Нажмите, чтобы искать устройства рядом'}
async function scanOnce(){await BLE.requestLEScan({allowDuplicates:true},r=>{onDev(r);sched()})}
async function start(){
 if(!BLE){toast('Bluetooth работает в установленном приложении (APK). Включён демо-режим');return demo()}
 try{
  await BLE.initialize({androidNeverForLocation:true});
  await scanOnce();scanning=true;ui();vib(30);
  // Android периодически глушит BLE-сканирование в фоне/со временем — перезапускаем его,
  // чтобы ловить устройства, которые не всегда попадают в фильтр дублей.
  clearInterval(restartT);restartT=setInterval(async()=>{if(!scanning)return;try{await BLE.stopLEScan();await scanOnce()}catch{}},25000)
 }
 catch(e){const msg=(e&&e.message)||String(e);
  if(/location|gps/i.test(msg))toast('Включите геолокацию (GPS) в настройках телефона — без неё Android блокирует поиск Bluetooth.');
  else if(/permission|denied/i.test(msg))toast('Разрешите приложению доступ к Bluetooth и «Устройства поблизости» в настройках Android.');
  else toast('Нет доступа: '+msg+'. Разрешите Bluetooth и геолокацию и включите их на телефоне.')}}
async function stop(){try{BLE&&await BLE.stopLEScan()}catch{};clearInterval(dt);dt=0;clearInterval(restartT);restartT=0;scanning=false;ui()}
$('pw').onclick=()=>scanning?stop():start();
const DEMO=[['Epson Проектор',-64],['LG TV 55"',-70],['JBL Колонка',-60],['Samsung Soundbar',-74],['Xiaomi Mi Box',-66]];
function demo(){if(dt)return;scanning=true;ui();
 const tick=()=>{DEMO.forEach(([n,r],i)=>{const o=devs.get('d'+i)||{id:'d'+i,name:n,st:'',demo:1},rr=r+Math.round(Math.random()*6-3);Object.assign(o,{rssi:rr,d:dist(rr),seen:Date.now()});devs.set(o.id,o);chk(o)});render()};tick();dt=setInterval(tick,1500)}
setInterval(()=>{let ch=0;devs.forEach((d,id)=>{if(!d.on&&Date.now()-d.seen>25000){devs.delete(id);ch=1}});if(ch)render()},3000);
async function conn(d){
 if(!BLE||d.demo){d.on=!d.on;d.st=d.on?'✓ Подключено (демо)':'';d.cls='ok';vib(30);return render()}
 if(d.on){try{await BLE.disconnect(d.id)}catch{};d.on=false;d.st='Отключено';d.cls='';return render()}
 d.st='Подключаюсь…';d.cls='';render();
 try{await BLE.connect(d.id,()=>{d.on=false;d.st='Связь потеряна';d.cls='bad';render()});d.on=true;d.st='✓ Подключено по Bluetooth';d.cls='ok';vib(40)}
 catch(e){d.st='Не удалось подключиться';d.cls='bad';toast('Ошибка подключения: '+(e.message||e))}render()}
$('pick').onclick=()=>$('file').click();
$('file').onchange=e=>{file=e.target.files[0];$('fn').textContent=file?file.name+' · '+(file.size/1048576).toFixed(1)+' МБ':'Не выбран';if(file)go(3)};
async function send(d){
 if(!file){toast('Сначала выберите файл');return go(3)}
 try{const P=window.Capacitor&&Capacitor.Plugins;
  if(P&&P.Filesystem&&P.Share){const b=await new Promise((ok,no)=>{const r=new FileReader();r.onload=()=>ok(r.result.split(',')[1]);r.onerror=no;r.readAsDataURL(file)});
   const w=await P.Filesystem.writeFile({path:file.name,data:b,directory:'CACHE'});await P.Share.share({title:file.name,dialogTitle:'Отправить на '+nm(d),files:[w.uri]})}
  else if(navigator.share)await navigator.share({files:[file]});else throw new Error('Отправка недоступна');
  S.hist.unshift({f:file.name,d:nm(d),t:new Date().toLocaleTimeString('ru',{hour:'2-digit',minute:'2-digit'})});S.hist=S.hist.slice(0,30);save();d.st='✓ Передано в системное меню';d.cls='ok'}
 catch(e){if(!/cancel/i.test(e.message||''))toast('Ошибка отправки: '+(e.message||e))}render()}
function go(t){document.querySelectorAll('section').forEach((s,i)=>s.classList.toggle('on',i==t));document.querySelectorAll('nav button').forEach(b=>b.classList.toggle('on',+b.dataset.t===t));vib(10)}
$('nav').onclick=e=>{const b=e.target.closest('button');if(b)go(+b.dataset.t)};
$('toRadar').onclick=()=>go(1);$('toShare').onclick=()=>go(3);
const th=()=>{document.documentElement.classList.toggle('light',S.light);$('theme').textContent=S.light?'☾':'☀'};$('theme').onclick=()=>{S.light=!S.light;save();th()};
$('q').oninput=render;$('sort').textContent=SORTS[S.sort];
$('sort').onclick=()=>{S.sort={d:'s',s:'n',n:'d'}[S.sort];$('sort').textContent=SORTS[S.sort];save();render()};
$('copy').onclick=async()=>{const t=items().map(d=>nm(d)+' — '+fmt(d.d)+' ('+d.rssi+' dBm)').join('\n');try{await navigator.clipboard.writeText(t);toast('Список скопирован')}catch{toast('Не удалось скопировать')}};
$('clr').onclick=()=>{devs.clear();render()};$('clh').onclick=()=>{S.hist=[];save();render()};
$('tx').value=S.tx;$('nn').value=S.n;$('al').value=S.alert;$('named').checked=S.named;$('vib').checked=S.vib;
const lab=()=>{$('tv').textContent=S.tx;$('nv').textContent=(S.n/10).toFixed(1);$('av').textContent=S.alert?S.alert+' м':'выкл'};lab();
$('tx').oninput=e=>{S.tx=+e.target.value;lab();save();rc()};$('nn').oninput=e=>{S.n=+e.target.value;lab();save();rc()};$('al').oninput=e=>{S.alert=+e.target.value;lab();save()};
$('named').onchange=e=>{S.named=e.target.checked;save();render()};$('vib').onchange=e=>{S.vib=e.target.checked;save()};
function rc(){devs.forEach(d=>d.d=dist(d.rssi));render()}
th();render();
const cv=$('bg'),cx=cv.getContext('2d');let st=[];
function rs(){cv.width=innerWidth;cv.height=innerHeight;st=Array.from({length:34},()=>({x:Math.random()*cv.width,y:Math.random()*cv.height,r:Math.random()*1.8+.6,v:Math.random()*.3+.08,a:Math.random()}))}
addEventListener('resize',rs);rs();
(function f(){cx.clearRect(0,0,cv.width,cv.height);st.forEach(s=>{s.y-=s.v;s.a+=.02;if(s.y<0)s.y=cv.height;cx.fillStyle=(S.light?'rgba(0,0,0,':'rgba(255,255,255,')+(.2+.5*Math.abs(Math.sin(s.a)))+')';cx.beginPath();cx.arc(s.x,s.y,s.r,0,7);cx.fill()});requestAnimationFrame(f)})();
if(location.search.includes('demo'))demo();
</script></body></html>
''',
    ".github/workflows/build.yml": r'''name: Build APK
on:
  push:
    branches: [main, master]
  workflow_dispatch:
jobs:
  apk:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 20 }
      - uses: actions/setup-java@v4
        with: { distribution: temurin, java-version: 17 }
      - run: npm install
      - run: npx cap add android
      - name: Permissions
        run: |
          M=android/app/src/main/AndroidManifest.xml
          for P in BLUETOOTH BLUETOOTH_ADMIN BLUETOOTH_SCAN BLUETOOTH_CONNECT ACCESS_FINE_LOCATION ACCESS_COARSE_LOCATION NEARBY_WIFI_DEVICES ACCESS_WIFI_STATE ACCESS_NETWORK_STATE; do
            sed -i "s#<application#<uses-permission android:name=\"android.permission.$P\" />\n    <application#" $M
          done
          sed -i 's#<application#<uses-feature android:name="android.hardware.bluetooth_le" android:required="false" />\n    <application#' $M
      - run: npx cap sync android
      - run: chmod +x android/gradlew && cd android && ./gradlew assembleDebug
      - uses: actions/upload-artifact@v4
        with:
          name: nebula-link-apk
          path: android/app/build/outputs/apk/debug/app-debug.apk
''',
}

for path, text in FILES.items():
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("создан:", full)

print("\nГотово! Папка:", os.path.abspath(ROOT))
