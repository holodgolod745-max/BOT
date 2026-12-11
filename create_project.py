#!/usr/bin/env python3
"""Создаёт проект Nebula Link (ИК-пульт проекторов). Запуск: python create_project.py"""
import os
ROOT="nebula-link"
FILES={
    '.gitignore': r'''node_modules
android
''',
    'README.md': r'''# Nebula Link — ИК-пульт
Пульт проекторов (Acer, BenQ, NEC, Hitachi) через ИК-порт телефона (ConsumerIrManager). Нужен телефон со встроенным ИК-передатчиком (Xiaomi, Redmi, POCO, часть Huawei/Honor и др.).
1. Загрузите все файлы в репозиторий GitHub (вместе с .github и native).
2. Actions → Build APK → Run workflow.
3. Скачайте артефакт nebula-link-apk, установите app-debug.apk.
4. Направьте ИК-порт (верхний торец телефона) на устройство.
''',
    'capacitor.config.json': r'''{
  "appId": "com.nebula.link",
  "appName": "Nebula Link",
  "webDir": "www",
  "android": { "backgroundColor": "#05060a" }
}
''',
    'package.json': r'''{
  "name": "nebula-link",
  "version": "2.0.0",
  "private": true,
  "dependencies": {
    "@capacitor/android": "^6.1.2",
    "@capacitor/cli": "^6.1.2",
    "@capacitor/core": "^6.1.2"
  }
}
''',
    'www/index.html': r'''<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#05060a"><title>Nebula Link</title>
<style>
:root{--bg:#05060a;--card:rgba(255,255,255,.06);--bd:rgba(255,255,255,.12);--tx:#f3f5fa;--mut:#9aa3b5;--ac:#fff;--acx:#05060a;--ok:#4ade80;--bad:#f87171;--key:rgba(255,255,255,.09)}
:root.light{--bg:#eef1f7;--card:rgba(255,255,255,.75);--bd:rgba(0,0,0,.09);--tx:#10131a;--mut:#5d6677;--ac:#10131a;--acx:#fff;--key:rgba(0,0,0,.06)}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent;user-select:none}
input,textarea{user-select:text}
html,body{margin:0;height:100%;background:var(--bg);color:var(--tx);font:16px system-ui,Roboto,sans-serif}
body{padding-top:env(safe-area-inset-top);overflow:hidden}
.au{position:fixed;top:0;left:0;right:0;bottom:0;overflow:hidden;-webkit-filter:blur(70px);filter:blur(70px);opacity:.5}.light .au{opacity:.25}
.au i{position:absolute;border-radius:50%;width:70vmax;height:70vmax;animation:drift 20s ease-in-out infinite alternate}
.au i:nth-child(1){background:#4f46e5;left:-30vmax;top:-25vmax}.au i:nth-child(2){background:#0891b2;right:-35vmax;top:30vh;animation-duration:26s}.au i:nth-child(3){background:#a21caf;left:-10vmax;bottom:-45vmax;animation-duration:32s}
@keyframes drift{to{transform:translate(12vmax,8vmax) scale(1.2)}}
.sv{width:1.2em;height:1.2em;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round;flex:none}
#app{position:relative;height:100%;display:flex;flex-direction:column;max-width:560px;margin:auto}
header{display:flex;align-items:center;gap:10px;padding:14px 18px 8px}
.ht{flex:1;display:flex;align-items:center;gap:9px;font-size:24px;font-weight:800;letter-spacing:-.5px}.ht .sv{color:#a5b4fc;width:24px;height:24px}
.chip{display:flex;align-items:center;gap:7px;font-size:12.5px;font-weight:700;padding:8px 12px;border-radius:20px;background:var(--card);border:1px solid var(--bd)}
.chip i{width:8px;height:8px;border-radius:50%;background:var(--mut)}.chip.ok i{background:var(--ok);box-shadow:0 0 8px var(--ok)}.chip.bad i{background:var(--bad)}
.chip.fire i{animation:fire .35s}@keyframes fire{50%{transform:scale(2.2);background:#fff}}
.ib{width:42px;height:42px;border-radius:15px;background:var(--card);border:1px solid var(--bd);color:var(--tx);display:flex;align-items:center;justify-content:center}
button{font:inherit;color:inherit;cursor:pointer}button:active{transform:scale(.94)}
main{flex:1;overflow-y:auto;padding:4px 18px 120px;scrollbar-width:none}
section{display:none}section.on{display:block;animation:fi .3s}@keyframes fi{from{opacity:0;transform:translateY(8px)}}
.card{background:var(--card);border:1px solid var(--bd);border-radius:24px;padding:18px;margin-bottom:14px;backdrop-filter:blur(20px);-webkit-backdrop-filter:blur(20px)}
.sec{font-size:12px;text-transform:uppercase;letter-spacing:.06em;color:var(--mut);font-weight:700;margin:0 0 10px}
.mut{color:var(--mut);font-size:14px}.note{font-size:13px;color:var(--mut);line-height:1.5;margin-top:10px}
.btn{border:0;border-radius:16px;background:var(--ac);color:var(--acx);font-weight:700;font-size:15px;padding:13px 18px;display:inline-flex;align-items:center;justify-content:center;gap:8px}
.btn.g{background:transparent;color:var(--tx);border:1px solid var(--bd)}
.row{display:flex;gap:10px;margin-top:12px}.row>*{flex:1}
/* remote */
.cur{display:flex;align-items:center;gap:12px;margin-bottom:14px}.cur .ic{width:48px;height:48px;border-radius:16px;background:var(--key);display:flex;align-items:center;justify-content:center;font-size:24px}
.cur b{font-size:18px;display:block}.cur .btn{margin-left:auto;padding:10px 14px}
.pwr{display:flex;justify-content:center;margin:2px 0 16px}
.pwr button{width:78px;height:78px;border-radius:50%;border:1px solid rgba(248,113,113,.5);background:radial-gradient(circle at 35% 30%,rgba(248,113,113,.4),rgba(248,113,113,.1));color:#fecaca;display:flex;align-items:center;justify-content:center;font-size:32px;box-shadow:0 0 30px rgba(248,113,113,.25)}
.dpad{position:relative;width:230px;height:230px;max-width:100%;margin:0 auto 16px;border-radius:50%;background:var(--key);border:1px solid var(--bd)}
.dpad button{position:absolute;width:33%;height:33%;border:0;background:none;display:flex;align-items:center;justify-content:center;font-size:24px;border-radius:50%}
.dpad .u{left:33.5%;top:4%}.dpad .d{left:33.5%;bottom:4%}.dpad .l{left:4%;top:33.5%}.dpad .r{right:4%;top:33.5%}
.dpad .o{left:33.5%;top:33.5%;background:var(--ac);color:var(--acx);font-weight:800;font-size:16px}
.rk{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-bottom:14px}
.rock{background:var(--key);border:1px solid var(--bd);border-radius:26px;display:flex;flex-direction:column;overflow:hidden}
.rock button{border:0;background:none;height:56px;display:flex;align-items:center;justify-content:center;font-size:24px}
.rock span{text-align:center;font-size:11px;font-weight:700;color:var(--mut);letter-spacing:.08em}
.keys{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.k{border:1px solid var(--bd);background:var(--key);border-radius:18px;height:58px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;font-size:10.5px;font-weight:600;color:var(--mut)}.k .sv{width:21px;height:21px;color:var(--tx)}
.press{animation:pr .25s}@keyframes pr{40%{background:rgba(165,180,252,.45)}}
/* lists */
.brand{display:flex;align-items:center;gap:12px;padding:14px;border-radius:20px;border:1px solid var(--bd);background:var(--key);margin-bottom:10px;width:100%;text-align:left}
.brand.on{border-color:var(--ok);box-shadow:0 0 0 1px var(--ok) inset}
.brand .ic{width:44px;height:44px;border-radius:14px;background:var(--card);display:flex;align-items:center;justify-content:center;font-size:22px}
.brand b{display:block}.brand .ck{margin-left:auto;color:var(--ok);opacity:0}.brand.on .ck{opacity:1}
.big{font-size:30px;font-weight:800;margin:6px 0}
.scanr{display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px}
.pulse{width:92px;height:92px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:36px;background:var(--key);border:1px solid var(--bd)}.run .pulse{color:var(--ok);animation:pl 1.2s infinite}
@keyframes pl{0%{box-shadow:0 0 0 0 rgba(74,222,128,.5)}100%{box-shadow:0 0 0 30px rgba(74,222,128,0)}}
label{display:block;margin:12px 0 6px;color:var(--mut);font-size:14px}
input[type=text],textarea,select{width:100%;background:var(--card);border:1px solid var(--bd);color:var(--tx);border-radius:14px;padding:12px 14px;font:inherit;outline:0}
select option{color:#000}textarea{min-height:90px;resize:vertical;font:13px monospace}
.two{display:flex;gap:10px}.two>div{flex:1}
.sc{display:flex;align-items:center;gap:10px;padding:10px 0;border-bottom:1px solid var(--bd)}.sc:last-child{border:0}.sc b{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.sc button{padding:8px 12px;font-size:13px}
.sw{display:flex;justify-content:space-between;align-items:center;padding:12px 0;border-bottom:1px solid var(--bd);margin:0;color:var(--tx);font-size:15.5px}.sw:last-child{border:0}.sw input{display:none}
.tr{width:46px;height:27px;border-radius:20px;background:var(--bd);position:relative;transition:.3s;flex:none}.tr:before{content:'';position:absolute;width:21px;height:21px;border-radius:50%;background:var(--ac);top:3px;left:3px;transition:.3s}
.sw input:checked+.tr{background:var(--ok)}.sw input:checked+.tr:before{transform:translateX(19px);background:#07110a}
input[type=range]{width:100%;accent-color:var(--ok)}
nav{position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));max-width:536px;margin:auto;display:flex;justify-content:space-between;padding:9px 10px;background:var(--card);border:1px solid var(--bd);border-radius:30px;backdrop-filter:blur(24px);-webkit-backdrop-filter:blur(24px);z-index:5}
nav button{border:0;background:none;padding:0;display:flex;flex-direction:column;align-items:center;gap:3px;flex:1}
.ic2{width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:var(--mut);transition:.3s}.ic2 .sv{width:20px;height:20px}
nav button.on .ic2{background:var(--ac);color:var(--acx)}.lb{font-size:10px;font-weight:600;color:var(--mut)}nav button.on .lb{color:var(--tx)}
#toast{position:fixed;top:calc(80px + env(safe-area-inset-top));left:50%;transform:translateX(-50%) scale(.9);width:84%;max-width:380px;background:#0e1230;color:#fff;border:1px solid rgba(255,255,255,.14);border-radius:22px;padding:16px;text-align:center;font-size:15px;font-weight:600;opacity:0;pointer-events:none;transition:.3s;z-index:20}
#toast.on{opacity:1;transform:translateX(-50%) scale(1)}
.log{font:11px monospace;color:var(--mut);word-break:break-all;max-height:70px;overflow:auto;margin-top:8px}

:root{--bg:#050d1c;--card:rgba(170,215,255,.075);--bd:rgba(186,225,255,.2);--tx:#eef7ff;--mut:#9db6d3;--ac:#e8f6ff;--acx:#06203a;--ok:#5eead4;--key:rgba(170,215,255,.1);--ice:#7dd3fc}
:root.light{--bg:#e6f1fb;--card:rgba(255,255,255,.7);--bd:rgba(40,110,180,.18);--tx:#0b2540;--mut:#4d6b8a;--ac:#0b3a66;--acx:#fff;--ok:#0d9488;--key:rgba(40,110,180,.09);--ice:#0284c7}
body{background:radial-gradient(120% 80% at 50% -10%,#10305a 0%,var(--bg) 60%)}
.light body{background:radial-gradient(120% 80% at 50% -10%,#cfe6fa 0%,var(--bg) 60%)}
.au{opacity:.55}.light .au{opacity:.35}
.au i:nth-child(1){background:#0ea5e9;animation-duration:18s}.au i:nth-child(2){background:#6366f1;animation-duration:24s}.au i:nth-child(3){background:#2dd4bf;animation-duration:30s}
#snow{position:fixed;top:0;left:0;width:100%;height:100%;pointer-events:none;z-index:1}
#app{z-index:2}
.card,.rock,.dpad,nav,.chip,.ib{box-shadow:inset 0 1px 0 rgba(255,255,255,.18),0 10px 30px rgba(2,12,30,.35)}
.light .card,.light .rock,.light .dpad,.light nav,.light .chip,.light .ib{box-shadow:inset 0 1px 0 #fff,0 10px 30px rgba(30,90,150,.12)}
.card{position:relative;overflow:hidden}
.card:before{content:"";position:absolute;left:0;right:0;top:0;height:1px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.7),transparent)}
.ht{background:linear-gradient(90deg,#fff,#7dd3fc,#c7d2fe,#fff);background-size:250% 100%;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;animation:shim 6s linear infinite}
.light .ht{background-image:linear-gradient(90deg,#0b3a66,#0284c7,#4f46e5,#0b3a66)}
.ht .sv{-webkit-text-fill-color:initial;color:var(--ice);animation:spin 14s linear infinite;filter:drop-shadow(0 0 6px var(--ice))}
@keyframes shim{to{background-position:-250% 0}}@keyframes spin{to{transform:rotate(360deg)}}
.pwr button{border-color:rgba(125,211,252,.6);background:radial-gradient(circle at 35% 30%,rgba(186,230,253,.55),rgba(56,189,248,.14));color:#e0f2fe;box-shadow:0 0 34px rgba(56,189,248,.35);position:relative}
.pwr button:before,.pwr button:after{content:"";position:absolute;top:-2px;left:-2px;right:-2px;bottom:-2px;border-radius:50%;border:1px solid rgba(125,211,252,.55);animation:ring 2.8s ease-out infinite}
.pwr button:after{animation-delay:1.4s}
@keyframes ring{from{transform:scale(1);opacity:.8}to{transform:scale(1.7);opacity:0}}
.dpad{background:radial-gradient(circle at 50% 35%,rgba(186,230,253,.16),var(--key))}
.dpad .o,.btn,nav button.on .ic2{background:linear-gradient(160deg,#fff,#bae6fd);color:#06203a;box-shadow:0 4px 18px rgba(125,211,252,.35)}
.light .dpad .o,.light .btn,.light nav button.on .ic2{background:linear-gradient(160deg,#0b3a66,#0369a1);color:#fff}
.btn.g{background:transparent;box-shadow:none;color:var(--tx)}
.press{animation:pr .45s}@keyframes pr{0%{box-shadow:0 0 0 0 rgba(125,211,252,.8)}40%{background:rgba(125,211,252,.4)}100%{box-shadow:0 0 0 16px rgba(125,211,252,0)}}
section.on{animation:fi .45s cubic-bezier(.2,.8,.2,1)}
.brand.on{border-color:var(--ice);box-shadow:0 0 0 1px var(--ice) inset,0 0 22px rgba(125,211,252,.25)}
.brand .ck{color:var(--ice)}
.run .pulse{color:var(--ice);animation:pl 1.2s infinite}@keyframes pl{0%{box-shadow:0 0 0 0 rgba(125,211,252,.55)}100%{box-shadow:0 0 0 32px rgba(125,211,252,0)}}
.pulse{background:radial-gradient(circle at 35% 30%,rgba(186,230,253,.3),var(--key))}
.chip.ok i{background:var(--ok);box-shadow:0 0 10px var(--ok)}
#toast{background:rgba(8,28,56,.92);border-color:rgba(125,211,252,.35)}
nav button.on .lb{color:var(--ice)}
input[type=range]{accent-color:var(--ice)}.sw input:checked+.tr{background:var(--ice)}
#astart,#bgo{width:100%}
#ah,#bh{display:none}
.scanr .big{margin:4px 0}
@media (prefers-reduced-motion:reduce){.au i,.ht,.ht .sv,.pwr button:before,.pwr button:after{animation:none}}
.row>*+*{margin-left:10px}.two>*+*{margin-left:10px}.keys{display:-webkit-box}
.keys{display:grid}
@supports not (gap:1px){.keys>*{margin:4px}.rk>*{margin:6px}nav button{margin:0}}
nav{max-width:536px}
main{-webkit-overflow-scrolling:touch}
.ht{font-size:21px;white-space:nowrap;min-width:0}.chip{white-space:nowrap;padding:7px 10px;font-size:12px}
header{padding:12px 14px 6px}main{padding-left:14px;padding-right:14px}
.big{font-size:24px;line-height:1.15}
#toast{top:auto;bottom:calc(104px + env(safe-area-inset-bottom));width:88%}
.cur b{font-size:17px}
</style></head><body>
<script>
window.onerror=function(m,s,l,c){var d=document.createElement('div');d.style.cssText='position:fixed;left:8px;right:8px;top:8px;z-index:99;background:#7f1d1d;color:#fff;padding:10px 12px;border-radius:12px;font:12px/1.4 monospace;word-break:break-all';d.textContent='JS: '+m+' (стр. '+l+')';document.body?document.body.appendChild(d):document.documentElement.appendChild(d)};
</script>

<svg width="0" height="0" style="position:absolute"><defs>
<symbol id="i-spark" viewBox="0 0 24 24"><path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7M9 3.5l3 2.5 3-2.5M9 20.5l3-2.5 3 2.5M3 10.2l3.7.6-.6 3.7M21 13.8l-3.7-.6.6-3.7"/></symbol>
<symbol id="i-power" viewBox="0 0 24 24"><path d="M12 3v8"/><path d="M6.3 6.8a8 8 0 1 0 11.4 0"/></symbol>
<symbol id="i-sun" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></symbol>
<symbol id="i-moon" viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></symbol>
<symbol id="i-remote" viewBox="0 0 24 24"><rect x="7" y="2" width="10" height="20" rx="3"/><circle cx="12" cy="7" r="1.5"/><path d="M10 12h4M10 16h4"/></symbol>
<symbol id="i-tv" viewBox="0 0 24 24"><rect x="2" y="4" width="20" height="13" rx="2"/><path d="M8 21h8M12 17v4"/></symbol>
<symbol id="i-proj" viewBox="0 0 24 24"><rect x="2" y="8" width="20" height="9" rx="2"/><circle cx="15" cy="12.5" r="2.5"/><path d="M6 17v2M18 17v2"/></symbol>
<symbol id="i-search" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/></symbol>
<symbol id="i-code" viewBox="0 0 24 24"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/></symbol>
<symbol id="i-gear" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></symbol>
<symbol id="i-up" viewBox="0 0 24 24"><path d="M6 15l6-6 6 6"/></symbol><symbol id="i-dn" viewBox="0 0 24 24"><path d="M6 9l6 6 6-6"/></symbol>
<symbol id="i-lf" viewBox="0 0 24 24"><path d="M15 6l-6 6 6 6"/></symbol><symbol id="i-rt" viewBox="0 0 24 24"><path d="M9 6l6 6-6 6"/></symbol>
<symbol id="i-plus" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol><symbol id="i-minus" viewBox="0 0 24 24"><path d="M5 12h14"/></symbol>
<symbol id="i-mute" viewBox="0 0 24 24"><path d="M4 9v6h4l5 4V5L8 9zM17 9l4 6M21 9l-4 6"/></symbol>
<symbol id="i-src" viewBox="0 0 24 24"><path d="M4 12h12M12 7l5 5-5 5M20 4v16"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-back" viewBox="0 0 24 24"><path d="M9 14L4 9l5-5"/><path d="M4 9h10a6 6 0 0 1 0 12h-3"/></symbol>
<symbol id="i-home" viewBox="0 0 24 24"><path d="M3 11l9-8 9 8M5 10v10h14V10"/></symbol>
<symbol id="i-play" viewBox="0 0 24 24"><path d="M6 4l14 8-14 8z"/></symbol>
<symbol id="i-stop" viewBox="0 0 24 24"><rect x="6" y="6" width="12" height="12" rx="2"/></symbol>
<symbol id="i-save" viewBox="0 0 24 24"><path d="M5 3h12l4 4v14H5zM8 3v6h8M8 21v-7h8v7"/></symbol>
<symbol id="i-trash" viewBox="0 0 24 24"><path d="M3 6h18M8 6V4h8v2M6 6l1 14h10l1-14"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="M5 12l5 5 9-10"/></symbol>
<symbol id="i-ir" viewBox="0 0 24 24"><circle cx="12" cy="12" r="2"/><path d="M16.2 7.8a6 6 0 0 1 0 8.4M7.8 16.2a6 6 0 0 1 0-8.4M19 5a10 10 0 0 1 0 14M5 19a10 10 0 0 1 0-14"/></symbol>
</defs></svg>
<div class="au"><i></i><i></i><i></i></div><canvas id="snow"></canvas>
<div id="app">
<header><div class="ht"><svg class="sv"><use href="#i-spark"/></svg>Nebula Link</div><div class="chip" id="chip"><i></i><span id="chipt">…</span></div><button class="ib" id="theme" aria-label="Тема"></button></header>
<main>
<section id="s0" class="on">
 <div class="card cur"><div class="ic" id="curi"></div><div><b id="curn">—</b><span class="mut" id="curs"></span></div><button class="btn g" data-go="1">Сменить</button></div>
 <div class="pwr"><button data-k="pwr" aria-label="Питание"><svg class="sv" style="width:34px;height:34px"><use href="#i-power"/></svg></button></div>
 <div class="card"><div class="dpad">
  <button class="u" data-k="up" data-rep><svg class="sv"><use href="#i-up"/></svg></button><button class="d" data-k="dn" data-rep><svg class="sv"><use href="#i-dn"/></svg></button>
  <button class="l" data-k="lf" data-rep><svg class="sv"><use href="#i-lf"/></svg></button><button class="r" data-k="rt" data-rep><svg class="sv"><use href="#i-rt"/></svg></button>
  <button class="o" data-k="ok">OK</button></div>
  <div class="rk">
   <div class="rock"><button data-k="vup" data-rep><svg class="sv"><use href="#i-plus"/></svg></button><span>ГРОМКОСТЬ</span><button data-k="vdn" data-rep><svg class="sv"><use href="#i-minus"/></svg></button></div>
   <div class="rock"><button data-k="chup" data-rep><svg class="sv"><use href="#i-up"/></svg></button><span>КАНАЛ</span><button data-k="chdn" data-rep><svg class="sv"><use href="#i-dn"/></svg></button></div>
  </div>
  <div class="keys">
   <button class="k" data-k="mute"><svg class="sv"><use href="#i-mute"/></svg>Звук</button><button class="k" data-k="src"><svg class="sv"><use href="#i-src"/></svg>Вход</button>
   <button class="k" data-k="menu"><svg class="sv"><use href="#i-menu"/></svg>Меню</button><button class="k" data-k="back"><svg class="sv"><use href="#i-back"/></svg>Назад</button>
  </div>
  <div class="keys" style="margin-top:10px;grid-template-columns:1fr"><button class="k" data-k="home" style="flex-direction:row;gap:8px;height:48px;font-size:13px"><svg class="sv"><use href="#i-home"/></svg>Домой</button></div>
 </div>
 <div class="card" id="extc"><div class="sec">Другие кнопки модели</div><div class="keys" id="extra" style="grid-template-columns:repeat(3,1fr)"></div></div>
</section>
<section id="s1">
 <div id="brands"></div>
</section>
<section id="s2">
 <div class="card scanr" id="auto2"><div class="pulse"><svg class="sv" style="width:40px;height:40px"><use href="#i-power"/></svg></div>
  <div class="big" id="bs">Автоподбор модели</div><div class="mut" id="bh" hidden></div>
  <div style="width:100%;text-align:left"><label>Бренд</label><select id="bsel"></select></div>
  <div class="mut" id="bcur" style="font-family:monospace;min-height:18px"></div>
  <div class="row" style="width:100%"><button class="btn" id="bgo"><svg class="sv"><use href="#i-power"/></svg>Включить</button><button class="btn g" id="bok" style="display:none"><svg class="sv"><use href="#i-check"/></svg>Сработало</button></div></div>
 <div class="sec" style="margin:18px 4px 10px">Ручной перебор кодов NEC</div>
 <div class="card scanr" id="auto"><div class="pulse"><svg class="sv" style="width:40px;height:40px"><use href="#i-search"/></svg></div>
  <div class="big" id="as">Подбор кода</div><div class="mut" id="ah" hidden></div>
  <div style="width:100%;text-align:left"><label>Для бренда</label><div class="mut" id="abr" style="color:var(--tx);font-weight:700"></div>
  <label>Кнопка</label><select id="akey"></select>
  <div class="two"><div><label>Адреса (hex)</label><input type="text" id="aad" value="00-FF"></div><div><label>Команды (hex)</label><input type="text" id="acm" value="00-FF"></div></div>
  <label>Пауза между кодами: <b id="aiv"></b> мс</label><input type="range" id="ait" min="150" max="1500" step="50"></div>
  <div class="mut" id="acur" style="font-family:monospace"></div>
  <div class="row" style="width:100%"><button class="btn" id="astart"><svg class="sv"><use href="#i-play"/></svg>Старт</button><button class="btn g" id="aok" style="display:none"><svg class="sv"><use href="#i-check"/></svg>Сработало</button></div></div>
</section>
<section id="s3">
 <div class="card"><div class="sec">Отправить свой код</div>
  <label style="margin-top:0">Протокол</label><select id="proto"><option value="nec">NEC</option><option value="necx">NEC ext (как в Flipper: байты по порядку)</option><option value="samsung">Samsung (NEC-подобный)</option><option value="sony">Sony SIRC 12</option><option value="pronto">Pronto Hex</option><option value="raw">RAW (микросекунды)</option></select>
  <div id="f_ac" class="two"><div><label>Адрес (hex)</label><input type="text" id="ad" value="04" autocapitalize="off"></div><div><label>Команда (hex)</label><input type="text" id="cm" value="08" autocapitalize="off"></div></div>
  <div id="f_txt" style="display:none"><label id="txl">Pronto код</label><textarea id="tx" placeholder="0000 006D 0022 0003 ..."></textarea><div id="f_fr" style="display:none"><label>Частота (Гц)</label><input type="text" id="fr" value="38000"></div></div>
  <label>Название (для сохранения)</label><input type="text" id="nmv" placeholder="Например: Проектор — питание">
  <div class="row"><button class="btn" id="csend"><svg class="sv"><use href="#i-ir"/></svg>Отправить</button><button class="btn g" id="csave"><svg class="sv"><use href="#i-save"/></svg>Сохранить</button></div>
  <label>Назначить на кнопку пульта (бренд из «Брендов»)</label><div class="two"><div><select id="ckey"></select></div><div><button class="btn g" id="cas" style="width:100%">Назначить</button></div></div><div class="log" id="log"></div></div>
 <div class="card"><div class="sec">Сохранённые коды</div><div id="saved"></div></div>
</section>
<section id="s4">
 <div class="card"><div class="sec">ИК-порт</div><div id="irs" class="mut"></div><pre id="dg" style="font:12px/1.6 monospace;white-space:pre-wrap;margin:12px 0 0;color:var(--mut)"></pre><div class="row"><button class="btn g" id="test"><svg class="sv"><use href="#i-ir"/></svg>Проверить передачу</button></div></div>
 <div class="card"><div class="sec">Параметры</div>
  <label class="sw"><span>Вибрация при нажатии</span><input type="checkbox" id="vib"><span class="tr"></span></label>
  <label style="margin-top:12px">Скорость повтора при удержании: <b id="rv"></b> мс</label><input type="range" id="rp" min="120" max="500" step="20"></div>
</section>
</main>
<nav id="nav">
 <button class="on" data-t="0"><span class="ic2"><svg class="sv"><use href="#i-remote"/></svg></span><span class="lb">Пульт</span></button>
 <button data-t="1"><span class="ic2"><svg class="sv"><use href="#i-tv"/></svg></span><span class="lb">Бренды</span></button>
 <button data-t="2"><span class="ic2"><svg class="sv"><use href="#i-search"/></svg></span><span class="lb">Подбор</span></button>
 <button data-t="3"><span class="ic2"><svg class="sv"><use href="#i-code"/></svg></span><span class="lb">Коды</span></button>
 <button data-t="4"><span class="ic2"><svg class="sv"><use href="#i-gear"/></svg></span><span class="lb">Опции</span></button>
</nav></div><div id="toast"></div>
<script>
const $=i=>document.getElementById(i),SV=n=>'<svg class="sv"><use href="#i-'+n+'"/></svg>';
const Cap=window.Capacitor,NATIVE=!!(Cap&&Cap.isNativePlatform&&Cap.isNativePlatform());
const IR=NATIVE?Cap.registerPlugin('Ir'):null;
const S=Object.assign({prof:'acer_h6517st',light:false,vib:true,rep:200,codes:[]},(()=>{try{return JSON.parse(localStorage.getItem('nl3')||'{}')}catch(_e){return{}}})());
const save=()=>{try{localStorage.setItem('nl3',JSON.stringify(S))}catch(_e){}};
let tt;function toast(m){$('toast').textContent=m;$('toast').classList.add('on');clearTimeout(tt);tt=setTimeout(()=>$('toast').classList.remove('on'),3500)}
const vib=p=>{if(S.vib&&navigator.vibrate)navigator.vibrate(p)};
/* ===== протоколы ===== */
const bits=(v,n)=>{const a=[];for(let i=0;i<n;i++)a.push((v>>i)&1);return a};
function necLike(hm,hs,a1,a2,c,f=38000){const b=[...bits(a1,8),...bits(a2,8),...bits(c,8),...bits(~c&255,8)],p=[hm,hs];b.forEach(x=>{p.push(560,x?1690:560)});p.push(560);return{f,p}}
const enc={
 nec:(a,c)=>a>255?necLike(9000,4500,a&255,a>>8,c):necLike(9000,4500,a,~a&255,c),
 samsung:(a,c)=>necLike(4500,4500,a,a,c),
 necx:(a,c)=>{const b=[parseInt(a.slice(0,2),16),parseInt(a.slice(2,4),16),parseInt(c.slice(0,2),16),c.length>2?parseInt(c.slice(2,4),16):~parseInt(c.slice(0,2),16)&255],p=[9000,4500];b.forEach(v=>{for(let i=0;i<8;i++)p.push(560,(v>>i)&1?1690:560)});p.push(560);return{f:38000,p}},
 sony:(a,c)=>{const b=[...bits(c,7),...bits(a,5)],one=[2400,600];b.forEach(x=>one.push(x?1200:600,600));const len=one.reduce((s,v)=>s+v,0),fr=[...one];fr[fr.length-1]+=Math.max(0,45000-len);return{f:40000,p:[...fr,...fr,...fr]}}
};
function pronto(t){const w=t.trim().split(/\s+/).map(x=>parseInt(x,16));if(w.length<6||w.some(isNaN)||w[0]!==0)throw Error('Неверный Pronto');const u=w[1]*0.241246,f=Math.round(1e6/u),o=w[2],r=w[3],d=w.slice(4);if(d.length<(o+r)*2)throw Error('Pronto короткий');const s=(o?d.slice(0,o*2):d.slice(0,r*2)).map(x=>Math.round(x*u));return{f,p:s}}
/* ===== бренды ===== */
const T=(a,m)=>({a,m});
const KEYS=[['pwr','Питание'],['up','Вверх'],['dn','Вниз'],['lf','Влево'],['rt','Вправо'],['ok','OK'],['menu','Меню'],['back','Назад / Exit'],['src','Источник'],['vup','Громкость +'],['vdn','Громкость −'],['mute','Звук'],['chup','Zoom +'],['chdn','Zoom −'],['home','Домой']];
const BR={"acer_h6517st":{"b":"Acer","n":"H6517ST","keys":{"pwr":{"p":"necx","a":"0813","c":"8778"},"src":{"p":"necx","a":"0813","c":"8C73"},"chup":{"p":"necx","a":"0813","c":"8B74"},"menu":{"p":"necx","a":"0813","c":"847B"},"up":{"p":"necx","a":"0813","c":"827D"},"dn":{"p":"necx","a":"0813","c":"857A"},"lf":{"p":"necx","a":"0813","c":"837C"},"rt":{"p":"necx","a":"0813","c":"817E"}},"extra":[{"n":"3D","p":"necx","a":"0813","c":"8A75"},{"n":"Setup","p":"necx","a":"0813","c":"3BC4"},{"n":"Mode","p":"necx","a":"0813","c":"807F"},{"n":"Hide","p":"necx","a":"0813","c":"8F70"},{"n":"Ratio","p":"necx","a":"0813","c":"609F"},{"n":"Freeze","p":"necx","a":"0813","c":"8E71"}],"note":"NECext 0813"},"acer_xl2530":{"b":"Acer","n":"XL2530","keys":{"pwr":{"p":"nec","a":"32","c":"81"},"src":{"p":"nec","a":"32","c":"C3"},"up":{"p":"nec","a":"32","c":"85"},"dn":{"p":"nec","a":"32","c":"84"},"lf":{"p":"nec","a":"32","c":"8F"},"rt":{"p":"nec","a":"32","c":"8C"},"ok":{"p":"nec","a":"32","c":"C5"},"menu":{"p":"nec","a":"32","c":"88"},"chup":{"p":"nec","a":"32","c":"89"},"mute":{"p":"nec","a":"32","c":"92"}},"extra":[{"n":"ReSync","p":"nec","a":"32","c":"C4"},{"n":"Video","p":"nec","a":"32","c":"CE"},{"n":"HDMI","p":"nec","a":"32","c":"86"},{"n":"VGA","p":"nec","a":"32","c":"8E"},{"n":"Freeze","p":"nec","a":"32","c":"8B"},{"n":"RatioN","p":"nec","a":"32","c":"98"},{"n":"No Display","p":"nec","a":"32","c":"8A"},{"n":"Brightness","p":"nec","a":"32","c":"C0"}],"note":"NEC 32"},"benq_mh856ust":{"b":"BenQ","n":"MH856UST","keys":{"pwr":{"p":"necx","a":"0030","c":"4FB0"},"menu":{"p":"necx","a":"0030","c":"0FF0"},"src":{"p":"necx","a":"0030","c":"04FB"},"up":{"p":"necx","a":"0030","c":"0BF4"},"dn":{"p":"necx","a":"0030","c":"0CF3"},"lf":{"p":"necx","a":"0030","c":"0DF2"},"rt":{"p":"necx","a":"0030","c":"0EF1"},"mute":{"p":"necx","a":"0030","c":"14EB"},"vup":{"p":"necx","a":"0030","c":"9768"},"vdn":{"p":"necx","a":"0030","c":"9867"},"chup":{"p":"necx","a":"0030","c":"18E7"},"chdn":{"p":"necx","a":"0030","c":"19E6"}},"extra":[{"n":"Power off","p":"necx","a":"0030","c":"4EB1"},{"n":"Auto","p":"necx","a":"0030","c":"08F7"},{"n":"Freeze","p":"necx","a":"0030","c":"03FC"},{"n":"Eco Blank","p":"necx","a":"0030","c":"07F8"},{"n":"Page next","p":"necx","a":"0030","c":"05FA"},{"n":"Page prev","p":"necx","a":"0030","c":"06F9"},{"n":"Aspect","p":"necx","a":"0030","c":"13EC"}],"note":"NECext 0030"},"benq_w770st":{"b":"BenQ","n":"W770ST","keys":{"pwr":{"p":"necx","a":"0030","c":"4FB0"},"menu":{"p":"necx","a":"0030","c":"0FF0"},"src":{"p":"necx","a":"0030","c":"04FB"},"ok":{"p":"necx","a":"0030","c":"10EF"},"up":{"p":"necx","a":"0030","c":"0BF4"},"dn":{"p":"necx","a":"0030","c":"0CF3"},"lf":{"p":"necx","a":"0030","c":"0DF2"},"rt":{"p":"necx","a":"0030","c":"0EF1"},"mute":{"p":"necx","a":"0030","c":"14EB"}},"extra":[{"n":"Off","p":"necx","a":"0030","c":"4EB1"},{"n":"HDMI 1","p":"necx","a":"0030","c":"58A7"},{"n":"HDMI 2","p":"necx","a":"0030","c":"59A6"},{"n":"Wireless","p":"necx","a":"0030","c":"8679"},{"n":"Video","p":"necx","a":"0030","c":"52AD"},{"n":"PC","p":"necx","a":"0030","c":"41BE"},{"n":"Comp","p":"necx","a":"0030","c":"51AE"},{"n":"Auto","p":"necx","a":"0030","c":"08F7"},{"n":"Eco Blank","p":"necx","a":"0030","c":"07F8"},{"n":"Aspect","p":"necx","a":"0030","c":"13EC"},{"n":"PIP","p":"necx","a":"0030","c":"1BE4"},{"n":"SRS","p":"necx","a":"0030","c":"9966"},{"n":"User 1","p":"necx","a":"0030","c":"758A"},{"n":"User 2","p":"necx","a":"0030","c":"7689"},{"n":"User 3","p":"necx","a":"0030","c":"7788"},{"n":"Contrast","p":"necx","a":"0030","c":"11EE"},{"n":"Bright","p":"necx","a":"0030","c":"16E9"},{"n":"Sharp","p":"necx","a":"0030","c":"7E81"},{"n":"Color","p":"necx","a":"0030","c":"7986"},{"n":"Color Temp","p":"necx","a":"0030","c":"5FA0"},{"n":"Tint","p":"necx","a":"0030","c":"7A85"},{"n":"Finetune","p":"necx","a":"0030","c":"5DA2"},{"n":"3D","p":"necx","a":"0030","c":"8D72"},{"n":"Invert","p":"necx","a":"0030","c":"9D62"},{"n":"Freeze","p":"necx","a":"0030","c":"03FC"},{"n":"Test","p":"necx","a":"0030","c":"946B"}],"note":"NECext 0030"},"hitachi_std":{"b":"Hitachi","n":"Все модели (код 8745)","keys":{"pwr":{"p":"necx","a":"8745","c":"17E8"},"up":{"p":"necx","a":"8745","c":"28D7"},"dn":{"p":"necx","a":"8745","c":"2CD3"},"lf":{"p":"necx","a":"8745","c":"2ED1"},"rt":{"p":"necx","a":"8745","c":"2AD5"},"ok":{"p":"necx","a":"8745","c":"21DE"},"menu":{"p":"necx","a":"8745","c":"20DF"},"src":{"p":"necx","a":"8745","c":"18E7"},"vup":{"p":"necx","a":"8745","c":"51AE"},"vdn":{"p":"necx","a":"8745","c":"50AF"},"mute":{"p":"necx","a":"8745","c":"52AD"}},"extra":[{"n":"Power ON","p":"necx","a":"8745","c":"1DE2"},{"n":"Power OFF","p":"necx","a":"8745","c":"1EE1"},{"n":"RGB 1","p":"necx","a":"8745","c":"10EF"},{"n":"RGB 2","p":"necx","a":"8745","c":"11EE"},{"n":"DVI","p":"necx","a":"8745","c":"12ED"},{"n":"Composite","p":"necx","a":"8745","c":"13EC"},{"n":"S-Video","p":"necx","a":"8745","c":"14EB"},{"n":"Component 1","p":"necx","a":"8745","c":"15EA"},{"n":"Component 2","p":"necx","a":"8745","c":"1BE4"},{"n":"Wireless","p":"necx","a":"8745","c":"16E9"},{"n":"Video","p":"necx","a":"8745","c":"19E6"},{"n":"Auto search","p":"necx","a":"8745","c":"1AE5"},{"n":"Reset","p":"necx","a":"8745","c":"22DD"},{"n":"Auto setup","p":"necx","a":"8745","c":"24DB"},{"n":"Position","p":"necx","a":"8745","c":"30CF"},{"n":"Blank","p":"necx","a":"8745","c":"41BE"}],"note":"Официальная таблица Hitachi"},"nec_custom":{"b":"NEC","n":"Свой профиль","keys":{},"extra":[],"note":"Готовых кодов не найдено: используйте «Подбор» / «Коды»"}};
for(const k in BR)BR[k].t=BR[k].b;
if(!BR[S.prof])S.prof='acer_h6517st';S.map=S.map||{};
const frame=(b,k)=>{const o=(S.map[b]||{})[k]||(BR[b]&&BR[b].keys[k]);if(!o)return null;try{return build(o)}catch(_e){return null}};
/* ===== передача ===== */
let emitter=null;const D={last:'—',ranges:'—',plug:'—'};const lg=m=>{const l=$('log');l.textContent=m};
async function tx(fr,label){
 if(!fr)return toast('Кнопка не назначена');
 $('chip').classList.remove('fire');void $('chip').offsetWidth;$('chip').classList.add('fire');vib(18);
 const rec=window.__tx=(window.__tx||[]);rec.push({f:fr.f,n:fr.p.length,label});
 lg((label||'')+' · '+fr.f+' Гц · '+fr.p.length+' интервалов');
 if(!IR)return;
 try{const r=await IR.transmit({frequency:fr.f,pattern:fr.p});D.last='OK '+(r&&r.frequency||fr.f)+' Гц';diag()}catch(e){const m=String(e.message||e);D.last='ОШИБКА: '+m;diag();toast(/no_emitter/.test(m)?'В телефоне нет ИК-передатчика':/not implemented|UNIMPLEMENTED/i.test(m)?'Нет ИК-плагина в APK':'Ошибка ИК: '+m)}
}
const send=(k)=>tx(frame(S.prof,k),BR[S.prof].n+' · '+k);
/* ===== пульт ===== */
let hold=null;
document.querySelectorAll('[data-k]').forEach(b=>{
 const k=b.dataset.k,fire=()=>{b.classList.remove('press');void b.offsetWidth;b.classList.add('press');send(k)};
 b.addEventListener('pointerdown',e=>{e.preventDefault();fire();if('rep' in b.dataset){hold=setTimeout(()=>{hold=setInterval(fire,S.rep)},380)}});
 const end=()=>{clearTimeout(hold);clearInterval(hold);hold=null};
 ['pointerup','pointerleave','pointercancel'].forEach(ev=>b.addEventListener(ev,end));
});
function renderCur(){const B=BR[S.prof];$('curi').innerHTML=SV('proj');$('curn').textContent=B.b+' '+B.n;$('curs').textContent=Object.keys(B.keys).length+Object.keys(S.map[S.prof]||{}).length+' кнопок';renderExtra()}
function renderExtra(){const B=BR[S.prof],L=$('extra');L.innerHTML='';$('extc').style.display=B.extra.length?'block':'none';B.extra.forEach(e=>{const b=document.createElement('button');b.className='k';b.style.cssText='height:46px;font-size:12px;color:var(--tx)';b.textContent=e.n;const f=()=>{b.classList.remove('press');void b.offsetWidth;b.classList.add('press');try{tx(build(e),BR[S.prof].n+' · '+e.n)}catch(x){toast(x.message)}};b.onpointerdown=ev=>{ev.preventDefault();f()};L.appendChild(b)})}
function renderBrands(){$('abr').textContent=BR[S.prof].b+' '+BR[S.prof].n;$('brands').innerHTML='';let last='';Object.entries(BR).forEach(([id,B])=>{if(B.b!==last){last=B.b;const s=document.createElement('div');s.className='sec';s.style.marginTop='14px';s.innerHTML=B.b+'<button class="btn g" style="float:right;padding:6px 12px;font-size:12px;margin-top:-6px">Включить</button>';const bb=B.b;s.querySelector('button').onclick=()=>{$('bsel').value=bb;go(2);if(!bt)$('bgo').click()};$('brands').appendChild(s)}const b=document.createElement('button');b.className='brand'+(id===S.prof?' on':'');b.innerHTML='<div class="ic">'+SV('proj')+'</div><div><b>'+B.n+'</b><span class="mut">'+(Object.keys(B.keys).length+B.extra.length)+' кнопок'+'</span></div><span class="ck">'+SV('check')+'</span>';b.onclick=()=>{S.prof=id;save();renderBrands();renderCur();vib(25);toast('Выбран: '+B.b+' '+B.n);go(0)};$('brands').appendChild(b)})}
/* ===== автоподбор ===== */
let bt=null,bq=[],bi=0;
const brandsList=()=>[...new Set(Object.values(BR).map(x=>x.b))];
brandsList().forEach(b=>{const o=document.createElement('option');o.value=b;o.textContent=b;$('bsel').appendChild(o)});
{const o=document.createElement('option');o.value='*';o.textContent='Все бренды';$('bsel').appendChild(o)}
function bStop(){clearInterval(bt);bt=null;$('auto2').classList.remove('run');$('bgo').innerHTML=SV('power')+'Включить';$('bok').style.display='none'}
function bQueue(sel){const m=new Map();Object.entries(BR).forEach(([id,B])=>{if(sel!=='*'&&B.b!==sel)return;const c=[];if(B.keys.pwr)c.push(B.keys.pwr);B.extra.forEach(e=>{if(/^power( on)?$/i.test(e.n))c.push(e)});c.forEach(x=>{const k=x.p+x.a+x.c;if(!m.has(k))m.set(k,{code:x,ids:[]});m.get(k).ids.push(id)})});return[...m.values()]}
function bStep(){if(bi>=bq.length){bStop();$('bs').textContent='Не сработало';$('bcur').textContent='';$('bh').textContent='Все коды бренда отправлены. Проверьте, что ИК-порт направлен на проектор, или попробуйте другой бренд / ручной перебор ниже.';return}
 const q=bq[bi];window.__bcur=q;$('bs').textContent='Код '+(bi+1)+' из '+bq.length;$('bcur').textContent=q.ids.map(i=>BR[i].b+' '+BR[i].n).join(', ');$('bh').textContent='Отправляю «Включить»… Если проектор включился — нажмите «Сработало».';bi++;try{tx(build(q.code),'auto '+q.ids[0])}catch(e){}}
$('bgo').onclick=()=>{if(bt){bStop();return}bq=bQueue($('bsel').value);bi=0;
 if(!bq.length){$('bs').textContent='Нет кодов';$('bh').textContent='Для этого бренда нет готовых кодов. Используйте ручной перебор NEC ниже или вкладку «Коды».';return}
 $('auto2').classList.add('run');$('bgo').innerHTML=SV('stop')+'Стоп';$('bok').style.display='';bStep();bt=setInterval(bStep,2200)};
$('bok').onclick=()=>{const q=window.__bcur;if(!q)return;bStop();S.prof=q.ids[0];save();renderBrands();renderCur();$('bs').textContent='Найдено';$('bcur').textContent='';toast('Выбран: '+BR[S.prof].b+' '+BR[S.prof].n);go(0)};
let at=null,gen=null,curC=null;
const rng=s=>{const o=[];s.split(',').forEach(t=>{t=t.trim();if(!t)return;const m=t.split('-').map(x=>parseInt(x,16));if(m.some(isNaN))throw Error('Неверный диапазон');const lo=m[0],hi=m.length>1?m[1]:m[0];for(let v=lo;v<=hi;v++)o.push(v)});return o};
function aStop(){clearInterval(at);at=null;$('auto').classList.remove('run');$('astart').innerHTML=SV('play')+'Старт';$('aok').style.display='none'}
function* gn(A,C){for(const a of A)for(const c of C)yield[a,c]}
function aStep(){const n=gen.next();if(n.done){aStop();$('as').textContent='Перебор окончен';return}const[a,c]=n.value,x=a>255?a.toString(16).padStart(4,'0'):a.toString(16).padStart(2,'0'),y=c.toString(16).padStart(2,'0');curC={p:'nec',a:x,c:y};$('as').textContent='NEC '+x.toUpperCase()+' / '+y.toUpperCase();$('acur').textContent='адрес '+x+' · команда '+y;tx(enc.nec(a,c),'scan '+x+'/'+y)}
$('astart').onclick=()=>{if(at){aStop();return}try{gen=gn(rng($('aad').value),rng($('acm').value))}catch(e){return toast(e.message)}
 $('auto').classList.add('run');$('astart').innerHTML=SV('stop')+'Стоп';$('aok').style.display='';aStep();at=setInterval(aStep,+$('ait').value)};
$('aok').onclick=()=>{if(!curC)return;aStop();assign(S.prof,$('akey').value,curC);$('ah').textContent='Сохранено: '+curC.a+'/'+curC.c+' → '+$('akey').selectedOptions[0].text;toast('Кнопка назначена')};
function assign(b,k,o){(S.map[b]=S.map[b]||{})[k]={p:o.p,a:o.a,c:o.c,x:o.x||'',fr:o.fr||''};save();renderCur()}
$('ait').value=350;$('aiv').textContent=350;$('ait').oninput=e=>$('aiv').textContent=e.target.value;
KEYS.forEach(([k,n])=>{['akey','ckey'].forEach(id=>{const o=document.createElement('option');o.value=k;o.textContent=n;$(id).appendChild(o)})});
$('cas').onclick=()=>{try{const o=cur();build(o);assign(S.prof,$('ckey').value,o);toast(BR[S.prof].n+': «'+$('ckey').selectedOptions[0].text+'» назначена')}catch(e){toast(e.message)}};
/* ===== свои коды ===== */
const P=$('proto');
P.onchange=()=>{const v=P.value,t=v==='pronto'||v==='raw';$('f_ac').style.display=t?'none':'flex';$('f_txt').style.display=t?'block':'none';$('f_fr').style.display=v==='raw'?'block':'none';$('txl').textContent=v==='raw'?'Интервалы (мкс через запятую/пробел)':'Pronto код'};
const hx=s=>{const n=parseInt(s,16);if(isNaN(n)||n<0||n>255)throw Error('hex 00–FF');return n};
function build(o){if(o.p==='pronto')return pronto(o.x);if(o.p==='raw'){const p=o.x.split(/[\s,]+/).filter(Boolean).map(Number);if(p.length<2||p.some(v=>!(v>0)))throw Error('Неверные интервалы');return{f:+o.fr||38000,p}}if(o.p==='necx'){if(!/^[0-9a-f]{4}$/i.test(o.a)||!/^([0-9a-f]{2}|[0-9a-f]{4})$/i.test(o.c))throw Error('necx: адрес 4 hex, команда 2 или 4 hex');return enc.necx(o.a,o.c)}const a=parseInt(o.a,16);if(isNaN(a)||a<0||a>65535)throw Error('Адрес hex 00–FFFF');return enc[o.p](o.p==='nec'?a:hx(o.a),hx(o.c))}
const cur=()=>({p:P.value,a:$('ad').value,c:$('cm').value,x:$('tx').value,fr:$('fr').value});
$('csend').onclick=()=>{try{tx(build(cur()),'custom')}catch(e){toast(e.message)}};
$('csave').onclick=()=>{try{const o=cur();build(o);o.n=$('nmv').value.trim()||('Код '+(S.codes.length+1));S.codes.unshift(o);save();renderSaved();toast('Сохранено')}catch(e){toast(e.message)}};
function renderSaved(){const L=$('saved');L.innerHTML=S.codes.length?'':'<div class="mut">Пока пусто</div>';S.codes.forEach((o,i)=>{const r=document.createElement('div');r.className='sc';r.innerHTML='<b></b><button class="btn" data-s>'+SV('ir')+'</button><button class="btn g" data-d>'+SV('trash')+'</button>';r.firstChild.textContent=o.n;r.querySelector('[data-s]').onclick=()=>{try{tx(build(o),o.n)}catch(e){toast(e.message)}};r.querySelector('[data-d]').onclick=()=>{S.codes.splice(i,1);save();renderSaved()};L.appendChild(r)})}
/* ===== опции ===== */
function diag(){const e=$('dg');if(!e)return;e.textContent=['Capacitor: '+(Cap?'да':'нет'),'Нативное приложение: '+(NATIVE?'да':'нет (браузер)'),'Плагин Ir: '+D.plug,'ИК-передатчик: '+(emitter===null?'—':emitter?'есть':'нет'),'Диапазоны, Гц: '+D.ranges,'Последняя отправка: '+D.last].join('\n')}
async function irStatus(){let t,c;if(!NATIVE){t='Демо';c='';$('irs').textContent='Демо-режим'}
 else{let miss=false;try{emitter=(await IR.hasEmitter()).has}catch(e){emitter=false;miss=/not implemented|UNIMPLEMENTED/i.test(String(e&&(e.message||e.code||e)))}
  D.plug=miss?'НЕ найден':'отвечает';if(emitter){try{const r=await IR.getRanges();D.ranges=(r.ranges||[]).map(x=>x.min+'–'+x.max).join(', ')||'—'}catch(e){D.ranges='ошибка'}}diag();
 t=miss?'Нет ИК-плагина':emitter?'ИК готов':'Нет ИК-порта';c=emitter?'ok':'bad';$('irs').textContent=miss?'Нет ИК-плагина в APK':emitter?'ИК-передатчик найден':'ИК-передатчик не найден'}
 $('chip').className='chip '+c;$('chipt').textContent=t;if(!NATIVE){D.plug='—';diag()}}
$('test').onclick=()=>send('pwr');
$('vib').checked=S.vib;$('vib').onchange=e=>{S.vib=e.target.checked;save()};
$('rp').value=S.rep;$('rv').textContent=S.rep;$('rp').oninput=e=>{S.rep=+e.target.value;$('rv').textContent=S.rep;save()};
function go(t){document.querySelectorAll('section').forEach((s,i)=>s.classList.toggle('on',i==t));document.querySelectorAll('nav button').forEach(b=>b.classList.toggle('on',+b.dataset.t===t));if(t!==2){aStop();bStop()}vib(10)}
$('nav').onclick=e=>{const b=e.target.closest('button');if(b)go(+b.dataset.t)};
document.querySelectorAll('[data-go]').forEach(b=>b.onclick=()=>go(+b.dataset.go));
const th=()=>{document.documentElement.classList.toggle('light',S.light);$('theme').innerHTML=SV(S.light?'moon':'sun')};$('theme').onclick=()=>{S.light=!S.light;save();th()};
th();
(function(){const c=$('snow'),x=c.getContext('2d');let W,H,F=[],dpr=Math.min(devicePixelRatio||1,2);
const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
function sz(){W=c.width=innerWidth*dpr;H=c.height=innerHeight*dpr;const n=Math.round(innerWidth*innerHeight/9000);F=[];for(let i=0;i<n;i++)F.push(mk(true))}
function mk(r){const d=Math.random();return{x:Math.random()*W,y:r?Math.random()*H:-10,r:(0.8+d*2.6)*dpr,v:(0.25+d*0.9)*dpr,ph:Math.random()*6.28,a:.35+d*.55}}
let t=0;function f(){t+=.01;x.clearRect(0,0,W,H);const wind=Math.sin(t*.6)*.5*dpr;
 for(const s of F){s.y+=s.v;s.x+=Math.sin(t*2+s.ph)*.4*dpr+wind*(s.r/(3*dpr));if(s.y>H+10||s.x<-20||s.x>W+20){Object.assign(s,mk(false));s.x=Math.random()*W}
  x.beginPath();x.fillStyle='rgba(255,255,255,'+s.a+')';x.arc(s.x,s.y,s.r,0,6.283);x.fill()}
 requestAnimationFrame(f)}
sz();addEventListener('resize',sz);if(!reduce)f();else{sz();F.forEach(s=>{x.beginPath();x.fillStyle='rgba(255,255,255,'+s.a+')';x.arc(s.x,s.y,s.r,0,6.283);x.fill()})}
document.documentElement.classList.contains('light');})();
renderCur();renderBrands();renderSaved();irStatus();
</script></body></html>
''',
    '.github/workflows/build.yml': r'''name: Build APK
on:
  push:
    branches: [main, master]
  workflow_dispatch:
jobs:
  apk:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - uses: actions/setup-node@v5
        with: { node-version: 22 }
      - uses: actions/setup-java@v5
        with: { distribution: temurin, java-version: 17 }
      - name: Locate project
        run: |
          F=$(find . -type f -path '*/www/index.html' -not -path '*/node_modules/*' -not -path '*/android/*' | head -1)
          if [ -n "$F" ]; then
            D=$(dirname "$(dirname "$F")")
          else
            F=$(find . -type f -name index.html -not -path '*/node_modules/*' -not -path '*/android/*' -not -path '*/.git/*' | head -1)
            if [ -z "$F" ]; then echo "ERROR: index.html not found in the repository"; exit 1; fi
            D=$(dirname "$F")
            mkdir -p "$D/www"
            cp "$F" "$D/www/index.html"
          fi
          echo "Project dir: $D"
          echo "APPDIR=$D" >> "$GITHUB_ENV"
          cd "$D"
          if [ ! -f package.json ]; then
          cat > package.json <<'J'
          {
            "name": "nebula-link",
            "version": "2.0.0",
            "private": true,
            "dependencies": {
              "@capacitor/android": "^6.1.2",
              "@capacitor/cli": "^6.1.2",
              "@capacitor/core": "^6.1.2"
            }
          }
          J
          fi
          if [ ! -f capacitor.config.json ]; then
          cat > capacitor.config.json <<'J'
          {
            "appId": "com.nebula.link",
            "appName": "Nebula Link",
            "webDir": "www",
            "android": { "backgroundColor": "#05060a" }
          }
          J
          fi
          ls -la
      - name: Install
        working-directory: ${{ env.APPDIR }}
        run: npm install --no-audit --no-fund
      - name: Add Android
        working-directory: ${{ env.APPDIR }}
        run: npx cap add android
      - name: IR plugin and permissions
        working-directory: ${{ env.APPDIR }}
        run: |
          D=android/app/src/main/java/com/nebula/link
          mkdir -p $D
          cat > $D/IrPlugin.java <<'JAVA'
          package com.nebula.link;

          import android.content.Context;
          import android.hardware.ConsumerIrManager;
          import com.getcapacitor.JSArray;
          import com.getcapacitor.JSObject;
          import com.getcapacitor.Plugin;
          import com.getcapacitor.PluginCall;
          import com.getcapacitor.PluginMethod;
          import com.getcapacitor.annotation.CapacitorPlugin;

          @CapacitorPlugin(name = "Ir")
          public class IrPlugin extends Plugin {
              private ConsumerIrManager mgr() {
                  return (ConsumerIrManager) getContext().getSystemService(Context.CONSUMER_IR_SERVICE);
              }

              @PluginMethod
              public void hasEmitter(PluginCall call) {
                  JSObject r = new JSObject();
                  boolean has = false;
                  try {
                      ConsumerIrManager m = mgr();
                      has = m != null && m.hasIrEmitter();
                  } catch (Exception e) {
                      has = false;
                  }
                  r.put("has", has);
                  call.resolve(r);
              }

              @PluginMethod
              public void getRanges(PluginCall call) {
                  JSObject res = new JSObject();
                  JSArray a = new JSArray();
                  try {
                      ConsumerIrManager m = mgr();
                      if (m != null) {
                          ConsumerIrManager.CarrierFrequencyRange[] rs = m.getCarrierFrequencies();
                          if (rs != null) {
                              for (ConsumerIrManager.CarrierFrequencyRange x : rs) {
                                  JSObject o = new JSObject();
                                  o.put("min", x.getMinFrequency());
                                  o.put("max", x.getMaxFrequency());
                                  a.put(o);
                              }
                          }
                      }
                  } catch (Exception e) {
                  }
                  res.put("ranges", a);
                  call.resolve(res);
              }

              @PluginMethod
              public void transmit(PluginCall call) {
                  ConsumerIrManager m = mgr();
                  if (m == null || !m.hasIrEmitter()) { call.reject("no_emitter"); return; }
                  Integer f = call.getInt("frequency");
                  JSArray arr = call.getArray("pattern");
                  if (f == null || arr == null) { call.reject("bad_args"); return; }
                  try {
                      int freq = f;
                      ConsumerIrManager.CarrierFrequencyRange[] rs = m.getCarrierFrequencies();
                      if (rs != null && rs.length > 0) {
                          boolean ok = false;
                          int best = freq;
                          int bd = Integer.MAX_VALUE;
                          for (ConsumerIrManager.CarrierFrequencyRange x : rs) {
                              int lo = x.getMinFrequency();
                              int hi = x.getMaxFrequency();
                              if (freq >= lo && freq <= hi) { ok = true; break; }
                              int d = freq < lo ? lo - freq : freq - hi;
                              if (d < bd) { bd = d; best = freq < lo ? lo : hi; }
                          }
                          if (!ok) freq = best;
                      }
                      int[] p = new int[arr.length()];
                      for (int i = 0; i < p.length; i++) p[i] = arr.getInt(i);
                      m.transmit(freq, p);
                      JSObject r = new JSObject();
                      r.put("frequency", freq);
                      call.resolve(r);
                  } catch (Exception e) {
                      call.reject(String.valueOf(e.getMessage()));
                  }
              }
          }
          JAVA
          cat > $D/MainActivity.java <<'JAVA'
          package com.nebula.link;

          import android.os.Bundle;
          import com.getcapacitor.BridgeActivity;

          public class MainActivity extends BridgeActivity {
              @Override
              public void onCreate(Bundle savedInstanceState) {
                  registerPlugin(IrPlugin.class);
                  super.onCreate(savedInstanceState);
              }
          }
          JAVA
          python3 - <<'PY'
          p='android/app/src/main/AndroidManifest.xml'
          s=open(p,encoding='utf-8').read()
          add=''
          if 'android.permission.TRANSMIT_IR' not in s:
              add+='    <uses-permission android:name="android.permission.TRANSMIT_IR" />\n'
          add+='    <uses-feature android:name="android.hardware.consumerir" android:required="false" />\n'
          i=s.rindex('</manifest>')
          open(p,'w',encoding='utf-8').write(s[:i]+add+s[i:])
          PY
          cat android/app/src/main/AndroidManifest.xml
      - name: Sync
        working-directory: ${{ env.APPDIR }}
        run: npx cap sync android
      - name: Gradle
        working-directory: ${{ env.APPDIR }}
        run: |
          chmod +x android/gradlew
          cd android && ./gradlew assembleDebug --stacktrace --no-daemon
      - name: Verify IR is inside APK
        working-directory: ${{ env.APPDIR }}
        run: |
          APK=android/app/build/outputs/apk/debug/app-debug.apk
          unzip -p $APK 'classes*.dex' | grep -a -c 'com/nebula/link/IrPlugin' | grep -qv '^0$' || { echo "IrPlugin NOT in APK"; exit 1; }
          echo "IrPlugin found in APK"
      - uses: actions/upload-artifact@v4
        with:
          name: nebula-link-apk
          path: ${{ env.APPDIR }}/android/app/build/outputs/apk/debug/app-debug.apk
''',
    'native/IrPlugin.java': r'''package com.nebula.link;

import android.content.Context;
import android.hardware.ConsumerIrManager;
import com.getcapacitor.JSArray;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

@CapacitorPlugin(name = "Ir")
public class IrPlugin extends Plugin {
    private ConsumerIrManager mgr() {
        return (ConsumerIrManager) getContext().getSystemService(Context.CONSUMER_IR_SERVICE);
    }

    @PluginMethod
    public void hasEmitter(PluginCall call) {
        JSObject r = new JSObject();
        boolean has = false;
        try {
            ConsumerIrManager m = mgr();
            has = m != null && m.hasIrEmitter();
        } catch (Exception e) {
            has = false;
        }
        r.put("has", has);
        call.resolve(r);
    }

    @PluginMethod
    public void getRanges(PluginCall call) {
        JSObject res = new JSObject();
        JSArray a = new JSArray();
        try {
            ConsumerIrManager m = mgr();
            if (m != null) {
                ConsumerIrManager.CarrierFrequencyRange[] rs = m.getCarrierFrequencies();
                if (rs != null) {
                    for (ConsumerIrManager.CarrierFrequencyRange x : rs) {
                        JSObject o = new JSObject();
                        o.put("min", x.getMinFrequency());
                        o.put("max", x.getMaxFrequency());
                        a.put(o);
                    }
                }
            }
        } catch (Exception e) {
        }
        res.put("ranges", a);
        call.resolve(res);
    }

    @PluginMethod
    public void transmit(PluginCall call) {
        ConsumerIrManager m = mgr();
        if (m == null || !m.hasIrEmitter()) { call.reject("no_emitter"); return; }
        Integer f = call.getInt("frequency");
        JSArray arr = call.getArray("pattern");
        if (f == null || arr == null) { call.reject("bad_args"); return; }
        try {
            int freq = f;
            ConsumerIrManager.CarrierFrequencyRange[] rs = m.getCarrierFrequencies();
            if (rs != null && rs.length > 0) {
                boolean ok = false;
                int best = freq;
                int bd = Integer.MAX_VALUE;
                for (ConsumerIrManager.CarrierFrequencyRange x : rs) {
                    int lo = x.getMinFrequency();
                    int hi = x.getMaxFrequency();
                    if (freq >= lo && freq <= hi) { ok = true; break; }
                    int d = freq < lo ? lo - freq : freq - hi;
                    if (d < bd) { bd = d; best = freq < lo ? lo : hi; }
                }
                if (!ok) freq = best;
            }
            int[] p = new int[arr.length()];
            for (int i = 0; i < p.length; i++) p[i] = arr.getInt(i);
            m.transmit(freq, p);
            JSObject r = new JSObject();
            r.put("frequency", freq);
            call.resolve(r);
        } catch (Exception e) {
            call.reject(String.valueOf(e.getMessage()));
        }
    }
}
''',
    'native/MainActivity.java': r'''package com.nebula.link;

import android.os.Bundle;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
    @Override
    public void onCreate(Bundle savedInstanceState) {
        registerPlugin(IrPlugin.class);
        super.onCreate(savedInstanceState);
    }
}
''',
}
for path,text in FILES.items():
    full=os.path.join(ROOT,path)
    os.makedirs(os.path.dirname(full),exist_ok=True)
    open(full,'w',encoding='utf-8',newline='\n').write(text)
    print('создан:',full)
print('Готово!')
