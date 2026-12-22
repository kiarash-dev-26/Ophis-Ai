<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ophis</title>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@400;600&family=Noto+Sans+JP:wght@400;600&display=swap" onload="this.onload=null;this.rel='stylesheet'">
<style>
:root{--bg:#ffffff;--panel:#f3effb;--card:#ffffff;--line:#ddd3f0;--ink:#1a1424;--dim:#6b6280;--eye:#7b3fe4;--mine:#ebe2fc;--err:#b3261e;color-scheme:light}
*{box-sizing:border-box}
html,body{height:100%;margin:0}
body{background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;display:flex;overflow:hidden}
button,input,select,textarea{font:inherit;color:inherit}
button{cursor:pointer;border:1px solid var(--line);background:var(--card);border-radius:10px;padding:6px 14px;font-size:14px}
button:hover{background:var(--mine)}
button:focus-visible,textarea:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid var(--eye);outline-offset:2px}
aside{width:270px;background:var(--panel);border-inline-end:1px solid var(--line);display:flex;flex-direction:column;padding:16px 12px;gap:10px;flex-shrink:0}
.brand{display:flex;align-items:center;gap:8px;padding:0 6px 6px;font:600 23px Georgia,serif;color:var(--ink)}
.brand svg,.empty svg,.spin svg{color:var(--eye)}
#nav{display:flex;flex-direction:column;gap:2px}
#nav button,#cfg{text-align:start;border-color:transparent;background:none}
#nav button:hover,#cfg:hover,#nav button.on{background:var(--mine)}
#new{background:var(--eye);border-color:var(--eye);color:#fff;font-weight:600}
#new:hover{background:var(--eye);filter:brightness(1.08)}
#list{flex:1;min-height:60px;overflow:auto;display:flex;flex-direction:column;gap:2px;border-top:1px solid var(--line);padding-top:10px;font-size:14px}
.item{display:flex;align-items:center;gap:6px;border-radius:8px;padding:5px 10px;cursor:pointer;color:var(--dim)}
.item.on,.item:hover{background:var(--mine);color:var(--ink)}
.item span{flex:1;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
.item b{font-weight:400;opacity:.6;padding:0 4px}
main{flex:1;display:flex;flex-direction:column;min-width:0}
header{display:none;align-items:center;gap:12px;padding:10px 14px;border-bottom:1px solid var(--line)}
#msgs{flex:1;overflow:auto;padding:28px 16px}
.wrap{max-width:740px;margin:0 auto;display:flex;flex-direction:column;gap:22px}
.m{white-space:pre-wrap;word-break:break-word}
.m.user{align-self:flex-end;background:var(--mine);border-radius:18px;padding:9px 16px;max-width:85%}
.m.err{color:var(--err)}
.empty{text-align:center;margin-top:20vh;color:var(--dim)}
.empty h1{margin:10px 0 4px;color:var(--ink);font:400 34px Georgia,serif}
.spin{animation:spin 2.4s linear infinite;display:inline-block;align-self:flex-start;line-height:0}
@keyframes spin{to{transform:rotate(360deg)}}
@media (prefers-reduced-motion:reduce){.spin{animation:none}}
form{padding:8px 16px 18px}
.box{max-width:740px;margin:0 auto;display:flex;gap:8px;align-items:flex-end;background:var(--card);border:1px solid var(--line);border-radius:22px;padding:10px 10px 10px 14px;box-shadow:0 4px 18px rgba(0,0,0,.06)}
.box:focus-within{border-color:var(--dim)}
textarea{flex:1;resize:none;background:none;border:0;max-height:180px;padding:6px}
textarea:focus-visible{outline:0}
#send{background:var(--eye);color:#fff;border:0;width:36px;height:36px;padding:0;font-size:20px;flex-shrink:0}
#send:hover{background:var(--eye);filter:brightness(1.08)}
#panel{display:none;flex:1;overflow:auto;padding:28px 16px}
#panel .wrap{gap:10px}
#panel h2{margin:12px 0 2px;font:400 24px Georgia,serif}
#panel input:not([type=checkbox]),#panel select{border:1px solid var(--line);border-radius:10px;padding:7px 11px;background:var(--card)}
input[type=checkbox]{accent-color:var(--eye)}
.row{display:flex;gap:8px;flex-wrap:wrap}
.row input{flex:1;min-width:140px}
.card2{display:flex;align-items:center;flex-wrap:wrap;gap:8px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px 14px;margin:6px 0}
.txt{flex:1;min-width:120px;word-break:break-word}
.tag{background:var(--mine);border-radius:8px;padding:0 8px;font-size:13px;color:var(--dim)}
.done .txt{text-decoration:line-through;opacity:.6}
.dim{color:var(--dim)}
.pri{background:var(--eye);color:#fff;border-color:var(--eye)}
.pri:hover{background:var(--eye);filter:brightness(1.08)}
.fld{display:flex;flex-direction:column;gap:4px;margin:8px 0;color:var(--dim)}
.out{white-space:pre-wrap;word-break:break-word;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px;margin:4px 0;font:14px/1.6 system-ui,sans-serif}
.out:empty{display:none}
@media (max-width:760px){
  aside{position:fixed;inset-block:0;left:0;z-index:4;transform:translateX(-100%);transition:transform .04s ease-out;overflow:auto}
  aside.open{transform:none;box-shadow:0 0 40px rgba(0,0,0,.3)}
  header{display:flex}
}
aside{width:260px;border:0;padding:10px}
.brand{font:600 18px system-ui,sans-serif;padding:6px 10px}
.brand svg{width:24px;height:24px}
#new{background:none;border-color:var(--line);color:var(--ink);text-align:start;font-weight:500}
#new:hover{background:var(--mine)}
header{display:flex;border:0;font-size:18px}
#menu{display:none;background:none;border:0}
.wrap,.box{max-width:768px}
.box{border-radius:28px;padding:8px 8px 8px 16px;align-items:flex-end;box-shadow:none}
#send{border-radius:50%}
.m.user{border-radius:22px;max-width:70%}
.empty{margin:0}
.empty svg{display:none}
.empty h1{display:none}
.empty div{font:500 28px/1.4 system-ui,sans-serif;color:var(--ink)}
main.home{justify-content:center;padding-bottom:12vh}
main.home header{margin-bottom:auto}
main.home #msgs{flex:0 0 auto}
main.home form{margin-bottom:auto}
@media (max-width:760px){#menu{display:block}main.home{padding-bottom:0}.m.user{max-width:85%}}
#new,#send,#new:hover,#send:hover{background:linear-gradient(135deg,#17111f,#7b3fe4);color:#fff;border:0}
.empty svg{display:inline-block;width:56px;height:56px;margin-bottom:10px}
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin-top:18px}
.chips button{border-radius:20px}
main.home form{order:0}
main.home header{margin-bottom:0}
main.home #msgs{margin-top:auto}
.turn{display:flex;flex-direction:column;gap:6px}
.turn.user{align-items:flex-end}
.turn .m.user{align-self:flex-end}
.who{color:var(--eye);line-height:0}
.who svg{width:22px;height:22px}
.acts{display:flex;gap:2px}
.acts button{border:0;background:none;padding:6px;color:var(--dim);line-height:0;border-radius:8px}
.acts button.on{color:var(--eye);background:var(--mine)}
/* slide-over drawer on every screen */
aside{position:fixed;inset-block:0;left:0;z-index:20;width:min(300px,82vw);transform:translateX(-105%);transition:transform .04s ease-out;will-change:transform;overflow:auto;border-radius:0 20px 20px 0}
aside.open{transform:none;box-shadow:0 0 40px rgba(30,15,60,.25)}
aside.open~main::after,#shade.open{content:"";position:fixed;inset:0;background:rgba(20,10,40,.35);z-index:10}
#menu{display:block;background:none;border:0;font-size:20px}
/* plus button and bottom sheet */
.box{padding-left:8px}
#plus{width:36px;height:36px;padding:0;border-radius:50%;font-size:22px;border:0;background:var(--mine);color:var(--eye);flex-shrink:0}
#sheet{position:fixed;left:0;right:0;bottom:0;z-index:15;margin:auto;max-width:560px;background:#fff;border-radius:24px 24px 0 0;padding:10px 16px calc(22px + env(safe-area-inset-bottom,0px));transform:translateY(105%);transition:transform .04s ease-out,visibility .04s;will-change:transform;visibility:hidden}
#sheet.open{transform:none;visibility:visible;box-shadow:0 -8px 30px rgba(30,15,60,.18)}
#sheet i{display:block;width:40px;height:4px;border-radius:4px;background:var(--line);margin:0 auto 14px}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:12px}
.tiles button{display:flex;flex-direction:column;align-items:center;gap:6px;padding:16px 4px;border-radius:16px;background:var(--panel)}
.tiles svg{color:var(--eye)}
.links button{display:block;width:100%;text-align:start;border:0;border-top:1px solid var(--line);border-radius:0;padding:12px 6px;background:none;font-size:15px}
#att{max-width:768px;margin:0 auto 8px;display:flex}
#att:empty{display:none}
#att span{display:flex;align-items:center;gap:8px;background:var(--mine);border-radius:12px;padding:6px 10px;font-size:14px;word-break:break-all}
#att img{width:40px;height:40px;object-fit:cover;border-radius:8px}
#menu{width:42px;height:42px;padding:0;display:flex;align-items:center;justify-content:center;border-radius:50%;border:1px solid var(--line)}
header{gap:12px}
#view{position:fixed;inset:0;z-index:30;background:#000;display:none;flex-direction:column}
#view.open{display:flex}
#view video{flex:1;min-height:0;width:100%;object-fit:contain}
#view div{display:flex;justify-content:space-between;align-items:center;padding:18px 24px calc(24px + env(safe-area-inset-bottom,0px))}
#view button{background:none;border:0;color:#fff;width:72px}
#view #snap{width:72px;height:72px;border-radius:50%;background:#fff;border:5px solid var(--eye)}
button{touch-action:manipulation;-webkit-tap-highlight-color:transparent}
button:active{opacity:.65}
#send[hidden]{display:none}
.edit{align-self:stretch;background:var(--mine);border-radius:18px;padding:10px}
.edit textarea{display:block;width:100%;min-height:70px}
.edit div{display:flex;justify-content:flex-end;gap:8px;margin-top:8px}
.acts span{font-size:13px;color:var(--dim);align-self:center}
#find{width:100%;flex-shrink:0;border:1px solid var(--line);border-radius:999px;padding:9px 16px;background:#fff}
aside.searching #nav{display:none}
#foot{display:flex;justify-content:space-between;align-items:center;gap:8px;position:sticky;bottom:0;background:var(--panel);padding-top:6px}
#foot #new{border-radius:999px;padding:11px 20px;box-shadow:0 4px 14px rgba(60,20,120,.3)}
#msgs{overscroll-behavior:contain}
#pull{position:fixed;left:50%;bottom:110px;z-index:5;width:46px;height:46px;margin-left:-23px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:22px;color:var(--eye);background:conic-gradient(var(--eye) calc(var(--p,0)*1turn),var(--line) 0);pointer-events:none;opacity:0}
#pull b{width:38px;height:38px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;font-weight:400}
#glass{margin-inline-start:auto;width:40px;height:40px;padding:0;border-radius:50%;display:flex;align-items:center;justify-content:center;color:var(--ink);font-family:system-ui}
#glass svg{color:inherit}
#find[hidden]{display:none}
.hit{flex-direction:column;align-items:stretch;gap:0}
.hit span{flex:none}
.hit small{color:var(--dim);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.turn.found{background:var(--mine);border-radius:16px;box-shadow:0 0 0 8px var(--mine)}
.head{display:flex;align-items:center}
#foot #new{display:flex;align-items:center;gap:8px}
#gear{width:44px;height:44px;padding:0;border-radius:50%;display:flex;align-items:center;justify-content:center;background:#fff}
#setpage{position:fixed;inset:0;z-index:25;background:var(--panel);overflow:auto;padding:14px 16px;display:none}
#setpage.open{display:block}
#setpage .inner{max-width:560px;margin:0 auto}
.sethead{display:flex;align-items:center;gap:14px;font-size:19px;margin-bottom:8px}
#setback{width:42px;height:42px;padding:0;border-radius:50%;font-size:24px;line-height:1}
#setpage small{display:block;color:var(--dim);margin:18px 8px 6px}
.group{background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden}
.group>*{display:flex;justify-content:space-between;align-items:center;width:100%;min-height:56px;padding:10px 16px;border:0;border-radius:0;background:none;font-size:16px;flex-wrap:wrap;gap:8px}
.group>*+*{border-top:1px solid var(--line)}
.group i{font-style:normal;color:var(--dim);font-size:20px}
.voice-settings .voice-pref{display:flex;align-items:center;justify-content:space-between;gap:12px;width:100%;min-height:56px;padding:10px 16px;color:var(--ink);font-size:15px}
.voice-settings .voice-pref+ .voice-pref{border-top:1px solid var(--line)}
.voice-settings select{min-width:140px;border:1px solid var(--line);border-radius:10px;padding:8px 10px;background:#fff;color:var(--ink);font:inherit}
.langs{display:flex;background:var(--panel);border-radius:999px;padding:3px}
.langs button{border:0;border-radius:999px;background:none}
.langs button.on{background:var(--eye);color:#fff}
#gear{background:var(--mine);border:0;color:var(--eye)}
#gear svg{width:24px;height:24px;stroke-width:1.9;transition:transform .15s ease-out}
#gear:active svg{transform:rotate(60deg)}
.m.md{white-space:normal}
.md>*{margin:0 0 10px}
.md>*:last-child{margin-bottom:0}
.md h4{font-size:18px}
.md ul,.md ol{padding-inline-start:22px}
.md code{font:14px ui-monospace,monospace;background:var(--mine);border-radius:6px;padding:1px 5px}
.code{background:#1c1826;color:#ece9f4;border-radius:14px;overflow:hidden}
.code>div{display:flex;justify-content:space-between;align-items:center;padding:4px 8px 4px 14px;font-size:13px;background:#2e2840}
.code>div button{background:none;border:0;color:#d9c9ff}
.code pre{margin:0;padding:14px;overflow-x:auto;font:13px/1.6 ui-monospace,monospace;text-align:left}
#mic,#vm{width:36px;height:36px;padding:0;border-radius:50%;border:0;flex-shrink:0;display:flex;align-items:center;justify-content:center}
#mic{background:none;color:inherit;opacity:.8}
#mic.on{color:#fff;background:#d6455d;opacity:1}
#vm{background:var(--eye);color:#fff}
#vm[hidden]{display:none}
#voice{position:fixed;inset:0;z-index:40;display:none;flex-direction:column;align-items:center;justify-content:space-between;background:linear-gradient(180deg,#f1ecff,#fff 65%);padding:calc(24px + env(safe-area-inset-top,0px)) 24px calc(32px + env(safe-area-inset-bottom,0px))}
#voice.open{display:flex}
#voice .orbwrap{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px}
#orb{width:150px;height:150px;border-radius:50%;padding:0;border:0;background:radial-gradient(circle at 35% 30%,#d3c6ff,var(--eye) 72%);box-shadow:0 0 70px rgba(106,79,216,.35)}
#orb.listening{animation:breathe 2.6s ease-in-out infinite}
#orb.speaking{animation:breathe .9s ease-in-out infinite}
#orb.thinking{animation:fade 1.1s ease-in-out infinite}
@keyframes breathe{50%{transform:scale(1.13)}}
@keyframes fade{50%{opacity:.45}}
@media (prefers-reduced-motion:reduce){#orb{animation:none!important}}

.vlangbar{width:min(100%,520px);display:flex;justify-content:center;gap:12px;flex-wrap:wrap}
.vlangbar label{display:flex;align-items:center;gap:7px;font-size:13px;color:var(--dim)}
.vlangbar select{max-width:150px;border:1px solid var(--line);border-radius:10px;padding:8px 10px;background:#fff;color:#222;font:inherit}
@media(max-width:420px){.vlangbar{gap:8px}.vlangbar select{max-width:128px}}
#vstat{font-size:18px;color:var(--dim);min-height:28px;text-align:center}
.vmbar{display:flex;gap:44px}
.vmbar button{width:68px;height:68px;padding:0;border-radius:50%;display:flex;align-items:center;justify-content:center;border:1px solid var(--line);background:#fff;color:inherit}
.vmbar #vend{background:#1d1a2e;color:#fff;border:0}
.vmbar #vmute[aria-pressed=true]{background:#d6455d;color:#fff;border:0}
.tiles{grid-template-columns:repeat(4,1fr)!important}
.tiles button{font-size:13px}
#imgchip{max-width:768px;margin:0 auto 8px;display:flex}
#imgchip span{flex-wrap:wrap;display:flex;align-items:center;gap:8px;background:var(--mine);border-radius:12px;padding:6px 10px;font-size:14px}
#imgchip select{border:1px solid var(--line);border-radius:8px;background:var(--bg);color:inherit;font:inherit;font-size:13px;padding:2px 6px}
#imgchip button{border:0;background:none;padding:0 4px;font-size:16px}
.genimg{display:block;max-width:100%;border-radius:14px;margin-top:10px}
.genrow{display:flex;gap:8px;margin-top:8px;flex-wrap:wrap}
.genrow a,.genrow button{font-size:13px;border:1px solid var(--line);border-radius:10px;padding:4px 10px;background:var(--bg);color:inherit;text-decoration:none;cursor:pointer}
#gear,#gear:active{background:linear-gradient(135deg,#17111f,#7b3fe4);color:#fff;border:0;box-shadow:0 4px 14px rgba(60,20,120,.3)}
#gear svg,#gear:active svg{width:22px;height:22px;transform:none}
.profile{display:flex;flex-direction:column;align-items:center;gap:10px;padding:14px 0 4px;font-size:18px}
.avatar{width:76px;height:76px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#17111f,#7b3fe4);color:#fff}
html,body{height:100dvh}
body{font-family:system-ui,-apple-system,"Segoe UI",Roboto,"Vazirmatn","Noto Sans JP","Hiragino Sans","Yu Gothic",sans-serif;-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility;-webkit-text-size-adjust:100%}
.md{font-size:16.5px;line-height:1.75}
.md h3{font-size:20px;line-height:1.35;margin-top:18px}
.md h4{font-size:18px;line-height:1.4;margin-top:14px}
.md h5{font-size:16.5px;margin-top:12px}
.md li{margin:4px 0}
.md blockquote{margin:0 0 10px;padding:4px 14px;border-inline-start:3px solid var(--eye);color:var(--dim);background:var(--panel);border-radius:8px}
.md hr{border:0;border-top:1px solid var(--line);margin:16px 0}
.md a{color:var(--eye);text-decoration:underline;text-underline-offset:2px;word-break:break-word}
.md .tbl{overflow-x:auto}
.md table{border-collapse:collapse;min-width:100%;font-size:15px}
.md th,.md td{border:1px solid var(--line);padding:6px 10px;text-align:start;vertical-align:top}
.md th{background:var(--panel)}
.md img,.genimg{max-width:100%;height:auto}
.genimg{cursor:zoom-in}
#lightbox{position:fixed;inset:0;z-index:60;background:rgba(10,8,18,.9);display:none;align-items:center;justify-content:center;padding:16px;cursor:zoom-out}
#lightbox.open{display:flex}
#lightbox img{max-width:100%;max-height:100%;border-radius:10px}

/* Image creation mode: prompt-first, no mode chip or tile */
#imgmode{width:34px;height:36px;flex:0 0 34px;padding:0;border:0;border-radius:50%;background:transparent;color:var(--dim);display:flex;align-items:center;justify-content:center}
#imgmode:hover{background:var(--panel);color:var(--eye)}
#imgmode.on{background:var(--mine);color:var(--eye)}
.box.image-mode{border-color:rgba(123,63,228,.48);box-shadow:0 0 0 2px rgba(123,63,228,.07)}
.box.image-mode textarea::placeholder{color:var(--eye)}

/* Voice conversation: immersive full-screen layout with unobtrusive controls */
#voice{background:radial-gradient(ellipse at 50% 42%,#e8e2ff 0%,#d9d3f5 24%,#f7f5fc 62%,#fff 100%);color:#211b30;padding:calc(18px + env(safe-area-inset-top,0px)) 22px calc(28px + env(safe-area-inset-bottom,0px));gap:12px}
.voice-top{width:min(100%,680px);display:grid;grid-template-columns:42px 1fr 42px;align-items:center;gap:10px}
.voice-top>div{display:flex;flex-direction:column;align-items:center;line-height:1.35}
.voice-top b{font-size:16px;font-weight:650;letter-spacing:.01em}
.voice-top span{font-size:12px;color:#777087;margin-top:3px}
.voice-top button{width:40px;height:40px;border:0;border-radius:50%;padding:0;background:rgba(255,255,255,.62);color:#4d4560;display:grid;place-items:center}
.voice-top button:hover{background:#fff}
.voice-top #vclose{font-size:27px;font-weight:300}
#voice .orbwrap{width:min(100%,680px);flex:1;gap:28px}
#orb{position:relative;width:clamp(170px,42vw,238px);height:clamp(170px,42vw,238px);border:0;background:radial-gradient(circle at 34% 27%,#fff 0%,#d9d0ff 14%,#9d83f2 39%,#7251d7 66%,#4a31a6 100%);box-shadow:inset -16px -18px 35px rgba(44,23,113,.22),inset 12px 12px 35px rgba(255,255,255,.55),0 0 70px rgba(116,83,220,.25),0 0 150px rgba(137,116,226,.14);overflow:hidden}
#orb:before,#orb:after{content:"";position:absolute;inset:10%;border-radius:50%;pointer-events:none}
#orb:before{background:radial-gradient(ellipse at 30% 28%,rgba(255,255,255,.72),transparent 42%),radial-gradient(ellipse at 70% 76%,rgba(87,54,190,.42),transparent 48%);filter:blur(8px)}
#orb:after{inset:-12%;border:1px solid rgba(255,255,255,.25);box-shadow:0 0 24px rgba(255,255,255,.15);animation:orbhalo 5s ease-in-out infinite}
#orb.listening{animation:orbfloat 3s ease-in-out infinite}
#orb.speaking{animation:orbfloat 1.15s ease-in-out infinite}
#orb.thinking{animation:orbthink 1.2s ease-in-out infinite}
@keyframes orbfloat{0%,100%{transform:scale(.97)}50%{transform:scale(1.055)}}
@keyframes orbthink{0%,100%{filter:saturate(.85);transform:scale(.98)}50%{filter:saturate(1.2);transform:scale(1.035)}}
@keyframes orbhalo{0%,100%{transform:scale(.94);opacity:.35}50%{transform:scale(1.08);opacity:.8}}
#vstat{max-width:min(90vw,520px);font-size:15px;line-height:1.5;color:#5e566f;min-height:44px;text-align:center;padding:0 10px}
.vlangbar{display:none;width:min(100%,460px);padding:12px 14px;border:1px solid rgba(116,97,160,.16);border-radius:18px;background:rgba(255,255,255,.72);box-shadow:0 8px 28px rgba(50,35,90,.07)}
.vlangbar.show{display:flex}
.vlangbar label{font-size:12px;color:#6b6379}
.vlangbar select{background:#fff;border-color:#e4def0;color:#282236}
.vmbar{width:min(100%,360px);justify-content:center;align-items:center;gap:22px}
.vmbar button{width:58px;height:58px;background:rgba(255,255,255,.82);border:1px solid rgba(105,88,150,.16);box-shadow:0 8px 24px rgba(50,35,90,.08);color:#373047}
.vmbar #vend{width:62px;height:62px;background:#282333;color:#fff;box-shadow:0 8px 24px rgba(30,20,45,.2)}
.vmbar #vmute[aria-pressed=true]{background:#cf4b62;color:#fff}
@media(max-width:420px){#voice{padding-inline:16px}.voice-top{margin-bottom:4px}}

</style>
<style id="homecss">
/* Mobile home screen: round header buttons, greeting in the middle, big pill composer, bottom tabs */
#hvm,#tabs{display:none}
@media (max-width:760px){
  body{background:#fbfbfc}
  main.home{justify-content:flex-start;padding-bottom:0;background:#fbfbfc}
  main.home header{padding:12px 16px;gap:10px;align-items:center;background:none}
  main.home #menu{width:46px;height:46px;border-radius:50%;border:1px solid var(--line);background:#fff;display:flex;align-items:center;justify-content:center;padding:0}
  main.home header b{flex:0 1 auto;display:flex;align-items:center;gap:8px;height:46px;padding:0 20px;border:1px solid var(--line);border-radius:999px;background:#fff;color:var(--eye);font:500 17px system-ui,sans-serif;cursor:pointer;white-space:nowrap}
  main.home header b::before{content:"\2726";font-size:20px;color:var(--eye)}
  main.home #hvm{display:flex;margin-inline-start:auto;width:46px;height:46px;border-radius:50%;border:1px solid var(--line);background:#fff;align-items:center;justify-content:center;padding:0}
  main.home #msgs{flex:1;margin:0;display:flex;align-items:center;justify-content:center;padding:0 16px}
  main.home #msgs .wrap{width:100%}
  .empty .gr{display:flex;flex-direction:column;gap:2px;align-items:center}
  .empty .gr b{font:500 26px/1.4 system-ui,sans-serif;color:var(--ink)}
  .empty .gr span{font:400 24px/1.4 system-ui,sans-serif;color:#8a8496}
  main.home .chips{margin-top:22px}
  main.home .chips button{background:#fff}
  main.home form{margin:0;padding:8px 16px 10px}
  main.home .box{border-radius:34px;background:#fff;border:1px solid var(--line);padding:8px 10px;min-height:64px;align-items:center;gap:6px}
  main.home #plus{width:44px;height:44px;border-radius:50%;background:none;border:0;font-size:34px;font-weight:300;line-height:1;padding:0}
  main.home #in{font-size:18px;text-align:center;padding:10px 4px}
  main.home #in::placeholder{color:#9a95a6}
  main.home #in:focus{text-align:start}
  main.home #vm{display:none}
  main.home #mic{width:44px;height:44px}
  main.home #tabs{display:flex;justify-content:space-around;align-items:center;padding:4px 24px calc(10px + env(safe-area-inset-bottom));background:#fbfbfc}
  #tabs button{border:0;background:none;width:76px;height:50px;border-radius:999px;display:flex;align-items:center;justify-content:center;color:#8a8496;padding:0}
  #tabs button.on{background:#efedf3;color:var(--ink)}
}
</style>
<style id="sidecss">
.fgrid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.fgrid button{padding:22px 12px;border-radius:18px;background:#fff;font-size:17px;border:1px solid var(--line)}
aside{background:#fff;padding:18px 18px 12px;gap:4px;width:min(340px,86vw)}
#logo1 svg{display:none}
.brand{font:700 28px system-ui,sans-serif;padding:6px 4px}
#glass{width:48px;height:48px;background:#fff;border:0;box-shadow:0 2px 12px rgba(30,15,60,.14)}
#nav{gap:2px;margin-top:14px}
#nav button{display:flex;align-items:center;gap:18px;padding:14px 6px;font-size:18px;border:0;background:none;border-radius:14px;color:var(--ink)}
#nav button.on{background:#f4f2f8}
#list{border:0;margin-top:14px;padding-top:0;gap:0}
#list::before{content:"Chats";display:block;padding:12px 6px;font-size:17px;color:#6b6280}
aside.searching #list::before{display:none}
.item{padding:13px 6px;font-size:17px;color:var(--ink);border-radius:12px}
.item.on{background:#f4f2f8}
.item:hover{background:#f4f2f8}
#foot{background:#fff;padding:10px 0 4px}
/* thinner message box */
.box{padding:3px 6px 3px 12px;min-height:0;border-radius:26px;gap:4px;align-items:center}
#plus,#mic,#vm,#imgmode,#send{width:38px;height:38px}
textarea#in{padding:8px 6px}
@media (max-width:760px){
  main.home .box{min-height:52px;padding:3px 6px;border-radius:30px}
  main.home #plus,main.home #mic{width:40px;height:40px}
  main.home #in{padding:8px 4px}
  main.feat #tabs{order:99;display:flex;justify-content:space-around;align-items:center;padding:4px 24px calc(10px + env(safe-area-inset-bottom));background:#fbfbfc}
}
</style>

<style id="compact-controls">
/* Balanced, full-size composer controls */
form{padding:10px clamp(16px,3vw,28px) 18px}
.box{width:min(100%,820px);gap:8px;padding:8px 12px;min-height:58px;border-radius:30px}
#plus,#imgmode,#mic,#vm,#send{
  width:42px;height:42px;min-width:42px;flex:0 0 42px;border-radius:50%;
  display:flex;align-items:center;justify-content:center;
}
#plus{font-size:27px;line-height:1}
#imgmode svg,#mic svg,#vm svg{width:22px;height:22px}
#send{font-size:22px}
textarea#in{min-width:0;padding:9px 8px;font-size:16px}
#tabs button svg{width:24px;height:24px}

/* Smaller, tighter bottom navigation */
#tabs{gap:2px;padding-inline:16px}
#tabs button{width:54px;height:42px}
#tabs button svg{width:20px;height:20px}

/* Compact menu trigger and sidebar actions */
#menu{width:36px;height:36px;min-width:36px}
#menu svg{width:18px;height:18px}
aside #glass{width:38px;height:38px;min-width:38px}
aside #glass svg{width:17px;height:17px}
aside #nav button{gap:12px;padding:10px 6px;font-size:16px}
aside #nav button svg{width:18px;height:18px;flex:0 0 18px}
aside .item{padding:9px 6px;font-size:15px}
#foot #new{padding:9px 14px}
#foot #new svg{width:16px;height:16px}
#gear{width:38px;height:38px;min-width:38px}
#gear svg{width:19px;height:19px}

@media(max-width:760px){
  main.home .box{gap:7px;padding:7px 10px;min-height:58px}
  main.home #plus,main.home #mic,main.home #imgmode,main.home #send{width:40px;height:40px;min-width:40px;flex-basis:40px}
  main.home #plus{font-size:26px}
  main.home #imgmode svg,main.home #mic svg{width:21px;height:21px}
  main.home #tabs{gap:4px;padding-inline:20px}
  #tabs button{width:56px;height:44px}
  #tabs button svg{width:23px;height:23px}
  main.home #menu{width:40px;height:40px;min-width:40px}
}

/* Dedicated image studio */
#panel.image-studio{padding:clamp(18px,4vw,42px) clamp(16px,4vw,34px) 36px}
.image-studio .studio{width:min(100%,820px);margin:0 auto;display:flex;flex-direction:column;gap:16px}
.image-studio .studio-head{display:flex;align-items:center;gap:12px}
.image-studio .studio-head button{width:42px;height:42px;border-radius:50%;font-size:22px;padding:0}
.image-studio .studio-title{font-size:clamp(25px,4vw,34px);font-weight:650;letter-spacing:-.03em}
.image-studio .studio-sub{color:var(--dim);font-size:14px}
.image-studio .studio-model-label{display:flex;flex-direction:column;gap:7px;font-size:13px;color:var(--dim);margin:18px 0 10px}.studio-model{width:100%;max-width:100%;padding:12px 14px;border:1px solid var(--line);border-radius:13px;background:var(--card);color:var(--text);font:inherit}
.image-studio .studio-prompt{width:100%;min-height:132px;resize:vertical;border:1px solid var(--line);border-radius:22px;background:var(--card);padding:18px;font:inherit;line-height:1.65}
.image-studio .studio-actions{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.image-studio .studio-actions button{min-height:44px;padding:9px 18px;border-radius:999px}
.image-studio .studio-actions .pri{background:linear-gradient(135deg,#17111f,#7b3fe4);color:#fff}
.image-studio .studio-gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,220px),1fr));gap:14px;margin-top:12px}
.image-studio .studio-image{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:10px;overflow:hidden}
.image-studio .studio-image img{display:block;width:100%;height:auto;border-radius:12px}
.image-studio .studio-image p{font-size:13px;color:var(--dim);margin:8px 2px 2px;word-break:break-word}
@media(max-width:760px){#panel.image-studio{padding-top:20px}.image-studio .studio-prompt{min-height:116px}}
.item .pin{color:var(--eye);line-height:0;flex:none}
.item input{flex:1;min-width:0;border:1px solid var(--line);border-radius:8px;padding:6px 8px;font:inherit;background:#fff;color:var(--ink)}
.item b{font-size:20px;line-height:1;padding:2px 8px;border-radius:8px}
#cmenu{position:fixed;z-index:50;min-width:170px;background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 8px 28px rgba(30,15,60,.2);padding:6px;display:flex;flex-direction:column}
#cmenu button{border:0;background:none;text-align:start;padding:11px 12px;border-radius:9px;font-size:16px}
#cmenu button:hover{background:var(--mine)}
#cmenu .danger{color:var(--err)}
#askveil{position:fixed;inset:0;background:rgba(20,10,40,.4);z-index:60}
#askbox{position:fixed;z-index:61;left:0;right:0;top:50%;transform:translateY(-50%);margin:auto;width:min(92vw,380px);background:#fff;border-radius:22px;padding:22px 20px 16px;box-shadow:0 20px 60px rgba(30,15,60,.3)}
#askbox p{margin:0 0 18px;font-size:17px;line-height:1.5;white-space:pre-wrap}
#askbox div{display:flex;gap:10px;justify-content:flex-end}
#askbox button{border-radius:999px;padding:10px 20px;font-size:16px}
#askbox .danger-fill{background:#c0392b;border-color:#c0392b;color:#fff}
.srcs{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-top:2px}
.srcs span{font-size:13px;color:var(--dim);margin-inline-end:2px}
.srcs a{font-size:13px;color:var(--eye);background:var(--mine);border-radius:999px;padding:3px 10px;text-decoration:none;max-width:200px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
</style>

</head>
<body>
<aside id="side">
  <div class="head"><div class="brand" id="logo1"></div><button type="button" id="glass" aria-label="Search chats and messages"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg></button></div>
  <input id="find" hidden type="search" placeholder="Search chats and messages" aria-label="Search chats and messages" dir="auto">
  <div id="nav"></div>
  <div id="list"></div>
  <div id="foot"><button id="new"><svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 4H6a3 3 0 0 0-3 3v11a3 3 0 0 0 3 3h11a3 3 0 0 0 3-3v-5"/><path d="M18 2.8a2 2 0 0 1 2.9 2.9L14 12.5l-3.5.8.8-3.5z"/></svg>New chat</button><button type="button" id="gear" aria-label="Account"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4.5 20.5c1-4 4-6 7.5-6s6.500 2 7.5 6"/></svg></button></div>
</aside>
<main>
  <header><button id="menu" aria-label="Menu"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 8h16M4 16h10"/></svg></button><b id="hbrand">Ophis</b><button type="button" id="hvm" aria-label="Start voice conversation"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M4 10v4M8 6v12M12 3v18M16 7v10M20 10v4"/></svg></button></header>
  <div id="boot" style="padding:8px 16px;color:var(--dim);font-size:14px;text-align:center"></div>
  <div id="msgs"><div class="wrap" id="wrap"></div></div>
  <form id="f"><div id="att"></div>
  <div id="imgchip" hidden></div>
  <div class="box">
    <button type="button" id="plus" aria-label="Add photos, files and more">+</button>
    <button type="button" id="imgmode" aria-label="Create image" title="Create image">
      <svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="1.5"/><path d="m21 15-5-5L5 20"/><path d="m15 4 1.2-2L17.4 4 19 5l-1.6 1-1.2 2L15 6l-1.6-1z"/></svg>
    </button>
    <textarea id="in" rows="1" placeholder="Ask Ophis" dir="auto"></textarea>
    <button type="button" id="mic" aria-label="Dictate a message"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg></button>
    <button type="button" id="vm" aria-label="Start voice conversation"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M4 10v4M8 6v12M12 3v18M16 7v10M20 10v4"/></svg></button>
    <button type="button" id="send" hidden aria-label="Send">↑</button>
  </div></form>
  <nav id="tabs" aria-label="Quick navigation">
    <button type="button" id="tab-home" class="on" aria-label="Home"><svg width="26" height="26" viewBox="0 0 24 24" fill="currentColor"><path d="M12 3.2 3 10.6V20a1 1 0 0 0 1 1h5v-6h6v6h5a1 1 0 0 0 1-1v-9.4z"/></svg></button>
    <button type="button" id="tab-img" aria-label="Create image"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="1.5"/><path d="m4 18 5-5 4 4 3-3 4 4"/></svg></button>
    <button type="button" id="tab-more" aria-label="Menu"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9"><circle cx="7" cy="7" r="3"/><circle cx="17" cy="7" r="3"/><circle cx="7" cy="17" r="3"/><circle cx="17" cy="17" r="3"/></svg></button>
  </nav>
  <section id="panel"></section>
</main>
<div id="pull" aria-hidden="true"><b>+</b></div>
<div id="setpage" role="dialog" aria-label="Settings"><div class="inner">
<div class="sethead"><button type="button" id="setback" aria-label="Back">‹</button><b>Settings</b></div>
<div class="profile"><div class="avatar"><svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4.5 20.5c1-4 4-6 7.5-6s6.500 2 7.5 6"/></svg></div><b>My account</b></div>
<small>Account</small>
<div class="group"><button type="button" id="cfg"><span>Log in or sign up</span><i>›</i></button></div>
<small>App</small>
<div class="group"><button type="button" id="persona"><span>Personalization</span><i>›</i></button>
<div class="line"><span>Language</span><div class="langs"><button type="button" data-l="en">English</button><button type="button" data-l="ja">日本語</button></div></div></div>
<small>Voice</small>
<div class="group voice-settings">
  <label class="voice-pref"><span>Speak</span><select id="vlang-in" aria-label="Speech recognition language"><option value="fa-IR">فارسی</option><option value="en-US" selected>English</option><option value="ja-JP">日本語</option></select></label>
  <label class="voice-pref"><span>Voice</span><select id="vlang-out" aria-label="Spoken reply language"><option value="fa-IR">فارسی</option><option value="en-US" selected>English</option><option value="ja-JP">日本語</option></select></label>
</div>
</div></div>
<div id="voice" role="dialog" aria-label="Voice conversation">
  <div class="voice-top">
    <button type="button" id="vclose" aria-label="Close voice">×</button>
    <div><b>Voice</b><span>Ophis conversation</span></div>
    <span aria-hidden="true"></span>
  </div>
  <div class="orbwrap"><button type="button" id="orb" aria-label="Tap to interrupt"></button><div id="vstat" aria-live="polite"></div></div>
  <div class="vmbar"><button type="button" id="vmute" aria-label="Mute microphone" aria-pressed="false"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg></button><button type="button" id="vend" aria-label="End voice conversation"><svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
</div>
<div id="lightbox" role="dialog" aria-label="Image preview"><img alt=""></div>
<div id="shade"></div>
<div id="sheet" role="dialog" aria-label="Add"><i></i><div class="tiles"><button data-pick="cam"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg>Camera</button><button data-pick="pic"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="1.5"/><path d="M21 16l-5-5-9 9"/></svg>Photos</button><button data-pick="doc"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h8l4 4v14H6zM14 3v4h4"/></svg>Files</button></div><div class="links"><button data-go="notes">Notes</button><button data-go="tasks">Tasks</button><button data-go="goals">Goals</button><button data-go="plans">Plans</button></div></div>
<div id="view"><video autoplay playsinline muted></video><div><button id="shut">Cancel</button><button id="snap" aria-label="Take photo"></button><button aria-hidden="true" tabindex="-1"></button></div></div>
<input type="file" id="cam" accept="image/*" capture="environment" hidden><input type="file" id="pic" accept="image/*" hidden><input type="file" id="doc" accept=".pdf,.docx,.xlsx,.xls,.pptx,.txt,.md,.csv,.json,.html,.css,.js,.py,.xml,.log,text/*" hidden>
<script>
</script>
<script>
const $=id=>document.getElementById(id);
const RING='<svg width="30" height="30" viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M20 5a15 15 0 1 1-10.6 4.4"/><circle cx="9" cy="8" r="2.5" fill="currentColor" stroke="none"/></svg>';
$('logo1').innerHTML=RING+'Ophis';
let S={chats:[],cur:null},busy=false,VIEW='chat';
try{const r=localStorage.getItem('ophis_pychat_en');if(r)S=JSON.parse(r)}catch(e){}
const save=()=>{try{localStorage.setItem('ophis_pychat_en',JSON.stringify(S,function(k,v){if(k==='keep')return undefined;return k==='img'&&this.keep?this.keep:v}))}catch(e){}if(window.accSchedule)window.accSchedule()};
const uid=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,6);
const chat=()=>S.chats.find(c=>c.id===S.cur);
function newChat(){if(chat()&&!chat().msgs.length){show('chat');return}
  const c={id:uid(),title:'New chat',msgs:[]};S.chats.unshift(c);S.cur=c.id;save();draw();$('in').focus()}
// search results: chat names first, then matching messages
function searchList(l,q){
  const add=(title,snippet,c,i)=>{
    const d=h('div',{className:'item hit'},h('span',{textContent:title,dir:'auto'}));
    if(snippet)d.append(h('small',{textContent:snippet,dir:'auto'}));
    d.onclick=()=>{
      S.cur=c.id;save();$('side').classList.remove('open');show('chat');draw();
      const t=i===undefined?null:$('wrap').querySelectorAll('.turn')[i];
      if(t){t.scrollIntoView({block:'center'});t.classList.add('found');setTimeout(()=>t.classList.remove('found'),1800)}
    };
    l.append(d);
  };
  S.chats.forEach(c=>{if(c.title.toLowerCase().includes(q))add(c.title,'',c)});
  S.chats.forEach(c=>c.msgs.forEach((m,i)=>{
    const at=m.content.toLowerCase().indexOf(q);
    if(at>=0)add(c.title,(at>25?'…':'')+m.content.slice(Math.max(0,at-25),at+60),c,i);
  }));
  if(!l.children.length)l.append(h('div',{className:'item',textContent:'Nothing found'}));
}
function ask(msg,onYes,label){
  const yes=label||(/delete|forget|clear|remove/i.test(msg)?'Delete':'OK');
  const close=()=>{box.remove();veil.remove()};
  const veil=h('div',{onclick:close}),box=h('div',{role:'alertdialog',id:'askbox'},
    h('p',{textContent:msg}),
    h('div',{},h('button',{type:'button',textContent:'Cancel',onclick:close}),
      h('button',{type:'button',textContent:yes,className:yes==='Delete'?'danger-fill':'pri',onclick:()=>{close();onYes()}})));
  veil.id='askveil';document.body.append(veil,box);box.querySelector('button.pri,button.danger-fill').focus();
}
function chatText(c){return '# '+c.title+'\n\n'+c.msgs.map(m=>'**'+(m.role==='user'?'You':'Ophis')+':** '+m.content).join('\n\n')+'\n'}
function chatMenu(anchor,c,item){
  const old=document.getElementById('cmenu');if(old){old.remove();if(old.dataset.id===c.id)return}
  const close=()=>{m.remove();document.removeEventListener('pointerdown',away,true)};
  const away=e=>{if(!m.contains(e.target))close()};
  const row=(label,fn,danger)=>h('button',{type:'button',textContent:label,onclick:()=>{close();fn()},className:danger?'danger':''});
  const m=h('div',{id:'cmenu',role:'menu'},
    row('Rename',()=>renameChat(c,item)),
    row(c.pinned?'Unpin':'Pin',()=>{c.pinned=!c.pinned;save();drawList()}),
    row('Copy chat',()=>copyText(chatText(c)).catch(()=>{})),
    row('Download',()=>{
      const a=h('a',{href:URL.createObjectURL(new Blob([chatText(c)],{type:'text/markdown'})),download:(c.title.replace(/[^\w\u0080-\uFFFF -]+/g,'').trim().slice(0,40)||'chat')+'.md'});
      document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),2000)}),
    row('Delete',()=>ask('Delete this chat?',()=>{S.chats=S.chats.filter(k=>k.id!==c.id);if(S.cur===c.id)S.cur=S.chats[0]?.id||null;save();draw()}),true));
  m.dataset.id=c.id;document.body.append(m);
  const r=anchor.getBoundingClientRect();
  m.style.top=Math.min(r.bottom+4,innerHeight-m.offsetHeight-8)+'px';
  m.style.left=Math.max(8,Math.min(r.right-m.offsetWidth,innerWidth-m.offsetWidth-8))+'px';
  setTimeout(()=>document.addEventListener('pointerdown',away,true),0);
}
function renameChat(c,item){
  const inp=h('input',{value:c.title,maxLength:80,dir:'auto'});
  let done=false;
  const end=save_=>{if(done)return;done=true;const v=inp.value.trim();if(save_&&v){c.title=v;save()}drawList()};
  inp.onkeydown=e=>{if(e.key==='Enter')end(true);else if(e.key==='Escape')end(false)};
  inp.onblur=()=>end(true);inp.onclick=e=>e.stopPropagation();
  item.replaceChildren(inp);inp.focus();inp.select();
}
function drawList(){
  const l=$('list');l.innerHTML='';
  const q=$('find').value.trim().toLowerCase();
  $('side').classList.toggle('searching',!!q);
  const found=S.chats.filter(c=>!q||[c.title,...c.msgs.map(m=>m.content)].join('\n').toLowerCase().includes(q));
  if(q){searchList(l,q);return}
  if(q&&!found.length){const n=document.createElement('div');n.className='item';n.textContent='No chats found';l.append(n)}
  [...found].sort((a,b)=>(b.pinned?1:0)-(a.pinned?1:0)).forEach(c=>{
    const d=document.createElement('div');d.className='item'+(c.id===S.cur?' on':'');
    const s=document.createElement('span');s.textContent=c.title;s.dir='auto';
    const x=document.createElement('b');x.textContent='⋯';x.title='More';x.setAttribute('aria-label','More');
    x.onclick=e=>{e.stopPropagation();chatMenu(x,c,d)};
    if(c.pinned)d.append(h('i',{className:'pin',innerHTML:'<svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><path d="M9 3h6l-1 6 3 3v2h-4v7l-1 1-1-1v-7H7v-2l3-3z"/></svg>'}));
    d.onclick=()=>{S.cur=c.id;save();$('side').classList.remove('open');draw();show('chat')};
    d.append(s,x);l.append(d);
  });
}
function drawMsgs(){
  if(IMG&&IMG.chat&&IMG.chat!==chat()){IMG=null;showImgChip()}
  const w=$('wrap');w.innerHTML='';const c=chat();
  document.querySelector('main').classList.toggle('home',VIEW==='chat'&&(!c||!c.msgs.length));
  if(!c||!c.msgs.length){const hr=new Date().getHours(),gt=hr<5?'Good night':hr<12?'Good morning':hr<18?'Good afternoon':'Good evening',q=hr>=18||hr<5?"What's on your mind tonight?":'What can I help with?';
    w.innerHTML='<div class="empty">'+RING+'<h1>Ophis</h1><div class="gr"><b>'+gt+'</b><span>'+q+'</span></div></div>';
    const chips=h('div',{className:'chips'},...[['Add a note','notes'],['New task','tasks'],['Set a goal','goals']].map(([t,v])=>h('button',{textContent:t,onclick:()=>show(v)})));
    w.firstChild.append(chips);return}
  c.msgs.forEach((m,i)=>{
    const t=h('div',{className:'turn '+m.role});
    if(m.role==='assistant'){const a=h('div',{className:'who'});a.innerHTML=RING;t.append(a)}
    t.append(h('div',{className:'m '+m.role+(m.err?' err':''),dir:'auto',textContent:m.content+(m.att?'\n📎 '+m.att:'')}),actions(c,m,i));
    if(m.role==='assistant'&&!m.err)renderMd(t.querySelector('.m'),m.content);
    if(m.sources&&m.sources.length){
      const row=h('div',{className:'srcs'},h('span',{textContent:'Sources'}));
      m.sources.forEach(x=>{let host='';try{host=new URL(x.u).hostname.replace(/^www\./,'')}catch(e){}
        row.append(h('a',{href:x.u,target:'_blank',rel:'noopener noreferrer',title:x.t||host,textContent:host||x.u}))});
      t.querySelector('.m').after(row);
    }
    if(m.img){
      const bx=t.querySelector('.m');
      bx.append(h('img',{className:'genimg',src:m.img,alt:m.prompt||'Generated image'}),
        h('div',{className:'genrow'},
          h('a',{textContent:'Download',href:m.img,download:'ophis-image.png'}),
          h('button',{type:'button',textContent:'Save to image memory',onclick:e=>{if(m.path){cmd('/mmem add image '+m.path+' prompt='+(m.prompt||'image').replace(/\s+/g,'_').slice(0,40));e.target.textContent='Saved'}}})));
    }
    w.append(t);
  });
  $('msgs').scrollTop=$('msgs').scrollHeight;
}
function draw(){drawList();drawMsgs()}
// safe formatting: builds elements only, never inserts reply text as HTML
function inline(el,text){
  text.split(/(\*\*[^*]+\*\*|`[^`]+`|\[[^\]]+\]\(https?:\/\/[^)\s]+\)|https?:\/\/[^\s)]+|\*[^*\s](?:[^*]*[^*\s])?\*)/).forEach(x=>{
    let m;
    if(x.length>4&&x.startsWith('**')&&x.endsWith('**'))el.append(h('strong',{textContent:x.slice(2,-2)}));
    else if(x.length>2&&x.startsWith('`')&&x.endsWith('`'))el.append(h('code',{textContent:x.slice(1,-1)}));
    else if(m=x.match(/^\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)$/))el.append(h('a',{textContent:m[1],href:m[2],target:'_blank',rel:'noopener noreferrer'}));
    else if(/^https?:\/\//.test(x))el.append(h('a',{textContent:x,href:x,target:'_blank',rel:'noopener noreferrer'}));
    else if(x.length>2&&x.startsWith('*')&&x.endsWith('*'))el.append(h('em',{textContent:x.slice(1,-1)}));
    else if(x)el.append(x);
  });
  return el;
}
function renderMd(box,text){
  box.textContent='';box.classList.add('md');
  let code=null,lang='',list=null,para=null,tbl=null;
  const flushT=()=>{
    const cells=l=>l.trim().replace(/^\||\|$/g,'').split('|').map(c=>c.trim());
    const rs=tbl.filter(l=>!/^\s*\|?\s*:?-{2,}/.test(l)).map(cells);tbl=null;
    if(!rs.length)return;
    const t=h('table',{dir:'auto'});
    rs.forEach((r,i)=>{const tr=h('tr');r.forEach(c=>tr.append(inline(h(i?'td':'th'),c)));t.append(tr)});
    box.append(h('div',{className:'tbl'},t));
  };
  const flush=()=>{
    const body=code.join('\n'),b=h('button',{type:'button',textContent:'Copy'});
    b.onclick=()=>copyText(body).then(()=>{b.textContent='Copied';setTimeout(()=>b.textContent='Copy',1200)}).catch(()=>{});
    box.append(h('div',{className:'code'},h('div',{},h('span',{textContent:lang||'code'}),b),h('pre',{textContent:body,dir:'ltr'})));
    code=null;
  };
  for(const line of text.split('\n')){
    const fence=line.match(/^\s*```(.*)$/);
    if(code){fence?flush():code.push(line);continue}
    const isRow=/^\s*\|.*\|\s*$/.test(line);
    if(tbl&&!isRow)flushT();
    if(isRow){(tbl=tbl||[]).push(line);list=para=null;continue}
    if(fence){code=[];lang=fence[1].trim();list=para=null;continue}
    let m;
    if(m=line.match(/^\s*([-*•]|\d+[.)])\s+(.*)$/)){
      const tag=/\d/.test(m[1])?'ol':'ul';
      if(!list||list.localName!==tag){list=h(tag,{dir:'auto'});if(tag==='ol')list.start=parseInt(m[1]);box.append(list)}
      list.append(inline(h('li'),m[2]));para=null;
    }else if(m=line.match(/^#{1,6}\s+(.*)$/)){{const lv=line.match(/^\s*#+/)[0].trim().length;box.append(inline(h(lv<2?'h3':lv<3?'h4':'h5',{dir:'auto'}),m[1]))}list=para=null}
    else if(m=line.match(/^\s*>\s?(.*)$/)){
      let bq=box.lastChild&&box.lastChild.localName==='blockquote'?box.lastChild:null;
      if(!bq){bq=h('blockquote',{dir:'auto'});box.append(bq)}
      if(bq.childNodes.length)bq.append(h('br'));
      inline(bq,m[1]);list=para=null;
    }
    else if(/^\s*([-*_])(\s*\1){2,}\s*$/.test(line)){box.append(h('hr'));list=para=null}
    else if(!line.trim()){list=para=null}
    else{
      if(para)para.append(h('br'));else{para=h('p',{dir:'auto'});box.append(para)}
      inline(para,line);list=null;
    }
  }
  if(code)flush();
  if(tbl)flushT();
}
const svg=d=>'<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+d+'</svg>';
const IC={edit:'<path d="M4 20h4L20 8l-4-4L4 16zM14 6l4 4"/>',copy:'<rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h8"/>',ok:'<path d="M5 13l4 4L19 7"/>',
up:'<path d="M7 11v9H4v-9zM7 11l4-7c2 0 3 1 2.5 3L13 10h6c1 0 2 1 1.7 2.2l-1.6 6.3c-.2 1-1 1.5-2 1.5H7"/>',
down:'<path d="M7 13V4H4v9zM7 13l4 7c2 0 3-1 2.5-3L13 14h6c1 0 2-1 1.7-2.2l-1.6-6.3c-.2-1-1-1.5-2-1.5H7"/>',
retry:'<path d="M20 12a8 8 0 1 1-2.3-5.7M20 4v4h-4"/>',listen:'<path d="M4 9v6h4l5 4V5L8 9z"/><path d="M16.5 8.5a5 5 0 0 1 0 7"/>'};
function copyText(t){
  const old=()=>{const a=h('textarea',{value:t});document.body.append(a);a.select();const ok=document.execCommand('copy');a.remove();return ok?Promise.resolve():Promise.reject()};
  return navigator.clipboard?navigator.clipboard.writeText(t).catch(old):old();
}
function actions(c,m,i){
  const bar=h('div',{className:'acts'});
  const btn=(icon,label,fn,on)=>{const b=h('button',{type:'button',title:label,className:on?'on':''});b.setAttribute('aria-label',label);b.innerHTML=svg(IC[icon]);b.onclick=()=>fn(b);bar.append(b)};
  btn('copy','Copy',b=>copyText(m.content).then(()=>{b.innerHTML=svg(IC.ok);setTimeout(()=>b.innerHTML=svg(IC.copy),1200)}).catch(()=>{}));
  if(m.role==='assistant'&&!m.err){
    const rate=v=>()=>{if(m.fb||!cmd('/'+v))return;m.fb=v;save();drawMsgs()};
    btn('up','Good response',rate('good'),m.fb==='good');
    btn('down','Bad response',rate('bad'),m.fb==='bad');
    btn('listen','Read aloud (tap again to stop)',()=>{if(isSpeaking())stopSpeech();else speakText(m.content)});
  }
  if(m.role==='user'&&!m.isimg&&i===c.msgs.map(x=>x.role).lastIndexOf('user'))btn('edit','Edit',b=>editMsg(c,m,b.closest('.turn')));
  if(m.role==='assistant'&&!m.prompt&&i===c.msgs.length-1)btn('retry','Try again',()=>redo(c));
  if(m.vs){
    const go=d=>()=>{const n=m.vi+d;if(n<0||n>=m.vs.length)return;m.vi=n;m.content=m.vs[n];save();drawMsgs()};
    bar.append(h('button',{type:'button',textContent:'‹',onclick:go(-1)}),h('span',{textContent:(m.vi+1)+'/'+m.vs.length}),h('button',{type:'button',textContent:'›',onclick:go(1)}));
  }
  return bar;
}
let ATT=null;
const SENT=new WeakMap();
const sheet=on=>{$('sheet').classList.toggle('open',on);$('shade').classList.toggle('open',on)};
let GEN=false,STOPREQ=false;
function ready(){const b=$('send');b.hidden=!(GEN||$('in').value.trim()||ATT);b.textContent=GEN?'■':'↑';b.setAttribute('aria-label',GEN?'Stop':'Send');$('vm').hidden=!b.hidden}
function showAtt(){
  ready();
  const a=$('att');a.innerHTML='';if(!ATT)return;
  const chip=h('span');
  if(ATT.image||ATT.images)chip.append(h('img',{src:ATT.image||ATT.images[0],alt:''}));
  chip.append(h('b',{textContent:ATT.name+(ATT.images?' ('+ATT.images.length+')':'')}),h('button',{type:'button',textContent:'×',onclick:()=>{ATT=null;showAtt()}}));
  a.append(chip);
}
const LIB={};
const lib=src=>LIB[src]||(LIB[src]=new Promise((ok,no)=>{const e=document.createElement('script');e.src=src;e.onload=ok;e.onerror=()=>no(new Error('Could not load a file reader. Check your internet connection.'));document.head.append(e)}));
const CDN='https://cdnjs.cloudflare.com/ajax/libs/';
const MAXCH=50000,MAXPAGES=40;
// small sheet that lets you choose which pages of a big PDF to read
function askPages(total,from,to,max,hint){
  return new Promise(done=>{
    const fi=h('input',{type:'number',min:1,max:total,value:from}),ti=h('input',{type:'number',min:1,max:total,value:to});
    const close=v=>{box.remove();veil.remove();done(v)};
    const veil=h('div',{onclick:()=>close(null)}),box=h('div',{role:'dialog',id:'pgask'},
      h('b',{textContent:'Choose pages'}),h('small',{textContent:'This PDF has '+total+' pages. '+hint}),
      h('div',{},h('label',{textContent:'From page'},fi),h('label',{textContent:'To page'},ti)),
      h('div',{},h('button',{type:'button',textContent:'Cancel',onclick:()=>close(null)}),
        h('button',{type:'button',className:'pri',textContent:'Read',onclick:()=>{
          let a=Math.max(1,Math.min(total,parseInt(fi.value)||1)),z=Math.max(a,Math.min(total,parseInt(ti.value)||a));
          z=Math.min(z,a+max-1);close({from:a,to:z});
        }})));
    veil.style.cssText='position:fixed;inset:0;background:rgba(20,10,40,.4);z-index:40';
    box.style.cssText='position:fixed;left:0;right:0;bottom:0;margin:auto;max-width:480px;z-index:41;background:#fff;border-radius:24px 24px 0 0;padding:20px 20px calc(24px + env(safe-area-inset-bottom,0px));display:flex;flex-direction:column;gap:12px';
    box.querySelectorAll('div').forEach(d=>d.style.cssText='display:flex;gap:10px;justify-content:flex-end');
    box.querySelectorAll('div')[0].style.justifyContent='flex-start';
    box.querySelectorAll('label').forEach(l=>l.style.cssText='display:flex;flex-direction:column;gap:4px;flex:1;font-size:14px;color:#6b6280');
    box.querySelectorAll('input').forEach(i=>i.style.cssText='border:1px solid #ddd3f0;border-radius:10px;padding:9px;font-size:16px;width:100%');
    document.body.append(veil,box);
  });
}
async function readPdf(f){
  await lib(CDN+'pdf.js/3.11.174/pdf.min.js');
  pdfjsLib.GlobalWorkerOptions.workerSrc=CDN+'pdf.js/3.11.174/pdf.worker.min.js';
  const pdf=await pdfjsLib.getDocument({data:await f.arrayBuffer()}).promise,N=pdf.numPages;
  const pageText=async i=>(await (await pdf.getPage(i)).getTextContent()).items.map(x=>x.str).join(' ');
  // does the file have real text? (look at the first few pages)
  let sample='';for(let i=1;i<=Math.min(3,N);i++)sample+=await pageText(i);
  if(sample.replace(/\s/g,'').length>=50){
    let a=1,z=Math.min(N,MAXPAGES);
    if(N>MAXPAGES){const r=await askPages(N,1,MAXPAGES,MAXPAGES,'Text is read up to '+MAXPAGES+' pages at a time. For the next part, attach the file again and choose the next pages.');if(!r)return null;a=r.from;z=r.to}
    let out='';let last=a-1;
    for(let i=a;i<=z&&out.length<MAXCH;i++){out+='\n[Page '+i+']\n'+await pageText(i);last=i}
    return {text:out+'\n[Pages '+a+' to '+last+' of '+N+' were read.]'};
  }
  // pictures only (manga, scans): send a few pages as images
  const MAXIMG=6;let a=1,z=Math.min(N,4);
  if(N>1){const r=await askPages(N,1,z,MAXIMG,'This PDF is made of pictures, so up to '+MAXIMG+' pages can be sent at a time.');if(!r)return null;a=r.from;z=r.to}
  const images=[];let size=0;
  for(let i=a;i<=z;i++){
    const pg=await pdf.getPage(i),vp=pg.getViewport({scale:1}),k=Math.min(2,1100/Math.max(vp.width,vp.height));
    const cv=h('canvas',{width:Math.round(vp.width*k),height:Math.round(vp.height*k)});
    await pg.render({canvasContext:cv.getContext('2d'),viewport:pg.getViewport({scale:k})}).promise;
    const d=cv.toDataURL('image/jpeg',.7);
    if(size+d.length>3200000){alert('The pages are very large, so only the first '+images.length+' will be sent.');break}
    size+=d.length;images.push(d);
  }
  return {images,note:'[This PDF is shown as pictures: pages '+a+' to '+(a+images.length-1)+' of '+N+'.]'};
}
async function readDocx(f){
  await lib(CDN+'mammoth/1.6.0/mammoth.browser.min.js');
  return {text:(await mammoth.extractRawText({arrayBuffer:await f.arrayBuffer()})).value};
}
async function readSheet(f){
  await lib(CDN+'xlsx/0.18.5/xlsx.full.min.js');
  const wb=XLSX.read(await f.arrayBuffer(),{type:'array'});
  return {text:wb.SheetNames.map(n=>'[Sheet: '+n+']\n'+XLSX.utils.sheet_to_csv(wb.Sheets[n])).join('\n\n')};
}
async function readPptx(f){
  await lib(CDN+'jszip/3.10.1/jszip.min.js');
  const z=await JSZip.loadAsync(await f.arrayBuffer());
  const names=Object.keys(z.files).filter(n=>/^ppt\/slides\/slide\d+\.xml$/.test(n)).sort((a,b)=>parseInt(a.match(/\d+/))-parseInt(b.match(/\d+/)));
  let out='';
  for(const n of names){
    const xml=await z.files[n].async('string');
    out+='\n[Slide '+parseInt(n.match(/\d+/))+']\n'+[...xml.matchAll(/<a:t[^>]*>([^<]*)<\/a:t>/g)].map(m=>m[1]).join(' ');
  }
  return {text:out.replace(/&amp;/g,'&').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&quot;/g,'"').replace(/&apos;/g,"'")};
}
async function pick(input){
  const f=input.files[0];input.value='';if(!f)return;
  const ext=(f.name.split('.').pop()||'').toLowerCase();
  try{
    if(f.type.startsWith('image/')){
      const bmp=await createImageBitmap(f),k=Math.min(1,1280/Math.max(bmp.width,bmp.height));
      const cv=h('canvas',{width:Math.round(bmp.width*k),height:Math.round(bmp.height*k)}),g=cv.getContext('2d');
      g.fillStyle='#fff';g.fillRect(0,0,cv.width,cv.height);g.drawImage(bmp,0,0,cv.width,cv.height);
      ATT={name:f.name,image:cv.toDataURL('image/jpeg',.85)};
    }else{
      const readers={pdf:readPdf,docx:readDocx,xlsx:readSheet,xls:readSheet,pptx:readPptx};
      if(['doc','ppt','odt','rtf'].includes(ext)){alert('This format is not supported. Please save it as PDF or DOCX first.');return}
      let r;
      if(readers[ext]){$('att').textContent='Reading file...';r=await readers[ext](f)}
      else{
        const text=await f.text();
        if(text.includes('\u0000')){alert('Only images and text files are supported.');return}
        r={text};
      }
      if(r===null){showAtt();return}
      if(r.images)ATT={name:f.name,images:r.images,note:r.note};
      else if(r.image)ATT={name:f.name,image:r.image};
      else{
        let t=(r.text||'').trim();
        if(!t){alert('No readable text was found in this file.');showAtt();return}
        if(t.length>MAXCH){t=t.slice(0,MAXCH);alert('This file is long, so only the first 50,000 characters will be sent.')}
        ATT={name:f.name,text:t};
      }
    }
    showAtt();
  }catch(e){showAtt();alert('Could not read this file: '+(e&&e.message||e))}
}
let STREAM=null;
const video=()=>$('view').querySelector('video');
function closeCam(){if(STREAM)STREAM.getTracks().forEach(t=>t.stop());STREAM=null;$('view').classList.remove('open')}
async function openCam(){
  // no live camera support: use the phone's own picker
  if(!navigator.mediaDevices?.getUserMedia){$('cam').click();return}
  try{
    STREAM=await navigator.mediaDevices.getUserMedia({video:{facingMode:'environment',width:{ideal:1280}},audio:false});
    video().srcObject=STREAM;$('view').classList.add('open');
  }catch(e){closeCam();alert('The camera is blocked here. Open this file in Chrome and allow camera access.')}
}
$('shut').onclick=closeCam;
$('snap').onclick=()=>{
  const v=video();if(!v.videoWidth)return;
  const k=Math.min(1,1280/Math.max(v.videoWidth,v.videoHeight)),cv=h('canvas',{width:Math.round(v.videoWidth*k),height:Math.round(v.videoHeight*k)});
  cv.getContext('2d').drawImage(v,0,0,cv.width,cv.height);
  ATT={name:'photo.jpg',image:cv.toDataURL('image/jpeg',.85)};closeCam();showAtt();
};
$('find').oninput=drawList;
$('glass').onclick=()=>{
  const f=$('find');f.hidden=!f.hidden;
  if(f.hidden){f.value='';drawList()}else f.focus();
};
let PY0=null,PP=0;
const main=document.querySelector('main'),ring=$('pull');
main.addEventListener('touchstart',e=>{
  const m=$('msgs');PP=0;
  PY0=VIEW==='chat'&&!busy&&chat()?.msgs.length&&e.touches.length===1&&!e.target.closest('form,.edit')&&m.scrollHeight-m.scrollTop-m.clientHeight<4?e.touches[0].clientY:null;
},{passive:true});
main.addEventListener('touchmove',e=>{
  if(PY0===null)return;
  PP=Math.max(0,Math.min(1,(PY0-e.touches[0].clientY-20)/120));
  ring.style.opacity=PP?1:0;ring.style.setProperty('--p',PP);
},{passive:true});
const pullEnd=ok=>{if(ok&&PY0!==null&&PP===1){newChat();show('chat')}PY0=null;PP=0;ring.style.opacity=0};
main.addEventListener('touchend',()=>pullEnd(true));
main.addEventListener('touchcancel',()=>pullEnd(false));
$('plus').onclick=()=>sheet(true);
$('shade').onclick=()=>sheet(false);
document.querySelectorAll('#sheet [data-pick]').forEach(b=>b.onclick=()=>{sheet(false);b.dataset.pick==='cam'?openCam():$(b.dataset.pick).click()});
document.querySelectorAll('#sheet [data-go]').forEach(b=>b.onclick=()=>{sheet(false);show(b.dataset.go)});
['cam','pic','doc'].forEach(id=>$(id).onchange=e=>pick(e.target));
$('new').addEventListener('click',()=>$('side').classList.remove('open'));
let LAST=null;
async function send(){
  if(IMG&&!ATT)return sendImage();
  const file=ATT;
  const t=$('in').value.trim()||(file?'Please look at the attached file.':'');if(!t||busy)return;
  if(!chat())newChat();
  const c=chat();const um={role:'user',content:t};if(file){um.att=file.name;SENT.set(um,file)}
  c.msgs.push(um);ATT=null;showAtt();
  if(c.msgs.length===1)c.title=t.slice(0,40);
  $('in').value='';fit();
  await respond(c,um,file);
}
function showLimit(until,scope){
  const d=new Date(until*1000),now=new Date();
  const tm=d.toLocaleTimeString([],{hour:'2-digit',minute:'2-digit'});
  const when=d.toDateString()===now.toDateString()?tm:d.toLocaleDateString([],{month:'short',day:'numeric'})+' '+tm;
  let b=$('limitbar');
  if(!b){b=document.createElement('div');b.id='limitbar';b.setAttribute('role','status');
    b.style.cssText='position:fixed;left:50%;bottom:96px;transform:translateX(-50%);max-width:min(92vw,460px);z-index:50;padding:12px 16px;border-radius:14px;font-size:14px;line-height:1.5;text-align:center;background:#2b2733;color:#fff;box-shadow:0 6px 24px rgba(0,0,0,.25)';
    b.onclick=()=>b.remove();document.body.append(b)}
  b.textContent=(scope==='global'?'Ophis is very busy right now. ':'You\u2019ve reached the message limit. ')+'You can send messages again at '+when+'.';
  clearTimeout(b._t);b._t=setTimeout(()=>b.remove(),12000);
}
function limitHit(c,um,file,lim,before,old){
  try{BOT.restore(before)}catch(e){}
  if(old===undefined){
    const i=c.msgs.lastIndexOf(um);if(i>=0)c.msgs.splice(i,1);
    $('in').value=um.content;fit();
    if(file){ATT=file;showAtt()}
  }
  busy=false;save();draw();showLimit(lim.reset_at,lim.scope);
}
// shows the answer growing, word by word, inside the waiting bubble
function makeTyper(p){
  let target='',shown=0,timer=null,fast=false,waiters=[];
  const paint=()=>{renderMd(p,target.slice(0,shown));const sc=$('msgs');sc.scrollTop=sc.scrollHeight};
  const stopTimer=()=>{clearInterval(timer);timer=null};
  const release=()=>{const w=waiters;waiters=[];w.forEach(f=>f())};
  function tick(){
    const back=target.length-shown;
    if(back<=0){stopTimer();release();return}
    shown=Math.min(target.length,shown+Math.max(1,Math.ceil(back/(fast?6:14))));
    paint();
  }
  const wake=()=>{if(!timer)timer=setInterval(tick,35)};
  return{
    add(d){target+=d;wake()},
    reset(){target='';shown=0;p.innerHTML='<span class="spin">'+RING+'</span>'},
    stop(){stopTimer();release()},
    finish(text){
      fast=true;
      if(!text.startsWith(target.slice(0,shown))){target=text;shown=text.length;paint();stopTimer();release();return Promise.resolve()}
      target=text;
      if(shown>=target.length){paint();stopTimer();release();return Promise.resolve()}
      return new Promise(res=>{waiters.push(res);wake()});
    }
  };
}
async function respond(c,um,file,old){
  GEN=true;STOPREQ=false;window.OPHIS_STOP=()=>{STOPREQ=true};ready();
  try{await respond0(c,um,file,old)}finally{GEN=false;ready()}
}
async function respond0(c,um,file,old){
  draw();busy=true;
  const w=$('wrap'),p=document.createElement('div');p.className='m assistant';p.innerHTML='<span class="spin">'+RING+'</span>';w.append(p);$('msgs').scrollTop=$('msgs').scrollHeight;
  let m,typer=null;
  try{
    if(!READY)throw new Error('The Python engine is not ready yet. Please wait a few seconds.');
    await new Promise(r=>setTimeout(r,60));
    const before=BOT.dump();
    window.OPHIS_EXTRA=file?JSON.stringify(file):'';window.OPHIS_USED=false;
    typer=makeTyper(p);
    let j;try{j=await BOT.talkStream(um.content,d=>d===null?typer.reset():typer.add(d))}finally{window.OPHIS_EXTRA=''}
    if(j.stopped){
      typer.stop();
      if(!j.reply.trim()){c.msgs.pop();$('in').value=um.content;if(file){ATT=file;showAtt()}fit();busy=false;save();draw();return}  // nothing was written yet: put your message back
      c.msgs.push({role:'assistant',content:j.reply,stopped:true});busy=false;save();draw();return
    }
    if(j.limit){typer.stop();limitHit(c,um,file,j.limit,before,old);return}
    let sources=null;
    const sm=String(j.reply).match(/\n\n\[\[SRC\]\](.*)$/s);
    if(sm){j.reply=j.reply.slice(0,sm.index);try{sources=JSON.parse(sm[1]).filter(x=>/^https?:\/\//.test(x.u)).slice(0,5)}catch(e){}}
    if(file&&!window.OPHIS_USED)j.reply+='\n\n(Note: the attachment was not sent to the AI model for this reply.)';
    try{localStorage.setItem('ophis_py_state',j.state)}catch(e){}
    await typer.finish(j.reply);
    LAST={um,before,after:BOT.dump()};
    m={role:'assistant',content:j.reply};if(sources&&sources.length)m.sources=sources;speakIt(j.reply);
  }catch(e){if(typer)typer.stop();m={role:'assistant',content:'Error: '+e.message,err:true}}
  if(old&&old.length){m.vs=[...old,m.content];m.vi=m.vs.length-1}
  c.msgs.push(m);busy=false;save();draw();
}
// replace the last exchange in place (retry, or edit when text is given)
function redo(c,text){
  if(busy)return;
  if(!READY){alert('The Python engine is not ready yet. Please wait a few seconds.');return}
  const i=c.msgs.map(x=>x.role).lastIndexOf('user');if(i<0)return;
  const um=c.msgs[i],file=SENT.get(um),prev=c.msgs[i+1];
  if(um.att&&!file){alert('The attachment is no longer available. Please add it again in a new message.');return}
  // forget the old exchange, only if nothing else changed since then
  if(LAST&&LAST.um===um&&BOT.dump()===LAST.after)BOT.restore(LAST.before);
  const old=text===undefined&&prev&&!prev.err?(prev.vs||[prev.content]):null;
  if(text!==undefined){um.content=text;if(i===0)c.title=text.slice(0,40)}
  c.msgs.length=i+1;
  respond(c,um,file,old);
}
function editMsg(c,m,turn){
  if(busy)return;
  const box=h('textarea',{value:m.content,dir:'auto'});
  turn.className='turn';turn.innerHTML='';
  turn.append(h('div',{className:'edit'},box,h('div',{},
    h('button',{type:'button',textContent:'Cancel',onclick:drawMsgs}),
    h('button',{type:'button',className:'pri',textContent:'Send',onclick:()=>{const v=box.value.trim();if(v)redo(c,v)}}))));
  box.focus();
}
function fit(){const t=$('in');t.style.height='auto';t.style.height=Math.min(t.scrollHeight,180)+'px';ready()}
$('new').onclick=()=>{IMG=null;showImgChip();newChat();$('side').classList.remove('open')};
$('menu').onclick=()=>$('side').classList.toggle('open');
$('send').onclick=()=>GEN?(window.OPHIS_STOP&&window.OPHIS_STOP()):send();$('in').oninput=fit;
$('in').onkeydown=e=>{if(e.key==='Enter'&&!e.shiftKey&&!/Android|iPhone/i.test(navigator.userAgent)){e.preventDefault();send()}};

// You can paste your API key between the quotes, or press the "API key" button.
const API_KEY='';
let READY=false,BOT=null,KEY=API_KEY;
KEY='';try{localStorage.removeItem('ophis_key')}catch(e){}
$('cfg').onclick=()=>window.accOpen();
(()=>{
  // The Ophis engine now runs on the server. This small adapter keeps the page's
  // memory (state) in the browser and sends it with every message.
  const b=$('boot'),SKEY='ophis_py_state';
  let STATE='';try{STATE=localStorage.getItem(SKEY)||''}catch(e){}
  const LOCAL=new Map();  // pictures kept in the browser for this visit only
  const save=s=>{STATE=s;try{localStorage.setItem(SKEY,s)}catch(e){}if(window.accStateDirty)window.accStateDirty()};
  const files=()=>{try{const o=JSON.parse(STATE||'{}');return o&&typeof o==='object'?o:{}}catch(e){return {}}};
  const base=p=>String(p).replace(/^\/?home\/pyodide\//,'').replace(/^\//,'');
  const enc=new TextEncoder();
  function talk(text){
    const x=new XMLHttpRequest();
    x.open('POST','/api/talk',false);
    x.setRequestHeader('Content-Type','application/json');
    let extra=null;try{extra=window.OPHIS_EXTRA?JSON.parse(window.OPHIS_EXTRA):null}catch(e){}
    const body=JSON.stringify({text:String(text).split('/home/pyodide/').join(''),state:STATE,extra});
    try{x.send(body)}catch(e){return JSON.stringify({reply:'Could not reach the Ophis server. Please check your connection and try again.',state:STATE})}
    let j=null;try{j=JSON.parse(x.responseText)}catch(e){}
    if(x.status===429)return JSON.stringify({limit:j||{scope:'minute',reset_at:Math.floor(Date.now()/1000)+60},reply:'',state:''});
    if(x.status!==200||!j)return JSON.stringify({reply:'The Ophis server had a problem ('+x.status+'). Please try again in a moment.',state:STATE});
    window.OPHIS_USED=!!j.used;
    if(typeof j.state==='string'&&j.state)save(j.state);
    if(/^\s*import\s/i.test(String(text))){const f=files();delete f['__cwd__/import.json'];save(JSON.stringify(f))}
    return JSON.stringify({reply:j.reply,state:STATE});
  }
  async function talkStream(text,onDelta){
    let extra=null;try{extra=window.OPHIS_EXTRA?JSON.parse(window.OPHIS_EXTRA):null}catch(e){}
    const body=JSON.stringify({text:String(text).split('/home/pyodide/').join(''),state:STATE,extra});
    let r,partial='';
    const ctl=new AbortController();if(STOPREQ)ctl.abort();window.OPHIS_STOP=()=>ctl.abort();
    const stopped=()=>({stopped:true,reply:partial,state:STATE});
    try{r=await fetch('/api/talk-stream',{method:'POST',headers:{'Content-Type':'application/json'},body,signal:ctl.signal})}catch(e){if(ctl.signal.aborted)return stopped();return JSON.parse(talk(text))}
    if(r.status===429){let j=null;try{j=await r.json()}catch(e){}return {limit:j||{scope:'minute',reset_at:Math.floor(Date.now()/1000)+60},reply:'',state:''}}
    if(!r.ok||!r.body)return JSON.parse(talk(text));  // an older server: use the normal route
    const reader=r.body.getReader(),dec=new TextDecoder();let buf='',fin=null;
    try{
      for(;;){
        const {done,value}=await reader.read();if(done)break;
        buf+=dec.decode(value,{stream:true});let i;
        while((i=buf.indexOf('\n'))>=0){
          const line=buf.slice(0,i).trim();buf=buf.slice(i+1);if(!line)continue;
          let ev;try{ev=JSON.parse(line)}catch(e){continue}
          if(ev.reset){partial='';onDelta(null)}
          else if(typeof ev.d==='string'){partial+=ev.d;onDelta(ev.d)}
          else if(ev.final)fin=ev.final;
          else if(ev.limit)fin={limit:ev.limit};
          else if(ev.error)fin={reply:'The Ophis server had a problem. Please try again in a moment.',state:''};
        }
      }
    }catch(e){}
    window.OPHIS_STOP=null;
    if(ctl.signal.aborted&&!fin)return stopped();
    if(!fin)return {reply:'The connection was interrupted. Please try again.',state:STATE};
    if(fin.limit)return {limit:fin.limit,reply:'',state:''};
    window.OPHIS_USED=!!fin.used;
    if(typeof fin.state==='string'&&fin.state)save(fin.state);
    if(/^\s*import\s/i.test(String(text))){const f=files();delete f['__cwd__/import.json'];save(JSON.stringify(f))}
    return {reply:fin.reply,state:STATE};
  }
  const fs={
    readFile(p,o){
      const k=base(p);
      if(LOCAL.has(k)){const d=LOCAL.get(k);return o&&o.encoding?new TextDecoder().decode(d):d}
      const f=files(),t=f['__cwd__/'+k]!==undefined?f['__cwd__/'+k]:f[k];
      if(typeof t==='string')return o&&o.encoding?t:enc.encode(t);
      throw new Error('ENOENT: '+k);
    },
    writeFile(p,d){
      const k=base(p);
      if(typeof d==='string'){const f=files();f['__cwd__/'+k]=d;save(JSON.stringify(f))}
      else LOCAL.set(k,d);
    },
    readdir(p){const pre=base(p).replace(/\/$/,'')+'/';return ['.','..',...[...LOCAL.keys()].filter(n=>n.startsWith(pre)).map(n=>n.slice(pre.length).split('/')[0])]},
    mkdirTree(){}
  };
  BOT={dump:()=>STATE,restore:x=>save(x),talk,talkStream,setKey:()=>{},fs};
  READY=true;b.style.display='none';
})();
// ---- Accounts: log in to keep chats and Ophis memory on the server ----
(()=>{
  const ACC={token:null,user:null,pulling:false};
  try{ACC.token=localStorage.getItem('ophis_token')||null;ACC.user=localStorage.getItem('ophis_user')||null}catch(e){}
  let SYNCED={},busy=false,again=false,timer=null,stimer=null;
  const skey=()=>'ophis_synced_'+ACC.user;
  const loadSynced=()=>{try{SYNCED=JSON.parse(localStorage.getItem(skey())||'{}')||{}}catch(e){SYNCED={}}};
  const saveSynced=()=>{try{localStorage.setItem(skey(),JSON.stringify(SYNCED))}catch(e){}};
  const sigOf=c=>{const l=c.msgs[c.msgs.length-1]||{};return (c.title||'')+'|'+c.msgs.length+'|'+String(l.content||'').length+'|'+(l.role||'')};
  const strip=(k,v)=>(k==='img'||k==='keep')?undefined:v;
  function note(t){
    let b=document.getElementById('accnote');
    if(!b){b=document.createElement('div');b.id='accnote';b.setAttribute('role','status');
      b.style.cssText='position:fixed;left:50%;bottom:96px;transform:translateX(-50%);max-width:min(92vw,460px);z-index:50;padding:12px 16px;border-radius:14px;font-size:14px;line-height:1.5;text-align:center;background:#2b2733;color:#fff;box-shadow:0 6px 24px rgba(0,0,0,.25)';
      b.onclick=()=>b.remove();document.body.append(b)}
    b.textContent=t;clearTimeout(b._t);b._t=setTimeout(()=>b.remove(),6000);
  }
  function refresh(){const b=document.getElementById('cfg');if(b&&b.firstElementChild)b.firstElementChild.textContent=ACC.token?('Account: '+ACC.user):'Log in or sign up'}
  async function api(method,path,body){
    const h={};if(body!==undefined)h['Content-Type']='application/json';if(ACC.token)h.Authorization='Bearer '+ACC.token;
    let r,j=null;
    try{r=await fetch(path,{method,headers:h,body:body===undefined?undefined:JSON.stringify(body)})}catch(e){return {ok:false,status:0,j:null}}
    try{j=await r.json()}catch(e){}
    if(r.status===401&&ACC.token&&path.indexOf('/api/account/login')!==0&&path.indexOf('/api/account/register')!==0)drop();
    return {ok:r.ok,status:r.status,j};
  }
  function drop(){ACC.token=null;try{localStorage.removeItem('ophis_token')}catch(e){}refresh();note('Please log in again.')}
  function errText(r){
    if(r.status===0)return 'Could not reach the server.';
    if(r.status===429){const s=r.j&&r.j.scope;return s==='register'?'Too many accounts were created from this connection. Try again later.':s==='login'?'Too many wrong attempts. Try again in a few minutes.':'Too many requests. Try again later.'}
    return (r.j&&typeof r.j.detail==='string'&&r.j.detail)||('Something went wrong ('+r.status+').');
  }
  window.accSchedule=()=>{if(!ACC.token)return;if(busy){again=true;return}clearTimeout(timer);timer=setTimeout(push,2000)};
  window.accStateDirty=()=>{if(!ACC.token||ACC.pulling)return;clearTimeout(stimer);stimer=setTimeout(pushState,3000)};
  async function pushState(){const s=BOT.dump();if(ACC.token&&s)await api('PUT','/api/state',{data:s})}
  async function push(){
    if(!ACC.token||busy)return;busy=true;
    try{
      for(const c of S.chats.slice()){
        if(!ACC.token)break;if(!c.msgs.length)continue;
        const sg=sigOf(c);if(SYNCED[c.id]===sg)continue;
        const r=await api('PUT','/api/chats/'+encodeURIComponent(c.id),{title:c.title||'',data:JSON.stringify({msgs:c.msgs},strip)});
        if(r.ok)SYNCED[c.id]=sg;
        else if(r.status===400||r.status===413){SYNCED[c.id]=sg;note('One chat could not be saved to your account: '+errText(r))}
        else break;
      }
      for(const id of Object.keys(SYNCED)){
        if(!ACC.token)break;
        if(!S.chats.some(c=>c.id===id)){const r=await api('DELETE','/api/chats/'+encodeURIComponent(id));if(r.ok||r.status===404)delete SYNCED[id];else break}
      }
    }finally{saveSynced();busy=false;if(again){again=false;window.accSchedule()}}
  }
  async function pull(first){
    const lr=await api('GET','/api/chats');if(!lr.ok)return false;
    const sids=new Set((lr.j.chats||[]).map(x=>x.id));
    for(const c of S.chats){if(SYNCED[c.id]&&!sids.has(c.id))delete SYNCED[c.id]}  // server lost it? then upload it again
    const missing=(lr.j.chats||[]).filter(x=>!S.chats.some(c=>c.id===x.id)&&(first||!SYNCED[x.id]));
    for(let i=0;i<missing.length;i+=5){
      await Promise.all(missing.slice(i,i+5).map(async x=>{
        const r=await api('GET','/api/chats/'+encodeURIComponent(x.id));if(!r.ok)return;
        let d={};try{d=JSON.parse(r.j.data)}catch(e){}
        const c={id:r.j.id,title:r.j.title||'Chat',msgs:Array.isArray(d.msgs)?d.msgs:[]};
        S.chats.push(c);SYNCED[c.id]=sigOf(c);
      }));
    }
    S.chats.sort((a,b)=>a.id<b.id?1:a.id>b.id?-1:0);
    if(!S.chats.length)newChat();else{if(!chat())S.cur=S.chats[0].id;save();draw()}
    saveSynced();
    const sr=await api('GET','/api/state');
    if(sr.ok){
      const remote=sr.j.data,local=BOT.dump();
      if(remote&&remote!==local){
        if(!local||confirm('This account already has saved Ophis memory (notes, goals...).\n\nOK = use the account memory on this device (this device\u2019s notes will be replaced).\nCancel = keep this device\u2019s memory and replace the account memory.')){ACC.pulling=true;BOT.restore(remote);ACC.pulling=false}
        else await pushState();
      }else if(!remote&&local)await pushState();
    }
    return true;
  }
  async function submit(mode,u,p){
    const r=await api('POST','/api/account/'+mode,{username:u,password:p});
    if(!r.ok)return {ok:false,msg:errText(r)};
    let owner=null;try{owner=localStorage.getItem('ophis_owner')}catch(e){}
    ACC.token=r.j.token;ACC.user=r.j.username;
    try{localStorage.setItem('ophis_token',ACC.token);localStorage.setItem('ophis_user',ACC.user);localStorage.setItem('ophis_owner',ACC.user)}catch(e){}
    if(owner&&owner!==ACC.user){S.chats=[];S.cur=null;ACC.pulling=true;BOT.restore('');ACC.pulling=false;save()}
    loadSynced();refresh();
    await pull(true);await push();
    return {ok:true,msg:'Signed in as '+ACC.user+'.'};
  }
  async function logout(){
    await api('POST','/api/account/logout');
    ACC.token=null;ACC.user=null;SYNCED={};
    try{localStorage.removeItem('ophis_token');localStorage.removeItem('ophis_user')}catch(e){}
    refresh();note('Logged out. Chats stay on this device until you clear the browser data.');
  }
  function el(tag,css,text){const e=document.createElement(tag);if(css)e.style.cssText=css;if(text!==undefined)e.textContent=text;return e}
  function open(){
    if(document.getElementById('accmodal'))return;
    const ov=el('div','position:fixed;inset:0;z-index:9999;background:rgba(20,10,40,.45);display:flex;align-items:center;justify-content:center;padding:16px');
    ov.id='accmodal';ov.setAttribute('role','dialog');
    const card=el('div','background:var(--bg);color:var(--ink);border:1px solid var(--line);border-radius:18px;padding:20px;width:min(92vw,380px);box-shadow:0 12px 40px rgba(0,0,0,.3);font:inherit');
    const close=()=>ov.remove();
    const btn=(t,primary)=>{const b=el('button',primary?'background:var(--eye);color:#fff;border:0;border-radius:12px;padding:11px 16px;font:inherit;cursor:pointer;flex:1':'background:transparent;color:var(--ink);border:1px solid var(--line);border-radius:12px;padding:11px 16px;font:inherit;cursor:pointer;flex:1',t);b.type='button';return b};
    if(ACC.token){
      card.append(el('b','font-size:18px;display:block','Account'));
      card.append(el('p','margin:12px 0;color:var(--dim);line-height:1.5','Signed in as '+ACC.user+'. Your chats and Ophis memory are saved to your account.'));
      const row=el('div','display:flex;gap:10px;margin-top:14px'),out=btn('Log out',false),cl=btn('Close',true);
      out.onclick=async()=>{await logout();close()};cl.onclick=close;row.append(out,cl);card.append(row);
    }else{
      const inp=(ph,type,ac)=>{const i=el('input','width:100%;padding:12px;border:1px solid var(--line);border-radius:12px;background:var(--bg);color:var(--ink);font:inherit;margin-top:10px;box-sizing:border-box');i.placeholder=ph;i.type=type;i.setAttribute('autocomplete',ac);i.setAttribute('autocapitalize','none');i.setAttribute('spellcheck','false');return i};
      card.append(el('b','font-size:18px;display:block','Log in or create an account'));
      const u=inp('Username','text','username'),p=inp('Password (8+ characters)','password','current-password');
      const msg=el('p','min-height:20px;margin:10px 0 0;color:var(--err);font-size:14px');msg.setAttribute('aria-live','polite');
      card.append(u,p,msg);
      const row=el('div','display:flex;gap:10px;margin-top:8px'),li=btn('Log in',true),su=btn('Create account',false);row.append(li,su);card.append(row);
      card.append(el('p','margin:12px 0 0;color:var(--dim);font-size:12.5px;line-height:1.5','No email needed. If you forget your password it cannot be recovered. Images are not saved to your account.'));
      const cl=btn('Close',false);cl.style.cssText+=';width:100%;margin-top:10px';cl.onclick=close;card.append(cl);
      const go=async mode=>{li.disabled=su.disabled=true;msg.style.color='var(--dim)';msg.textContent='Please wait...';
        const r=await submit(mode,u.value.trim(),p.value);li.disabled=su.disabled=false;
        if(r.ok){close();note(r.msg)}else{msg.style.color='var(--err)';msg.textContent=r.msg}};
      li.onclick=()=>go('login');su.onclick=()=>go('register');
      p.addEventListener('keydown',e=>{if(e.key==='Enter')go('login')});
      setTimeout(()=>u.focus(),50);
    }
    ov.addEventListener('click',e=>{if(e.target===ov)close()});ov.append(card);document.body.append(ov);
  }
  window.accOpen=open;
  window.OphisAccount={submit,logout,pull,push,state:ACC,synced:()=>SYNCED};
  refresh();
  if(ACC.token){loadSynced();setTimeout(async()=>{if(await pull(false))await push()},400)}
})();



// ===== Feature panels (buttons instead of typed commands) =====
const NAV=[['chat','Chat'],['notes','Notes'],['goals','Goals'],['tasks','Tasks'],['plans','Plans'],['prefs','Settings'],['more','More'],['adv','Advanced'],['mm','Multimodal'],['auto','Automation']];
const CATS={general:'General',identity:'Identity',family:'Family',goals:'Goals'};
const h=(t,p={},...k)=>{const e=document.createElement(t);Object.assign(e,p);e.append(...k);return e};
function cmd(c){
  if(!READY){alert('The Python engine is not ready yet. Please wait a few seconds.');return ''}
  const j=JSON.parse(BOT.talk(c));
  try{localStorage.setItem('ophis_py_state',j.state)}catch(e){}
  return j.reply.replace(/\n?\[Suggestion:[\s\S]*$/,'').trim();
}
const en=s=>s.replace(/[۰-۹]/g,d=>'۰۱۲۳۴۵۶۷۸۹'.indexOf(d)).replace(/[٠-٩]/g,d=>'٠١٢٣٤٥٦٧٨٩'.indexOf(d));
const OPEN=new Set();
const rows=(txt,re)=>(txt||'').split('\n').map(l=>l.match(re)).filter(Boolean);
const RG=/^(\d+)\. \[( |x)\] (.*)$/;
function show(v){
  VIEW=v;$('side').classList.remove('open');
  document.querySelectorAll('#nav button').forEach(b=>b.classList.toggle('on',b.dataset.v===v));
  const on=v==='chat';
  document.querySelector('main').classList.toggle('feat',v==='feat');
  {const th=document.getElementById('tab-home'),ti=document.getElementById('tab-img'),tm=document.getElementById('tab-more');if(th){th.classList.toggle('on',on);ti.classList.toggle('on',v==='images');tm.classList.toggle('on',v==='feat')}}
  document.querySelector('main').classList.toggle('home',on&&!chat()?.msgs.length);
  $('msgs').style.display=on?'':'none';$('f').style.display=on?'':'none';$('panel').style.display=on?'none':'block';
  $('panel').classList.toggle('image-studio',v==='images');
  if(!on)drawPanel();
}
function drawPanel(){
  const p=$('panel');p.innerHTML='';const w=h('div',{className:'wrap'});p.append(w);
  ({feat:vFeat,images:vImages,notes:vNotes,goals:vGoals,tasks:vTasks,plans:vPlans,prefs:vPrefs,more:vMore,adv:vAdv,mm:vMM,auto:vAuto})[VIEW](w);
}
function vImages(w){
  const all=[];
  S.chats.forEach(c=>c.msgs.forEach(m=>{if(m.img)all.push({img:m.img,prompt:m.prompt||m.content||'Generated image'})}));
  const back=h('button',{type:'button',textContent:'‹',title:'Back to chat',onclick:()=>show('chat')});
  const head=h('div',{className:'studio-head'},back,h('div',{},h('div',{className:'studio-title',textContent:'Image studio'}),h('div',{className:'studio-sub',textContent:'Describe an image and bring your idea to life.'})));
  if(!IMG)startImg();
  const modelWrap=h('label',{className:'studio-model-label',textContent:'Model'});
  const model=h('select',{className:'studio-model','aria-label':'Image model'},
    h('option',{value:'gpt',textContent:'GPT Image 2'}),
    h('option',{value:'pollinations',textContent:'Free (online)'}),
    h('option',{value:'mock',textContent:'Mock'})
  );
  model.value=IMG.backend||'gpt';
  model.onchange=()=>{IMG.backend=model.value;try{localStorage.setItem('ophis_img_backend',IMG.backend)}catch(e){}};
  modelWrap.append(model);
  const prompt=h('textarea',{className:'studio-prompt',placeholder:'Describe the image you want to create…',dir:'auto'});
  const actions=h('div',{className:'studio-actions'});
  const generate=h('button',{type:'button',className:'pri',textContent:'Generate image',onclick:async()=>{
    const value=prompt.value.trim();if(!value||busy)return;
    if(!IMG)startImg();
    IMG.backend=model.value;
    try{localStorage.setItem('ophis_img_backend',IMG.backend)}catch(e){}
    $('in').value=value;show('chat');await sendImage();show('images');
  }});
  actions.append(generate);
  const gallery=h('div',{className:'studio-gallery'});
  all.reverse().forEach(item=>gallery.append(h('div',{className:'studio-image'},h('img',{src:item.img,alt:item.prompt}),h('p',{textContent:item.prompt}))));
  w.className='studio';w.append(head,modelWrap,prompt,actions);
  if(all.length){w.append(h('h2',{textContent:'Your creations'}),gallery)}
}
function vFeat(w){
  w.append(h('h2',{textContent:'More features'}));
  const items=[['notes','Notes'],['goals','Goals'],['tasks','Tasks'],['plans','Plans'],['more','More'],['adv','Advanced'],['mm','Multimodal'],['auto','Automation']];
  const g=h('div',{className:'fgrid'},...items.map(([k,n])=>h('button',{type:'button',textContent:n,onclick:()=>show(k)})),
    h('button',{type:'button',textContent:'Settings',onclick:()=>{const x=document.getElementById('gear');if(x)x.click()}}));
  w.append(g);
}
const delBtn=fn=>h('button',{textContent:'Delete',onclick:()=>ask('Delete this?',()=>{fn();drawPanel()})});
function vNotes(w){
  const cat=h('select',{},...Object.keys(CATS).map(c=>h('option',{value:c,textContent:CATS[c]})));
  const inp=h('input',{placeholder:'New note...',dir:'auto'});
  const add=h('button',{className:'pri',textContent:'Add',onclick:()=>{if(!inp.value.trim())return;cmd('remember '+cat.value+' '+inp.value.trim());drawPanel()}});
  const q=h('input',{placeholder:'Search notes...',dir:'auto',style:'width:100%;margin-top:10px'});
  const list=h('div');
  const pri=h('input',{placeholder:'Priority 1-30 (optional)',inputMode:'numeric',style:'max-width:190px'});
  const src=h('input',{placeholder:'Source (optional)',dir:'auto',style:'max-width:190px'});
  add.onclick=()=>{
    if(!inp.value.trim())return;
    const p=en(pri.value.trim()),s=src.value.trim().replace(/\s+/g,'-');
    cmd('remember'+(/^\d+$/.test(p)?' --priority '+p:'')+(s?' --source '+s:'')+' '+cat.value+' '+inp.value.trim());
    drawPanel();
  };
  const tagOut=h('pre',{className:'out',dir:'auto',style:'display:none'});
  const tq=h('input',{placeholder:'Search by #tag or keyword...',dir:'auto'});
  const tgo=()=>{if(tq.value.trim()){tagOut.style.display='block';tagOut.textContent=cmd('search '+tq.value.trim())}};
  tq.onkeydown=e=>{if(e.key==='Enter')tgo()};
  w.append(h('h2',{textContent:'Notes'}),h('div',{className:'row'},cat,inp,add),h('div',{className:'row',style:'margin-top:8px'},pri,src),
    h('div',{className:'row',style:'margin-top:10px'},tq,h('button',{textContent:'Search tags',onclick:tgo})),tagOut,q,list);
  const all=rows(cmd('memory'),/^(\d+)\. \[([^\]]+)\] (.*)$/);
  const fill=()=>{
    list.innerHTML='';const s=q.value.trim().toLowerCase();
    const sh=all.filter(m=>!s||m[3].toLowerCase().includes(s));
    if(!sh.length)list.append(h('div',{className:'dim',textContent:all.length?'Nothing found.':'No notes yet.'}));
    sh.forEach(m=>list.append(h('div',{className:'card2'},
      h('span',{className:'tag',textContent:CATS[m[2]]||m[2]}),
      h('span',{className:'txt',dir:'auto',textContent:m[3]}),
      h('button',{textContent:'Priority',onclick:()=>{const n=en(prompt('Priority for this note (1 to 30):','10')||'');if(/^\d+$/.test(n)){cmd('priority '+m[1]+' '+n);alert('Saved')}}}),
      h('button',{textContent:'Edit',onclick:()=>{const t=prompt('Edit note:',m[3]);if(t&&t.trim()){cmd('edit '+m[1]+' '+t.trim());drawPanel()}}}),
      delBtn(()=>cmd('delete '+m[1])))));
  };
  q.oninput=fill;fill();
  const cc=h('select',{},...Object.keys(CATS).map(c=>h('option',{value:c,textContent:CATS[c]})));
  w.append(h('h2',{textContent:'Bulk delete'}),h('div',{className:'row'},cc,
    h('button',{textContent:'Delete this category',onclick:()=>ask('Delete all notes in this category?',()=>{cmd('forget '+cc.value);drawPanel()})}),
    h('button',{textContent:'Delete all notes',onclick:()=>{if(prompt('To delete all notes, type: delete')==='delete'){cmd('forget all');drawPanel()}}})));
}
function item(g,kind,extra){
  const done=g[2]==='x';
  const cb=h('input',{type:'checkbox',checked:done,disabled:done,onchange:()=>{cmd(kind+' done '+g[1]);drawPanel()}});
  return h('div',{className:'card2'+(done?' done':'')},cb,h('span',{className:'txt',dir:'auto',textContent:g[3]}),extra||'',delBtn(()=>cmd(kind+' delete '+g[1])));
}
function vGoals(w){
  const inp=h('input',{placeholder:'New goal...',dir:'auto'});
  w.append(h('h2',{textContent:'Goals'}),h('div',{className:'row'},inp,h('button',{className:'pri',textContent:'Add',onclick:()=>{if(inp.value.trim()){cmd('goals add '+inp.value.trim());drawPanel()}}})));
  const fq=h('input',{placeholder:'Search goals...',dir:'auto'});
  const ff=h('select',{},...[['','All'],['open','Open'],['done','Done']].map(o=>h('option',{value:o[0],textContent:o[1]})));
  const box=h('div');
  w.append(h('div',{className:'row',style:'margin-top:10px'},fq,ff),box);
  const fill=()=>{
    box.innerHTML='';
    const t=fq.value.trim();
    const it=rows(cmd(t?'goals search '+t:'goals list'+(ff.value?' '+ff.value:'')),RG).filter(g=>!t||!ff.value||(ff.value==='done')===(g[2]==='x'));
    if(!it.length)box.append(h('div',{className:'dim',textContent:t||ff.value?'Nothing found.':'No goals yet.'}));
    it.forEach(g=>box.append(item(g,'goals')));
  };
  fq.oninput=fill;ff.onchange=fill;fill();
}
function vTasks(w){
  const gs=rows(cmd('goals list'),RG);
  const sel=h('select',{},h('option',{value:'',textContent:'No goal'}),...gs.map(g=>h('option',{value:g[1],textContent:g[3]})));
  const inp=h('input',{placeholder:'New task...',dir:'auto'});
  w.append(h('h2',{textContent:'Tasks'}),h('div',{className:'row'},sel,inp,h('button',{className:'pri',textContent:'Add',onclick:()=>{if(inp.value.trim()){cmd('tasks add '+(sel.value?sel.value+' ':'')+inp.value.trim());drawPanel()}}})));
  const TR=/^(\d+)\. \[( |x)\] (.*?)(?: \(goal (\d+)\))?$/;
  const fq=h('input',{placeholder:'Search tasks...',dir:'auto'});
  const ff=h('select',{},...[['','All'],['open','Open'],['done','Done']].map(o=>h('option',{value:o[0],textContent:o[1]})));
  const box=h('div');
  w.append(h('div',{className:'row',style:'margin-top:10px'},fq,ff),box);
  const fill=()=>{
    box.innerHTML='';
    const q=fq.value.trim();
    const it=rows(cmd(q?'tasks search '+q:'tasks list'+(ff.value?' '+ff.value:'')),TR).filter(t=>!q||!ff.value||(ff.value==='done')===(t[2]==='x'));
    if(!it.length)box.append(h('div',{className:'dim',textContent:q||ff.value?'Nothing found.':'No tasks yet.'}));
    it.forEach(t=>box.append(item(t,'tasks',t[4]?h('span',{className:'tag',textContent:'Goal '+t[4]}):'')));
  };
  fq.oninput=fill;ff.onchange=fill;fill();
}
function vPrefs(w){
  const pf={};rows(cmd('profile'),/^- (\w+): (.*)$/).forEach(m=>pf[m[1]]=m[2]);
  const st=h('div',{className:'dim'});
  const pick=(label,opts,cur,pre)=>{
    const s=h('select',{},...opts.map(o=>h('option',{value:o[0],textContent:o[1],selected:o[0]===cur})));
    s.onchange=()=>{if(s.value){cmd(pre+' '+s.value);st.textContent='Saved ✓'}};
    return h('label',{className:'fld'},label,s);
  };
  const nick=h('input',{value:pf.nickname||'',dir:'auto'});
  w.append(h('h2',{textContent:'Personalization'}),
    h('label',{className:'fld'},'Nickname',h('div',{className:'row'},nick,h('button',{textContent:'Save',onclick:()=>{if(nick.value.trim()){cmd('preference set nickname '+nick.value.trim());st.textContent='Saved ✓'}}}))),
    pick('Speaking style',[['calm','Calm'],['warm','Warm'],['direct','Direct'],['formal','Formal'],['playful','Playful']],pf.style,'style'),
    pick('Mood',[['','Choose'],['calm','Calm'],['soft','Soft'],['serious','Serious'],['reflective','Reflective'],['curious','Curious']],'','mood'),
    pick('Response length',[['short','Short'],['normal','Normal'],['detailed','Detailed']],pf.response_length,'preference set response_length'),
    st);
}
function vPlans(w){
  const title=h('input',{placeholder:'New plan...',dir:'auto'});
  const pr=h('select',{},...[1,2,3,4,5].map(n=>h('option',{value:n,textContent:'Priority '+n,selected:n===3})));
  const due=h('input',{type:'date'});
  const stepsIn=h('input',{placeholder:'Steps, separated by ; (optional)',dir:'auto'});
  const rep=h('pre',{className:'out',dir:'auto',style:'display:none'});
  const flt=h('select',{},...[['all','All'],['active','Active'],['paused','Paused'],['done','Done'],['archived','Archived']].map(o=>h('option',{value:o[0],textContent:o[1]})));
  const list=h('div');
  w.append(h('h2',{textContent:'Plans'}),
    h('div',{className:'row'},title,pr,due,h('button',{className:'pri',textContent:'Add',onclick:()=>{if(!title.value.trim())return;cmd('plan add '+title.value.trim()+' --priority '+pr.value+(due.value?' --due '+due.value:'')+(stepsIn.value.trim()?' --steps '+stepsIn.value.trim():''));drawPanel()}})),
    h('div',{className:'row',style:'margin-top:8px'},stepsIn),
    h('div',{className:'row',style:'margin-top:10px;align-items:center'},'Show:',flt,h('button',{textContent:'Plan report',onclick:()=>{rep.style.display='block';rep.textContent=cmd('plan report')}})),rep,list);
  const ST=[['active','Active'],['paused','Paused'],['done','Done'],['archived','Archived']];
  const fill=()=>{
    list.innerHTML='';
    const ps=rows(cmd('plan list '+flt.value),/^(\d+)\. \[(\w+)\] (.*?) \((\d+)%\)/);
    if(!ps.length)list.append(h('div',{className:'dim',textContent:'No plans.'}));
    ps.forEach(p=>{
      const id=p[1],open=OPEN.has(id);
      const steps=h('div',{style:'margin:0 0 8px;padding-inline-start:16px;display:'+(open?'block':'none')});
      if(open){
        rows(cmd('plan show '+id),RG).forEach(s=>steps.append(h('label',{className:'card2'+(s[2]==='x'?' done':'')},
          h('input',{type:'checkbox',checked:s[2]==='x',onchange:e=>{cmd('plan step '+(e.target.checked?'done ':'open ')+id+' '+s[1]);fill()}}),
          h('span',{className:'txt',dir:'auto',textContent:s[3]}))));
        const si=h('input',{placeholder:'New step...',dir:'auto'});
        steps.append(h('div',{className:'row'},si,h('button',{textContent:'Add step',onclick:()=>{if(si.value.trim()){cmd('plan step add '+id+' '+si.value.trim());fill()}}})));
      }
      const st=h('select',{onchange:()=>{cmd('plan status '+id+' '+st.value);fill()}},...ST.map(o=>h('option',{value:o[0],textContent:o[1],selected:o[0]===p[2]})));
      const tog=h('button',{textContent:open?'Hide steps':'Steps',onclick:()=>{OPEN.has(id)?OPEN.delete(id):OPEN.add(id);fill()}});
      list.append(h('div',{},h('div',{className:'card2'+(p[2]==='done'?' done':'')},
        h('span',{className:'tag',textContent:p[4]+'%'}),h('span',{className:'txt',dir:'auto',textContent:p[3]}),st,tog,delBtn(()=>{OPEN.delete(id);cmd('plan delete '+id)})),steps));
    });
  };
  flt.onchange=fill;fill();
}
function vMore(w){
  const out=h('pre',{className:'out',dir:'auto'});
  const run=(label,c)=>h('button',{textContent:label,onclick:()=>{out.textContent=cmd(c)}});
  const grp=(title,...b)=>[h('h2',{textContent:title}),h('div',{className:'row'},...b)];
  const q=h('input',{placeholder:'Topic to find related items...',dir:'auto'});
  const sess=h('div');
  const loadSess=()=>{
    sess.innerHTML='';
    const ss=rows(cmd('sessions'),/^(\d+)\. (\S+) \| turns: (\d+)/);
    if(!ss.length){sess.append(h('div',{className:'dim',textContent:'No saved sessions yet. Use "Summarize chat" to save one.'}));return}
    ss.forEach(m=>sess.append(h('div',{className:'card2'},
      h('span',{className:'tag',textContent:m[2].slice(0,10)}),
      h('span',{className:'txt',textContent:'Session '+m[1]+' · '+m[3]+' turns'}),
      h('button',{textContent:'Details',onclick:()=>{out.textContent=cmd('sessions '+m[1])}}))));
  };
  const askRun=(label,msg,pre,confirmMsg)=>h('button',{textContent:label,onclick:()=>{
    const v=prompt(msg);if(!v||!v.trim())return;
    if(confirmMsg&&!confirm(confirmMsg))return;
    out.textContent=cmd(pre+' '+v.trim());
  }});
  const bl=h('div');
  const loadB=()=>{
    bl.innerHTML='';
    rows(cmd('backup list'),/^- (\S+)$/).forEach(m=>bl.append(h('div',{className:'card2'},
      h('span',{className:'txt',dir:'ltr',textContent:m[1]}),
      h('button',{textContent:'Restore',onclick:()=>ask('Restore your data from this backup?',()=>{out.textContent=cmd('backup restore '+m[1]);loadB()})}))));
  };
  const exportFile=()=>{
    out.textContent=cmd('export /home/pyodide/export.json');
    try{
      const d=BOT.fs.readFile('/home/pyodide/export.json',{encoding:'utf8'});
      const a=h('a',{href:URL.createObjectURL(new Blob([d],{type:'application/json'})),download:'ophis_export.json'});
      document.body.append(a);a.click();a.remove();
    }catch(e){out.textContent+='\nError: '+e.message}
  };
  const file=h('input',{type:'file',accept:'.json',style:'display:none',onchange:()=>{
    const f=file.files[0];if(!f)return;
    f.text().then(t=>{BOT.fs.writeFile('/home/pyodide/import.json',t);out.textContent=cmd('import /home/pyodide/import.json');file.value='';loadB()});
  }});
  w.append(
    ...grp('Reports',run('Overview','overview'),run('Stats','stats'),run('Check conflicts','conflicts'),run('History','history'),run('Profile','profile'),run('Notes timeline','timeline')),
    out,
    ...grp('Chat and sessions',run('Summarize chat','summarize'),h('button',{textContent:'List sessions',onclick:loadSess}),run('Check for repetition','/stuck'),run('Suggest alternatives','/alternatives')),
    sess,
    h('div',{className:'row',style:'margin-top:10px'},q,h('button',{textContent:'Find related items',onclick:()=>{if(q.value.trim())out.textContent=cmd('context '+q.value.trim())}})),
    ...grp('Ophis behavior',run('Suggestions on','/suggest on'),run('Suggestions off','/suggest off'),run('Suggestion status','/suggest status'),run('Be silent','be silent'),run('Speak again','speak again')),
    ...grp('Maintenance',run('Optimize','optimize'),run('Update data structure','migrate')),
    ...grp('Users',run('List users','user list'),askRun('Switch user','Name of the user to switch to:','user switch'),askRun('Add user','Name of the new user (creator only):','user add'),askRun('Remove user','Name of the user to remove (creator only):','user remove','Remove this user?')),
    ...grp('Security (local passcode)',run('Status','auth status'),
      h('button',{textContent:'Set up passcode',onclick:()=>{const v=prompt('Choose a passcode:');if(!v||!v.trim())return;if(!confirm('This is only a local barrier, and if you forget the passcode you may lose access to creator-only actions. Continue?'))return;out.textContent=cmd('auth setup '+v.trim())}}),
      askRun('Log in','Passcode:','auth login'),run('Log out','auth logout')),
    h('h2',{textContent:'Backup'}),
    h('div',{className:'row'},h('button',{className:'pri',textContent:'Create backup',onclick:()=>{out.textContent=cmd('backup create');loadB()}}),
      h('button',{textContent:'Download export',onclick:exportFile}),h('button',{textContent:'Import file',onclick:()=>file.click()}),file),
    bl);
  loadB();
}
function vAdv(w){
  const out=h('pre',{className:'out',dir:'auto'});
  const run=(label,c)=>h('button',{textContent:label,onclick:()=>{out.textContent=cmd(c)}});
  const sure=(label,c,msg)=>h('button',{textContent:label,onclick:()=>ask(msg,()=>{out.textContent=cmd(c)})});
  const row=(...b)=>h('div',{className:'row',style:'margin-top:8px'},...b);
  const grp=(title,...b)=>[h('h2',{textContent:title}),h('div',{className:'row'},...b)];
  const opt=a=>a.map(o=>h('option',{value:o,textContent:o}));
  // feedback
  const rate=h('select',{},...[5,4,3,2,1].map(n=>h('option',{value:n,textContent:n+' / 5'})));
  const note=h('input',{placeholder:'Note (optional)',dir:'auto'});
  // pins
  const pinIn=h('input',{placeholder:'Something Ophis should always keep in mind...',dir:'auto'});
  const pins=h('div');
  const loadPins=()=>{
    pins.innerHTML='';
    rows(cmd('/pins'),/^(\d+)\. (.*)$/).forEach(m=>pins.append(h('div',{className:'card2'},
      h('span',{className:'txt',dir:'auto',textContent:m[2]}),
      h('button',{textContent:'Unpin',onclick:()=>{cmd('/unpin '+m[1]);loadPins()}}))));
  };
  // memory vault
  const mq=h('input',{placeholder:'Search saved summaries...',dir:'auto'});
  // reasoning
  const th=h('input',{placeholder:'0.0 to 1.0',inputMode:'decimal',style:'max-width:120px'});
  const lk=h('select',{},...opt(['calm','warm','direct','formal','playful','energetic']));
  const tq=h('input',{placeholder:'Describe a task to preview a tool plan...',dir:'auto'});
  w.append(h('h2',{textContent:'Advanced'}),out,
    ...grp('Feedback',run('Good','/good'),run('Bad','/bad'),run('Disapprove','/disapprove'),run('Ratings','/ratings'),sure('Clear feedback','/clear_feedback','Clear all feedback history?')),
    row(rate,note,h('button',{textContent:'Send rating',onclick:()=>{out.textContent=cmd('/feedback '+rate.value+(note.value.trim()?' '+note.value.trim():''));note.value=''}})),
    h('h2',{textContent:'Pinned reminders'}),
    row(pinIn,h('button',{className:'pri',textContent:'Pin',onclick:()=>{if(pinIn.value.trim()){out.textContent=cmd('/pin '+pinIn.value.trim());pinIn.value='';loadPins()}}})),pins,
    ...grp('Conversation',run('Retry last message','/retry'),run('Undo','/undo'),run('Compact history','/compact'),run('Window info','/window')),
    ...grp('Memory vault',run('Status','/memory'),run('Summarize session','/memory summarize'),run('List summaries','/memory list'),run('Auto-summary on','/memory auto on'),run('Auto-summary off','/memory auto off'),sure('Clear vault','/memory clear','Delete all saved summaries?')),
    row(mq,h('button',{textContent:'Search',onclick:()=>{if(mq.value.trim())out.textContent=cmd('/memory search '+mq.value.trim())}})),
    ...grp('Reasoning and quality',run('Reasoning on','/reasoning on'),run('Reasoning off','/reasoning off'),run('Reasoning status','/reasoning status'),run('Uncertainty on','/uncertainty on'),run('Uncertainty off','/uncertainty off'),run('Confidence','/confidence'),run('Quality','/quality status'),run('Evaluate quality','/quality evaluate'),run('Quality report','/quality report'),run('Last plan','/lastplan'),run('Citations','/citations'),sure('Clear citations','/clear_citations','Clear stored citations?'),run('Reinforcement','/reinforce')),
    row(th,h('button',{textContent:'Set uncertainty threshold',onclick:()=>{const v=en(th.value.trim());if(v)out.textContent=cmd('/threshold '+v)}})),
    ...grp('Persona',run('Persona stability','/style'),run('Drift','/drift'),run('Unlock style','/style lock')),
    row(lk,h('button',{textContent:'Lock style',onclick:()=>{out.textContent=cmd('/style lock '+lk.value)}})),
    ...grp('Model and network',run('Model status','/model status'),run('Fallback on','/model fallback on'),run('Fallback off','/model fallback off'),run('Go online','/mode online'),run('Go offline','/mode offline'),run('Offline status','/offline'),run('Diagnostics','/doctor'),run('Input types','/modal')),
    ...grp('Tools',run('List tools','/tools'),run('Pending actions','/pending'),run('Execution report','/report'),run('Cancel running','/cancel'),run('Stop running','/stop')),
    row(tq,h('button',{textContent:'Preview tool plan',onclick:()=>{if(tq.value.trim())out.textContent=cmd('/toolplan '+tq.value.trim())}})),
    ...grp('System',run('Self-test (stress)','/stress'),run('Release info','/release')));
  loadPins();
}
function speechLangFor(t){
  if(/[\u0600-\u06FF]/.test(t))return 'fa-IR';
  if(/[\u3040-\u30FF\u4E00-\u9FFF]/.test(t))return 'ja-JP';
  try{return voiceLangOut()}catch(e){return 'en-US'}
}
function speechChunks(s){
  const parts=s.match(/[^.!?؟۔。！？\n]+[.!?؟۔。！？]*\s*/g)||[s],out=[];let cur='';
  for(const p of parts){if((cur+p).length>180&&cur){out.push(cur);cur=p}else cur+=p}
  if(cur.trim())out.push(cur);return out;
}
function browserSpeak(t,done){
  let fin=false;const finish=()=>{if(fin)return;fin=true;if(typeof done==='function')done()};
  try{
    if(!window.speechSynthesis||!window.SpeechSynthesisUtterance){finish();return}
    speechSynthesis.cancel();
    const clean=String(t).replace(/\[Suggestion:[\s\S]*$/,'').replace(/[*`#]/g,'').trim();
    if(!clean){finish();return}
    const lang=speechLangFor(clean),voice=matchingSpeechVoice(lang),chunks=speechChunks(clean);
    chunks.forEach((c,i)=>{
      const u=new SpeechSynthesisUtterance(c);u.lang=lang;if(voice)u.voice=voice;u.rate=1;
      if(i===chunks.length-1){u.onend=finish}
      u.onerror=e=>{if(e.error!=='interrupted'&&e.error!=='canceled')finish()};
      speechSynthesis.speak(u);
    });
  }catch(e){finish()}
}
try{if(window.speechSynthesis)speechSynthesis.onvoiceschanged=()=>speechSynthesis.getVoices()}catch(e){}

// ===== Natural voice: Gemini TTS (falls back to the browser voice if it fails) =====
const TTS_DEF={base:'https://api.gapgpt.ir/v1',model:'gemini-3.8-flash-tts',voice:'Kore'};
const ttsGet=(k,d)=>{try{return localStorage.getItem('ophis_tts_'+k)||d}catch(e){return d}};
const ttsSet=(k,v)=>{try{localStorage.setItem('ophis_tts_'+k,v)}catch(e){}};
const ttsOn=()=>ttsGet('on','1')==='1';
function voiceToast(m){
  try{
    let d=document.getElementById('vtoast');
    if(!d){d=document.createElement('div');d.id='vtoast';d.dir='ltr';d.style.cssText='position:fixed;left:12px;right:12px;bottom:14px;z-index:99;max-width:560px;margin:0 auto;background:#b3261e;color:#fff;border-radius:12px;padding:10px 14px;font:13px/1.5 system-ui,sans-serif;white-space:pre-wrap;word-break:break-word';document.body.appendChild(d)}
    d.textContent=m;d.style.display='block';clearTimeout(d._t);d._t=setTimeout(()=>d.style.display='none',12000);
  }catch(e){}
}
async function httpErr(r){let b='';try{b=(await r.text()).slice(0,220)}catch(e){}return new Error('HTTP '+r.status+(b?' - '+b:''))}
const TTS_STYLE='Say the following in a warm, natural, expressive human voice, like a friendly person talking, with relaxed pacing and gentle pauses:\n';
const TTS={tok:0,audio:null,playing:false,url:null};
const isSpeaking=()=>TTS.playing||!!(window.speechSynthesis&&speechSynthesis.speaking);
function stopSpeech(){
  TTS.tok++;TTS.playing=false;
  try{if(TTS.audio){TTS.audio.onended=TTS.audio.onerror=null;TTS.audio.pause();TTS.audio=null}}catch(e){}
  try{if(TTS.url){URL.revokeObjectURL(TTS.url);TTS.url=null}}catch(e){}
  try{if(window.speechSynthesis)speechSynthesis.cancel()}catch(e){}
}
function pcmToWav(b64,rate=24000){
  const bin=atob(b64),n=bin.length,buf=new ArrayBuffer(44+n),v=new DataView(buf);
  const w=(o,s)=>{for(let i=0;i<s.length;i++)v.setUint8(o+i,s.charCodeAt(i))};
  w(0,'RIFF');v.setUint32(4,36+n,true);w(8,'WAVEfmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);
  v.setUint32(24,rate,true);v.setUint32(28,rate*2,true);v.setUint16(32,2,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n,true);
  const u=new Uint8Array(buf);for(let i=0;i<n;i++)u[44+i]=bin.charCodeAt(i);
  return new Blob([buf],{type:'audio/wav'});
}
async function ttsFetch(text,tok){
  const voice=ttsGet('voice',TTS_DEF.voice);
  const ctl=new AbortController(),t=setTimeout(()=>ctl.abort(),45000);
  try{
    const r=await fetch('/api/tts',{method:'POST',signal:ctl.signal,headers:{'Content-Type':'application/json'},body:JSON.stringify({text:TTS_STYLE+text,voice})});
    if(!r.ok)throw await httpErr(r);
    const b=await r.blob();
    if(!b.size||/json|text/.test(b.type))throw new Error('bad audio');
    return b;
  }finally{clearTimeout(t)}
}
function cloudSpeak(clean,done){
  const tok=++TTS.tok,chunks=speechChunks(clean).map(c=>c.trim()).filter(Boolean);
  let finished=false;const finish=()=>{if(finished)return;finished=true;TTS.playing=false;if(typeof done==='function')done()};
  const fallback=i=>{if(tok!==TTS.tok)return;const rest=chunks.slice(i).join(' ');if(rest)browserSpeak(rest,finish);else finish()};
  // merge into ~350-char pieces: fewer requests, smoother voice
  const parts=[];let cur='';for(const c of chunks){if((cur+' '+c).length>350&&cur){parts.push(cur);cur=c}else cur=cur?cur+' '+c:c}if(cur)parts.push(cur);
  chunks.length=0;chunks.push(...parts);
  TTS.playing=true;
  let next=ttsFetch(chunks[0],tok);
  (async()=>{
    for(let i=0;i<chunks.length;i++){
      let blob;
      try{blob=await next}catch(e){console.warn('Gemini TTS failed, using browser voice',e);voiceToast('Gemini voice failed ('+ttsGet('model',TTS_DEF.model)+' @ '+ttsGet('base',TTS_DEF.base)+')\n'+(e&&e.message||e)+'\nUsing the browser voice instead.');return fallback(i)}
      if(tok!==TTS.tok)return;
      if(i+1<chunks.length){next=ttsFetch(chunks[i+1],tok);next.catch(()=>{})}
      const url=URL.createObjectURL(blob);TTS.url=url;
      const ok=await new Promise(res=>{
        const a=new Audio(url);TTS.audio=a;
        a.onended=()=>res(true);a.onerror=()=>res(false);
        a.play().catch(()=>res(false));
      });
      try{URL.revokeObjectURL(url)}catch(e){}
      if(tok!==TTS.tok)return;
      if(!ok){voiceToast('Gemini voice: audio could not be played.');return fallback(i)}
    }
    finish();
  })();
}
function speakText(t,done){
  const clean=String(t).replace(/\[Suggestion:[\s\S]*$/,'').replace(/https?:\/\/\S+/g,'').replace(/[*`#_>]/g,'').trim();
  if(!clean){if(typeof done==='function')done();return}
  stopSpeech();
  if(ttsOn())cloudSpeak(clean,done);else browserSpeak(clean,done);
}

// ===== Speech input: Whisper (records audio, sends it for transcription; falls back to browser recognition) =====
const STT_DEF={base:'https://api.gapgpt.ir/v1',model:'whisper-1'};
const sttGet=(k,d)=>{try{return localStorage.getItem('ophis_stt_'+k)||d}catch(e){return d}};
const sttSet=(k,v)=>{try{localStorage.setItem('ophis_stt_'+k,v)}catch(e){}};
const WSTT={bad:false};
async function toWav16k(blob){
  const ab=await blob.arrayBuffer();
  const AC=window.AudioContext||window.webkitAudioContext,ac=new AC();
  let buf;try{buf=await ac.decodeAudioData(ab)}finally{try{ac.close()}catch(e){}}
  const len=Math.max(1,Math.ceil(buf.duration*16000)),oc=new OfflineAudioContext(1,len,16000);
  const src=oc.createBufferSource();src.buffer=buf;src.connect(oc.destination);src.start();
  const d=(await oc.startRendering()).getChannelData(0),n=d.length,out=new ArrayBuffer(44+n*2),v=new DataView(out);
  const w=(o,t)=>{for(let i=0;i<t.length;i++)v.setUint8(o+i,t.charCodeAt(i))};
  w(0,'RIFF');v.setUint32(4,36+n*2,true);w(8,'WAVEfmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);
  v.setUint32(24,16000,true);v.setUint32(28,32000,true);v.setUint16(32,2,true);v.setUint16(34,16,true);w(36,'data');v.setUint32(40,n*2,true);
  for(let i=0;i<n;i++){const x=Math.max(-1,Math.min(1,d[i]));v.setInt16(44+i*2,x<0?x*32768:x*32767,true)}
  return new Blob([out],{type:'audio/wav'});
}
function WhisperSR(){
  const s=this;s.lang='en-US';s.onresult=s.onerror=s.onend=null;
  let mr=null,stream=null,ctx=null,timer=null,chunks=[],aborted=false,manual=false,ended=false,heard=false,t0=0,lastVoice=0;
  const cleanup=()=>{clearInterval(timer);try{stream&&stream.getTracks().forEach(t=>t.stop())}catch(e){}try{ctx&&ctx.close()}catch(e){}};
  const end=()=>{if(ended)return;ended=true;cleanup();s.onend&&s.onend()};
  const err=e=>{s.onerror&&s.onerror({error:e})};
  s.start=async()=>{
    try{
      stream=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true}});
    }catch(e){err('not-allowed');end();return}
    if(aborted){end();return}
    try{
      const types=['audio/webm;codecs=opus','audio/webm','audio/mp4','audio/ogg;codecs=opus'];
      const mt=types.find(t=>window.MediaRecorder&&MediaRecorder.isTypeSupported(t));
      mr=new MediaRecorder(stream,mt?{mimeType:mt}:undefined);
      mr.ondataavailable=e=>{if(e.data&&e.data.size)chunks.push(e.data)};
      mr.onstop=async()=>{
        cleanup();
        if(aborted){end();return}
        if(!heard&&!manual){err('no-speech');end();return}
        const blob=new Blob(chunks,{type:mr.mimeType||'audio/webm'});
        if(blob.size<1500){err('no-speech');end();return}
        try{
          let up=blob,ext=/mp4/.test(blob.type)?'mp4':/ogg/.test(blob.type)?'ogg':'webm';
          try{up=await toWav16k(blob);ext='wav'}catch(e){console.warn('WAV convert failed, sending original',e)}
          const fd=new FormData();
          fd.append('file',up,'speech.'+ext);
          fd.append('model',sttGet('model',STT_DEF.model));
          fd.append('response_format','json');
          const lg=(s.lang||'').split('-')[0];if(lg)fd.append('language',lg);
          const ctl=new AbortController(),tm=setTimeout(()=>ctl.abort(),45000);
          let r;try{r=await fetch('/api/stt?ext='+ext+'&lang='+encodeURIComponent(lg),{method:'POST',signal:ctl.signal,headers:{'Content-Type':'application/octet-stream'},body:up})}finally{clearTimeout(tm)}
          if(!r.ok)throw await httpErr(r);
          const j=await r.json(),text=String(j.text||'').trim();
          if(aborted){end();return}
          if(!text){err('no-speech');end();return}
          const res=[Object.assign([{transcript:text}],{isFinal:true})];
          s.onresult&&s.onresult({resultIndex:0,results:res});
        }catch(e){console.warn('Whisper failed, using browser recognition',e);voiceToast('Whisper failed ('+sttGet('model',STT_DEF.model)+')\n'+(e&&e.message||e)+'\nUsing browser recognition instead.');WSTT.bad=true;err('network')}
        end();
      };
      mr.start();
      t0=Date.now();
      ctx=new (window.AudioContext||window.webkitAudioContext)();
      const an=ctx.createAnalyser();an.fftSize=1024;ctx.createMediaStreamSource(stream).connect(an);
      const buf=new Uint8Array(an.fftSize);
      timer=setInterval(()=>{
        an.getByteTimeDomainData(buf);let sum=0;for(const v of buf){const d=(v-128)/128;sum+=d*d}
        const rms=Math.sqrt(sum/buf.length),now=Date.now();
        if(rms>0.025){heard=true;lastVoice=now}
        if(mr.state!=='recording')return;
        if((heard&&now-lastVoice>1300)||(!heard&&now-t0>8000&&!manual)||now-t0>60000)mr.stop();
      },100);
    }catch(e){err('audio-capture');end()}
  };
  s.stop=()=>{manual=true;if(mr&&mr.state==='recording')mr.stop();else if(!mr){aborted=true;end()}};
  s.abort=()=>{aborted=true;if(mr&&mr.state==='recording')mr.stop();else end()};
}
function pickSR(){
  const N=window.SpeechRecognition||window.webkitSpeechRecognition;
  const ok=sttGet('on','1')==='1'&&!WSTT.bad&&navigator.mediaDevices&&window.MediaRecorder;
  return ok?WhisperSR:N;
}
function speakIt(t){try{if(localStorage.getItem('ophis_speak')==='1')speakText(t)}catch(e){}}
function imgNode(path){
  try{
    const d=BOT.fs.readFile('/home/pyodide/'+path);
    const png=d[0]===0x89&&d[1]===0x50,jpg=d[0]===0xff&&d[1]===0xd8,gif=d[0]===0x47&&d[1]===0x49,web=d[0]===0x52&&d[1]===0x49;
    if(!(png||jpg||gif||web))return h('div',{className:'dim',textContent:path+' (placeholder file made by the mock backend, not a viewable picture)'});
    const type=png?'image/png':jpg?'image/jpeg':gif?'image/gif':'image/webp';
    return h('img',{src:URL.createObjectURL(new Blob([d],{type})),alt:path,style:'max-width:100%;border-radius:12px'});
  }catch(e){return h('div',{className:'dim',textContent:'Cannot open '+path})}
}
function imgFiles(){
  try{return BOT.fs.readdir('/home/pyodide/generated_images').filter(f=>f!=='.'&&f!=='..')}catch(e){return []}
}
function vMM(w){
  const out=h('pre',{className:'out',dir:'auto'});
  const pv=h('div',{style:'margin-top:10px'});
  const showPv=p=>{pv.innerHTML='';pv.append(imgNode(p))};
  const fin=r=>{out.textContent=r;const m=r.match(/(?:Saved To|Result Image): (\S+)/);if(m)showPv(m[1])};
  const run=(label,c)=>h('button',{textContent:label,onclick:()=>fin(cmd(c))});
  const sure=(label,c,msg)=>h('button',{textContent:label,onclick:()=>ask(msg,()=>{fin(cmd(c))})});
  const row=(...b)=>h('div',{className:'row',style:'margin-top:8px'},...b);
  const grp=(title,...b)=>[h('h2',{textContent:title}),h('div',{className:'row'},...b)];
  const opt=a=>a.map(o=>h('option',{value:o[0],textContent:o[1]}));
  const files=imgFiles();
  const fsel=h('select',{},...opt(files.length?files.map(f=>[f,f]):[['','No images yet']]));
  const gp=h('input',{placeholder:'Describe the image to generate...',dir:'auto'});
  const be=h('select',{},...opt([['mock','mock (placeholder)'],['pollinations','pollinations (online)'],['api','api']]));
  const sw=h('input',{placeholder:'Width',inputMode:'numeric',style:'max-width:100px'});
  const sh=h('input',{placeholder:'Height',inputMode:'numeric',style:'max-width:100px'});
  const flt=h('select',{},...opt(['grayscale','invert','sepia','blur_mock','contrast'].map(x=>[x,x])));
  const ep=h('input',{placeholder:'Edit instruction...',dir:'auto'});
  const tags=h('input',{placeholder:'Tags, e.g. tag=cat mood=happy (optional)',dir:'auto'});
  const mq=h('input',{placeholder:'Search image memory...',dir:'auto'});
  const mlist=h('div');
  const loadM=()=>{
    mlist.innerHTML='';
    rows(cmd('/mmem list'),/^- (mm-\d+) \[(\w+)\] (.*)$/).forEach(m=>mlist.append(h('div',{className:'card2'},
      h('span',{className:'tag',textContent:m[2]}),h('span',{className:'txt',dir:'auto',textContent:m[3]}),
      h('button',{textContent:'Delete',onclick:()=>ask('Delete this memory?',()=>{cmd('/mmem delete '+m[1]);loadM()})}))));
  };
  const ttsBox=h('input',{type:'checkbox',checked:ttsGet('on','1')==='1',onchange:e=>ttsSet('on',e.target.checked?'1':'0')});
  const ttsIn=(k,ph)=>h('input',{value:ttsGet(k,TTS_DEF[k]),placeholder:ph,style:'flex:1;min-width:0;padding:6px 10px;border:1px solid var(--line);border-radius:10px;background:var(--card)',onchange:e=>ttsSet(k,e.target.value.trim()||TTS_DEF[k])});
  const ttsVoice=h('select',{onchange:e=>ttsSet('voice',e.target.value)},...['Kore','Aoede','Leda','Zephyr','Puck','Charon','Fenrir','Orus','Callirrhoe','Autonoe','Achernar','Sulafat'].map(v=>h('option',{value:v,textContent:v,selected:v===ttsGet('voice',TTS_DEF.voice)})));
  const sttBox=h('input',{type:'checkbox',checked:sttGet('on','1')==='1',onchange:e=>{sttSet('on',e.target.checked?'1':'0');WSTT.bad=false}});
  const sttModel=h('input',{value:sttGet('model',STT_DEF.model),style:'flex:1;min-width:0;padding:6px 10px;border:1px solid var(--line);border-radius:10px;background:var(--card)',onchange:e=>sttSet('model',e.target.value.trim()||STT_DEF.model)});
  const ttsTest=h('button',{textContent:'Test natural voice',onclick:()=>speakText('Hello! This is my natural voice. سلام، من اینجا هستم تا باهات حرف بزنم.')});
  const spk=h('input',{type:'checkbox',checked:localStorage.getItem('ophis_speak')==='1',onchange:e=>{try{localStorage.setItem('ophis_speak',e.target.checked?'1':'0')}catch(x){}if(!e.target.checked)stopSpeech()}});
  const SR=pickSR();
  const mic=h('button',{textContent:'Dictate a message',onclick:()=>{
    if(!SR){alert('Speech recognition is not available in this browser. Try Chrome.');return}
    const r=new SR();r.lang=voiceLangIn();r.interimResults=false;
    r.onresult=e=>{$('in').value=e.results[0][0].transcript;show('chat');$('in').focus()};
    r.onerror=e=>{out.textContent='Dictation error: '+e.error};
    out.textContent='Listening...';r.start();
  }});
  const ipc=h('input',{placeholder:'Message to queue...',dir:'auto'});
  const hb=h('input',{placeholder:'Count 1-100',inputMode:'numeric',style:'max-width:120px'});
  const ses=h('input',{placeholder:'Session id',dir:'auto',style:'max-width:200px'});
  const say=h('input',{placeholder:'Simulated speech to process...',dir:'auto'});
  w.append(h('h2',{textContent:'Multimodal'}),out,pv,
    ...grp('Image generation',run('Status','/image')),
    row(gp,h('button',{className:'pri',textContent:'Generate',onclick:()=>{if(gp.value.trim())fin(cmd('/image generate '+gp.value.trim()))}})),
    row(be,h('button',{textContent:'Set backend',onclick:()=>fin(cmd('/image backend '+be.value))}),sw,sh,h('button',{textContent:'Set size',onclick:()=>{const a=en(sw.value.trim()),b=en(sh.value.trim());if(/^\d+$/.test(a)&&/^\d+$/.test(b))fin(cmd('/image size '+a+' '+b))}})),
    h('div',{className:'dim',style:'margin-top:6px;font-size:13px',textContent:'The mock backend only makes placeholder files. The pollinations backend needs internet and is untested.'}),
    ...grp('Image editing',run('Status','/edit')),
    row(fsel,h('button',{textContent:'Load',onclick:()=>{if(fsel.value){fin(cmd('/edit load '+fsel.value));showPv('generated_images/'+fsel.value)}}})),
    row(flt,h('button',{textContent:'Apply filter',onclick:()=>fin(cmd('/edit filter '+flt.value))})),
    row(ep,h('button',{textContent:'Apply edit',onclick:()=>{if(ep.value.trim())fin(cmd('/edit prompt '+ep.value.trim()))}})),
    ...grp('Image memory',run('Status','/mm'),h('button',{textContent:'Refresh list',onclick:loadM})),
    row(tags,h('button',{className:'pri',textContent:'Save selected image',onclick:()=>{if(fsel.value){fin(cmd('/mmem add image generated_images/'+fsel.value+(tags.value.trim()?' '+tags.value.trim():'')));loadM()}}})),
    row(mq,h('button',{textContent:'Search',onclick:()=>{if(mq.value.trim())fin(cmd('/mmem search '+mq.value.trim()))}})),mlist,
    ...grp('Voice (browser)',mic),
    h('label',{className:'row',style:'margin-top:8px;align-items:center;gap:8px'},spk,'Read replies aloud with the browser voice'),
    h('label',{className:'row',style:'margin-top:8px;align-items:center;gap:8px'},ttsBox,'Use natural Gemini voice (falls back to browser voice)'),
    h('div',{className:'row',style:'margin-top:8px;gap:8px'},ttsIn('model','TTS model'),ttsVoice),
    h('div',{className:'row',style:'margin-top:8px;gap:8px'},ttsIn('base','API base URL'),ttsTest),
    h('label',{className:'row',style:'margin-top:8px;align-items:center;gap:8px'},sttBox,'Use Whisper for speech input (falls back to browser recognition)'),
    h('div',{className:'row',style:'margin-top:8px;gap:8px'},sttModel),
    ...grp('Voice engine',run('Status','/voice'),run('Output on','/voice on'),run('Output off','/voice off'),run('Test','/voice test'),run('Speed 0.75','/voice speed 0.75'),run('Speed 1.0','/voice speed 1.0'),run('Speed 1.5','/voice speed 1.5')),
    ...grp('Speech input and voice flow',run('Input status','/stt'),run('Input on','/stt on'),run('Input off','/stt off'),run('Flow status','/vflow'),run('Wake on','/vflow wake on'),run('Wake off','/vflow wake off'),run('Push-to-talk','/vflow mode ptt'),run('Continuous','/vflow mode continuous'),run('Flow test','/vflow test')),
    row(say,h('button',{textContent:'Process as speech',onclick:()=>{if(say.value.trim())fin(cmd('/vflow process '+say.value.trim()))}})),
    ...grp('Fusion',run('Status','/fusion'),run('Test','/fusion test')),
    row(ses,h('button',{textContent:'Synthesize session',onclick:()=>{if(ses.value.trim())fin(cmd('/fusion synthesize '+ses.value.trim()))}})),
    ...grp('Runtime',run('Status','/runtime'),run('Snapshot','/runtime snapshot'),sure('Recover','/runtime recover','Recover from the last snapshot?'),run('Manual tick','/runtime daemon tick'),run('Read IPC','/runtime ipc read'),sure('Clear IPC','/runtime ipc clear','Clear all queued IPC messages?')),
    row(hb,h('button',{textContent:'Run heartbeats',onclick:()=>{const n=en(hb.value.trim());if(/^\d+$/.test(n))fin(cmd('/runtime heartbeat '+n))}})),
    row(ipc,h('button',{textContent:'Queue IPC message',onclick:()=>{if(ipc.value.trim())fin(cmd('/runtime ipc send '+ipc.value.trim()))}})),
    h('div',{className:'dim',style:'margin-top:6px;font-size:13px',textContent:'The background daemon (start/stop) needs threads, which browsers do not allow, so only manual ticks are available.'}),
    ...grp('Deployment',run('Status','/deploy'),run('Manifest','/deploy manifest'),run('Audit','/deploy audit')));
  loadM();
}

// ===== Create image (from the + menu) =====
var IMG=null;   // var: drawMsgs may read it before this line runs
function imgDataUrl(path){
  try{
    const d=BOT.fs.readFile('/home/pyodide/'+path);
    const png=d[0]===0x89&&d[1]===0x50,jpg=d[0]===0xff&&d[1]===0xd8,gif=d[0]===0x47&&d[1]===0x49,web=d[0]===0x52&&d[1]===0x49;
    if(!(png||jpg||gif||web)||d.length>900000)return null;
    let bin='';for(let i=0;i<d.length;i+=8192)bin+=String.fromCharCode.apply(null,d.subarray(i,i+8192));
    return 'data:'+(png?'image/png':jpg?'image/jpeg':gif?'image/gif':'image/webp')+';base64,'+btoa(bin);
  }catch(e){return null}
}
function showImgChip(){
  const active=!!IMG;
  $('imgchip').hidden=true;
  $('imgchip').innerHTML='';
  $('in').placeholder=active?'Describe the image you want...':'Message Ophis...';
  $('imgmode').classList.toggle('on',active);
  document.querySelector('.box').classList.toggle('image-mode',active);
  $('imgmode').setAttribute('aria-pressed',active?'true':'false');
}
function startImg(){
  const get=(k,d)=>{try{return localStorage.getItem('ophis_img_'+k)||d}catch(e){return d}};
  IMG={backend:get('backend','gpt'),size:get('size','auto'),quality:get('quality','high'),enhance:get('enhance','on')};
  showImgChip();
  $('in').focus();
}
function stopImg(){IMG=null;showImgChip()}
$('imgmode').onclick=()=>{if(!IMG)startImg();show('images')};

// ===== GPT Image 2 =====
const IMG_API='https://api.gapgpt.ir/v1';   // change this if your key is from another provider
const IMG_MODEL='gpt-image-2';
const ENHANCER=`You turn a user's image request (often in Persian) into one precise English prompt for an image model.
Rules:
- Keep every subject, count, color, position, style and constraint the user gave. Never drop or contradict one.
- Fill only what is missing: composition, framing, lighting, materials, background, mood, level of detail.
- If no style is given, choose the one that fits the request best (photo, illustration, 3D, logo, poster).
- Text that must appear in the image stays in its original language and spelling, inside quotes. Add no other text.
- Keep cultural details accurate (for example Iranian clothing or architecture when asked).
Reply with the prompt only.`;
async function apiPost(path,body,ms){
  const isImg=path==='/images/generations';
  const ctl=new AbortController(),t=setTimeout(()=>ctl.abort(),ms);
  const call=async(url,opt)=>{
    const r=await fetch(url,Object.assign({signal:ctl.signal},opt));
    if(r.status===202)return {pending:true};
    const j=await r.json().catch(()=>({}));
    if(r.status===429)throw new Error('Limit reached for now. Please try again later.');
    if(!r.ok)throw new Error('HTTP '+r.status+': '+((j.error&&j.error.message)||(typeof j.detail==='string'&&j.detail)||r.statusText||'the server did not answer'));
    return j;
  };
  try{
    if(!isImg){
      return await call('/api/image-prompt',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({text:body.messages[body.messages.length-1].content})});
    }
    const st=await call('/api/image',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({prompt:body.prompt,size:body.size,quality:body.quality})});
    for(;;){
      await new Promise(r=>setTimeout(r,3000));
      const j=await call('/api/image/'+encodeURIComponent(st.id),{});
      if(!j.pending)return j;
    }
  }catch(e){
    if(e.name==='AbortError')throw new Error('The request timed out.');
    throw e;
  }finally{clearTimeout(t)}
}
async function gptImage(text,o){
  let prompt=text,note='';
  if(o.enhance==='on'){
    try{
      const j=await apiPost('/chat/completions',{model:'gpt-6-luna',messages:[{role:'system',content:ENHANCER},{role:'user',content:text}]},60000);
      prompt=j.choices[0].message.content.trim()||text;
    }catch(e){note='\n(The prompt could not be improved, so your own text was used.)'}
  }
  const j=await apiPost('/images/generations',{model:IMG_MODEL,prompt,n:1,size:o.size,quality:o.quality,output_format:'png'},300000);
  const d=j.data&&j.data[0];
  let url=d&&d.b64_json?'data:image/png;base64,'+d.b64_json:'';
  if(!url&&d&&d.url)url=d.url;
  if(!url)throw new Error('The server returned no image.');
  let keep=url,path='';
  try{
    const blob=await(await fetch(url)).blob();
    const bmp=await createImageBitmap(blob),k=Math.min(1,1024/Math.max(bmp.width,bmp.height));
    const cv=document.createElement('canvas');cv.width=Math.round(bmp.width*k);cv.height=Math.round(bmp.height*k);
    cv.getContext('2d').drawImage(bmp,0,0,cv.width,cv.height);
    keep=cv.toDataURL('image/jpeg',.85);
    const name='generated_images/gpt_'+Date.now()+'.png';
    BOT.fs.mkdirTree('/home/pyodide/generated_images');
    BOT.fs.writeFile('/home/pyodide/'+name,new Uint8Array(await blob.arrayBuffer()));
    path=name;
  }catch(e){}
  return {role:'assistant',content:'Here is your image.'+note+(prompt!==text?'\n\nPrompt used: '+prompt:''),img:url,keep,path,prompt:text};
}
async function sendImage(){
  const t=$('in').value.trim();if(!t||busy)return;
  if(!READY){alert('The Python engine is not ready yet. Please wait a few seconds.');return}
  if(!chat())newChat();
  const c=chat();c.msgs.push({role:'user',content:t,isimg:true});
  if(c.msgs.length===1)c.title=t.slice(0,40);
  $('in').value='';fit();draw();busy=true;
  const w=$('wrap'),p=h('div',{className:'m assistant'});p.innerHTML='<span class="spin">'+RING+'</span>';w.append(p);$('msgs').scrollTop=$('msgs').scrollHeight;
  let m;
  try{
    await new Promise(r=>setTimeout(r,60));
    const o={...IMG};
    if(o.backend==='gpt')m=await gptImage(t,o);
    else{
    cmd('/image backend '+o.backend);
    const r=cmd('/image generate '+t);
    const f=r.match(/Saved To: (\S+)/);
    if(!f)throw new Error(r.replace(/^\[ImageGen Error\]\s*/,''));
    const url=imgDataUrl(f[1]);
    m={role:'assistant',content:url?'Here is your image.':'The mock backend only makes a placeholder file, not a real picture. Choose "Online" for a real image.',img:url,path:f[1],prompt:t};
    }
  }catch(e){m={role:'assistant',content:'Error: '+e.message+'\nCheck your internet connection, API key and credit.',err:true}}
  c.msgs.push(m);
  // keep only the 3 newest pictures in saved chats so storage never fills up
  const all=[];S.chats.forEach(ch=>ch.msgs.forEach(x=>{if(x.img)all.push(x)}));
  all.slice(0,-3).forEach(x=>{x.img=null;x.content='(image removed to save space)'});
  busy=false;save();draw();
  if(document.getElementById('panel').classList.contains('image-studio'))show('images');
}
// ===== Voice buttons next to the message box =====
// ===== Voice conversation (browser speech for now; swap vmListen/speakThen for real models later) =====
let VM=null;
// ===== Voice conversation: configurable browser speech (local-file friendly) =====
const VOICE_LANGS={'fa-IR':'Persian','en-US':'English','ja-JP':'Japanese'};
const voiceLangIn=()=>{try{return localStorage.getItem('ophis_voice_in')||'en-US'}catch(e){return 'en-US'}};
const voiceLangOut=()=>{try{return localStorage.getItem('ophis_voice_out')||'en-US'}catch(e){return 'en-US'}};
function voiceLangInit(){
  const a=$('vlang-in'),b=$('vlang-out');
  if(a)a.value=voiceLangIn();
  if(b)b.value=voiceLangOut();
  if(a)a.onchange=()=>{try{localStorage.setItem('ophis_voice_in',a.value)}catch(e){}};
  if(b)b.onchange=()=>{try{localStorage.setItem('ophis_voice_out',b.value)}catch(e){}};
}
voiceLangInit();
let vmRestartTimer=null;
const vmStatus=t=>{$('vstat').textContent=t};
const vmState=st=>{$('orb').className=st;if(VM)VM.state=st};
function matchingSpeechVoice(lang){
  if(!window.speechSynthesis)return null;
  const voices=speechSynthesis.getVoices()||[];
  const exact=voices.find(v=>(v.lang||'').toLowerCase()===lang.toLowerCase());
  if(exact)return exact;
  const prefix=lang.split('-')[0].toLowerCase();
  return voices.find(v=>(v.lang||'').toLowerCase().startsWith(prefix))||null;
}
function speakThen(text,done){speakText(text,done)}
function vmScheduleListen(delay=450){
  if(!VM||VM.muted||VM.stopped)return;
  clearTimeout(vmRestartTimer);
  vmRestartTimer=setTimeout(()=>{if(VM&&!VM.rec&&!VM.muted&&!VM.stopped)vmListen()},delay);
}
function vmListen(){
  if(!VM||VM.muted||VM.stopped||VM.rec)return;
  const SR=pickSR();
  if(!SR){vmStatus('Speech recognition is unavailable in this Chrome setup. Use the text box or check browser microphone permissions.');return}
  vmState('listening');vmStatus('Listening…');
  const r=new SR();r.lang=voiceLangIn();r.interimResults=true;r.continuous=false;
  let transcript='',gotFinal=false,lastError='';
  r.onresult=e=>{
    transcript='';
    for(let i=e.resultIndex;i<e.results.length;i++){
      transcript+=e.results[i][0].transcript;
      if(e.results[i].isFinal)gotFinal=true;
    }
    vmStatus(transcript||'Listening…');
  };
  r.onerror=e=>{
    lastError=e.error||'unknown';
    if(lastError==='not-allowed'||lastError==='service-not-allowed'){
      VM.stopped=true;vmStatus('Microphone permission is blocked. Allow microphone access for this page, then reopen voice mode.');
    }else if(lastError==='network'){
      vmStatus('Speech recognition needs a working network connection. Check your connection and try again.');
    }else if(lastError!=='no-speech'&&lastError!=='aborted'){
      vmStatus('Speech input error: '+lastError);
    }
  };
  r.onend=()=>{
    if(!VM||VM.rec!==r)return;
    VM.rec=null;
    if(VM.stopped||VM.muted)return;
    if(gotFinal&&transcript.trim()){vmAsk(transcript.trim());return}
    if(lastError==='network'){if(WSTT.bad&&!VM.fellBack){VM.fellBack=true;vmStatus('Switching to browser speech recognition…');vmScheduleListen(300)}return}
    if(lastError==='not-allowed'||lastError==='service-not-allowed')return;
    vmScheduleListen(lastError==='no-speech'?650:400);
  };
  VM.rec=r;
  try{r.start()}catch(e){VM.rec=null;vmStatus('Could not start speech recognition. Try reopening voice mode.')}
}
async function vmAsk(text){
  if(!VM)return;
  clearTimeout(vmRestartTimer);
  vmState('thinking');vmStatus('Thinking…');
  IMG=null;showImgChip();
  $('in').value=text;fit();
  await send();
  if(!VM)return;
  const c=chat(),m=c&&c.msgs[c.msgs.length-1];
  if(m&&m.role==='assistant'&&!m.err&&m.content){
    vmState('speaking');vmStatus('Speaking… tap the circle to interrupt');
    speakThen(m.content,()=>{if(VM&&VM.state==='speaking')vmListen()});
  }else{
    vmStatus(m&&m.err?'Something went wrong. You can try speaking again.':'');
    vmScheduleListen(500);
  }
}
function vmOpen(){
  if(REC)REC.stop();
  if(!READY){alert('The Python engine is not ready yet. Please wait a few seconds.');return}
  voiceLangInit();
  VM={muted:false,stopped:false,rec:null,state:''};
  $('vmute').setAttribute('aria-pressed','false');
  $('voice').classList.add('open');
  vmListen();
}
function vmClose(){
  const v=VM;VM=null;clearTimeout(vmRestartTimer);
  if(v&&v.rec){try{v.rec.abort()}catch(e){}}
  try{stopSpeech()}catch(e){}
  $('voice').classList.remove('open');
}
$('vm').onclick=vmOpen;
$('vclose').onclick=vmClose;
$('vend').onclick=vmClose;
$('orb').onclick=()=>{
  if(!VM)return;
  if(VM.state==='speaking'){
    try{stopSpeech()}catch(e){}
    vmListen();
  }
};
$('vmute').onclick=()=>{
  if(!VM)return;
  VM.muted=!VM.muted;$('vmute').setAttribute('aria-pressed',VM.muted?'true':'false');
  if(VM.muted){
    clearTimeout(vmRestartTimer);
    if(VM.rec){try{VM.rec.abort()}catch(e){}VM.rec=null}
    vmStatus('Microphone muted');$('orb').className='';
  }else{
    VM.stopped=false;vmListen();
  }
};
let REC=null;
$('mic').onclick=()=>{
  const SR=pickSR();
  if(!SR){alert('Speech recognition is not available in this browser. Try Chrome.');return}
  if(REC){REC.stop();return}
  const r=new SR();r.lang=voiceLangIn();r.interimResults=true;r.continuous=false;
  const base=$('in').value?$('in').value.trim()+' ':'';
  r.onresult=e=>{let t='';for(const x of e.results)t+=x[0].transcript;$('in').value=base+t;fit()};
  r.onerror=e=>{if(e.error==='not-allowed'||e.error==='service-not-allowed')alert('Allow microphone access for this page in Chrome.')};
  r.onend=()=>{REC=null;$('mic').classList.remove('on');fit()};
  REC=r;$('mic').classList.add('on');try{r.start()}catch(e){REC=null;$('mic').classList.remove('on')}
};
ready();
function vAuto(w){
  const out=h('pre',{className:'out',dir:'auto'});
  const run=(label,c)=>h('button',{textContent:label,onclick:()=>{out.textContent=cmd(c)}});
  const sure=(label,c,msg)=>h('button',{textContent:label,onclick:()=>ask(msg,()=>{out.textContent=cmd(c)})});
  const row=(...b)=>h('div',{className:'row',style:'margin-top:8px'},...b);
  const grp=(title,...b)=>[h('h2',{textContent:title}),h('div',{className:'row'},...b)];
  const inp=(ph,st)=>h('input',{placeholder:ph,dir:'auto',style:st||''});
  const go=(label,fn,pri)=>h('button',{className:pri?'pri':'',textContent:label,onclick:fn});
  const opt=a=>a.map(o=>h('option',{value:o,textContent:o}));
  const ask=(label,msg,pre,conf)=>h('button',{textContent:label,onclick:()=>{const v=prompt(msg);if(!v||!v.trim())return;if(conf&&!confirm(conf))return;out.textContent=cmd(pre+' '+v.trim())}});
  // --- web search (local sample corpus)
  const wq=inp('Search the built-in knowledge corpus...');
  // --- research
  const rn=inp('Collection name (one word)',' max-width:200px'),rd=inp('Short description');
  const rlist=h('div'),rsel=h('select',{}),rq=inp('Query to search inside the selected collection');
  const loadR=()=>{
    rlist.innerHTML='';rsel.innerHTML='';
    rows(cmd('/research list'),/^- (.+?) \((\d+) sources?\)$/).forEach(m=>{
      rsel.append(h('option',{value:m[1],textContent:m[1]}));
      rlist.append(h('div',{className:'card2'},h('span',{className:'txt',dir:'auto',textContent:m[1]+' · '+m[2]+' sources'}),
        h('button',{textContent:'Brief',onclick:()=>{out.textContent=cmd('/research brief '+m[1]+' 5')}}),
        h('button',{textContent:'Delete',onclick:()=>ask('Delete this collection?',()=>{cmd('/research delete '+m[1]);loadR()})})));
    });
  };
  // --- phone automation (simulated)
  const pa=inp('App name, e.g. Notes');
  // --- workflows
  const wl=h('div');
  const loadW=()=>{
    wl.innerHTML='';
    rows(cmd('/wflow templates'),/^- (\w+): (.*)$/).forEach(m=>wl.append(h('div',{className:'card2'},
      h('span',{className:'txt',dir:'auto',textContent:m[2]}),
      h('button',{textContent:'Preview',onclick:()=>{out.textContent=cmd('/wflow plan '+m[1])}}),
      h('button',{textContent:'Run',onclick:()=>{if(confirm('Run this workflow? ('+m[2]+')'))out.textContent=cmd('/wflow run '+m[1]+' confirmed=true')}}))));
  };
  // --- routines
  const rtN=inp('Name (one word)','max-width:150px');
  const rtT=h('select',{},...opt(['reminder','daily','weekly']));
  const rtS=inp('Time, e.g. 08:00 or mon@09:00','max-width:200px');
  const rtP=inp('Note text');
  const rtl=h('div');
  const loadRt=()=>{
    rtl.innerHTML='';
    rows(cmd('/routine list'),/^- \[(rt_\w+)\] (.+?) \((\w+) @ ([^)]*)\) -> (.*?) \[(\w+)\]$/).forEach(m=>{
      const act=m[6]==='ACTIVE';
      rtl.append(h('div',{className:'card2'},
        h('span',{className:'tag',textContent:m[3]+' '+m[4]}),
        h('span',{className:'txt',dir:'auto',textContent:m[2]+' → '+m[5]+(act?'':' (paused)')}),
        h('button',{textContent:act?'Pause':'Resume',onclick:()=>{cmd('/routine '+(act?'pause ':'resume ')+m[1]);loadRt()}}),
        h('button',{textContent:'Run now',onclick:()=>{out.textContent=cmd('/routine trigger '+m[1])}})));
    });
  };
  // --- decisions / orchestrator
  const pm=h('select',{},...opt(['READ_ONLY','AUTOMATION_LOW','AUTOMATION_HIGH','ADMIN','ROOT_ELEVATED']));
  const ttl=inp('Seconds (optional)','max-width:150px');
  const di=inp('Describe an intent, e.g. open the notes');
  const mmT=h('select',{},...opt(['text','voice','vision'])),mmP=inp('Payload');
  w.append(h('h2',{textContent:'Automation'}),out,
    ...grp('Tool safety',run('Status','/toolsafe status'),run('Logs','/toolsafe logs 10'),run('Allowlist mode','/toolsafe mode allowlist'),run('Denylist mode','/toolsafe mode denylist'),sure('Clear logs','/toolsafe clear','Clear the tool audit log?'),run('Self-test','/toolsafe test')),
    ...grp('Web search (built-in sample corpus, not the internet)',run('Status','/websearch status'),run('History','/websearch history'),sure('Clear history','/websearch clear','Clear search history and cache?'),run('Self-test','/websearch test')),
    row(wq,go('Search',()=>{if(wq.value.trim())out.textContent=cmd('/websearch query '+wq.value.trim())},true)),
    ...grp('Research',run('Status','/research status'),run('Self-test','/research test')),
    row(rn,rd,go('Create collection',()=>{if(rn.value.trim()){out.textContent=cmd('/research create '+rn.value.trim().split(/\s+/)[0]+' '+rd.value.trim());rn.value='';rd.value='';loadR()}},true)),
    rlist,row(rsel,rq,go('Search',()=>{if(rsel.value&&rq.value.trim())out.textContent=cmd('/research search '+rsel.value+' '+rq.value.trim())})),
    ...grp('Phone automation (simulated, nothing real is controlled)',run('Status','/phone status'),run('History','/phone history'),run('Screenshot','/phone screenshot'),run('Self-test','/phone test'),ask('Block a task type','Task type to block (for example open_app):','/phone block'),ask('Unblock a task type','Task type to unblock:','/phone unblock')),
    row(pa,go('Open app',()=>{if(pa.value.trim())out.textContent=cmd('/phone open '+pa.value.trim())})),
    ...grp('Workflows',run('Status','/wflow status'),run('Logs','/wflow logs'),run('Self-test','/wflow test')),wl,
    ...grp('Routines',run('Status','/routine status'),run('Tick now','/routine tick'),run('Logs','/routine logs'),run('Self-test','/routine test')),
    row(rtN,rtT,rtS,rtP,go('Add routine',()=>{if(rtN.value.trim()&&rtS.value.trim()&&rtP.value.trim()){out.textContent=cmd('/routine add '+rtN.value.trim().split(/\s+/)[0]+' '+rtT.value+' '+rtS.value.trim()+' note '+rtP.value.trim());rtN.value='';rtP.value='';loadRt()}},true)),rtl,
    ...grp('Security',run('Status','/sec status'),run('Audit log','/sec audit'),run('Self-test','/sec test'),sure('Emergency lockdown','/sec lockdown','Revoke ALL permissions now?')),
    row(pm,ttl,go('Grant',()=>{const t=en(ttl.value.trim());if(pm.value==='ROOT_ELEVATED'||pm.value==='ADMIN'){if(!confirm('Grant '+pm.value+'?'))return}out.textContent=cmd('/sec grant '+pm.value+(/^\d+$/.test(t)?' '+t:''))},true),go('Revoke',()=>{out.textContent=cmd('/sec revoke '+pm.value)})),
    ...grp('Reliability and performance',run('Reliability','/reliability status'),run('Performance','/perf status')),
    ...grp('Autonomous decisions',run('Status','/decide status'),run('Telemetry','/decide telemetry'),run('Behavior evaluation','/decide evaluate'),run('Self-test','/decide test')),
    row(di,go('Plan',()=>{if(di.value.trim())out.textContent=cmd('/decide plan '+di.value.trim())})),
    ...grp('Master orchestrator',run('Status','/ophis status'),run('Diagnostics','/ophis diag'),run('Manifest','/ophis manifest'),run('Self-test','/ophis test')),
    row(mmT,mmP,go('Send multimodal request',()=>{if(mmP.value.trim())out.textContent=cmd('/ophis multimodal '+mmT.value+' '+mmP.value.trim())})));
  loadR();loadW();loadRt();
}
document.addEventListener('click',e=>{
  const i=e.target.closest&&e.target.closest('.genimg');
  if(i){const lb=$('lightbox');lb.querySelector('img').src=i.src;lb.classList.add('open')}
  else if(e.target.closest&&e.target.closest('#lightbox'))$('lightbox').classList.remove('open');
});
document.addEventListener('keydown',e=>{if(e.key==='Escape')$('lightbox').classList.remove('open')});
[['chat','Home','<path d="M12 3.2 3.5 10.4V20a1 1 0 0 0 1 1H9v-6h6v6h4.5a1 1 0 0 0 1-1v-9.6z"/>',()=>{$('new').click()}],['img','Images','<rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="1.5"/><path d="m4 18 5-5 4 4 3-3 4 4"/>',()=>{$('side').classList.remove('open');if(!(typeof IMG!=='undefined'&&IMG))startImg();show('images')}],['feat','More features','<circle cx="7" cy="7" r="3"/><circle cx="17" cy="7" r="3"/><circle cx="7" cy="17" r="3"/><circle cx="17" cy="17" r="3"/>',()=>show('feat')]].forEach(([k,n,d,fn])=>{
  const b=h('button',{type:'button',onclick:fn});b.dataset.v=k;
  b.innerHTML='<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+d+'</svg><span></span>';
  b.lastChild.textContent=n;$('nav').append(b)});
const _newOld=$('new').onclick;$('new').onclick=()=>{show('chat');_newOld()};
document.querySelector('#nav button').classList.add('on');
document.querySelector('main').addEventListener('click',e=>{if(!e.target.closest('#menu'))$('side').classList.remove('open')});
if(!S.chats.length)newChat();else{if(!chat())S.cur=S.chats[0].id;draw()}
</script>
<script>
(()=>{
const D={"My account": "マイアカウント", "New chat": "新しいチャット", "Chat": "チャット", "Notes": "メモ", "Goals": "目標", "Tasks": "タスク", "Plans": "プラン", "Settings": "設定", "More": "その他", "Advanced": "詳細設定", "Account": "アカウント", "App": "アプリ", "API key": "APIキー", "Personalization": "パーソナライズ", "Language": "言語", "Message Ophis...": "Ophisにメッセージ...", "Search chats and messages": "チャットとメッセージを検索", "What can I help with?": "何をお手伝いしましょうか？", "Add a note": "メモを追加", "New task": "新しいタスク", "Set a goal": "目標を設定", "Camera": "カメラ", "Photos": "写真", "Files": "ファイル", "Cancel": "キャンセル", "Send": "送信", "Copy": "コピー", "Edit": "編集", "Delete": "削除", "Add": "追加", "Save": "保存", "Saved ✓": "保存しました ✓", "Nickname": "ニックネーム", "Speaking style": "話し方", "Calm": "穏やか", "Warm": "温かい", "Direct": "率直", "Formal": "丁寧", "Playful": "遊び心", "Mood": "雰囲気", "Choose": "選択", "Soft": "やわらかい", "Serious": "真面目", "Reflective": "内省的", "Curious": "好奇心", "Response length": "返答の長さ", "Short": "短い", "Normal": "普通", "Detailed": "詳しい", "New note...": "新しいメモ...", "Search notes...": "メモを検索...", "No notes yet.": "メモはまだありません。", "New goal...": "新しい目標...", "No goals yet.": "目標はまだありません。", "New task...": "新しいタスク...", "No tasks yet.": "タスクはまだありません。", "New plan...": "新しいプラン...", "No plans.": "プランはありません。", "Reports": "レポート", "Backup": "バックアップ", "Maintenance": "メンテナンス", "Delete this chat?": "このチャットを削除しますか？", "Enter your API key:": "APIキーを入力してください：", "Nothing found": "見つかりません", "Loading the Python engine (the first time takes a few seconds)...": "Pythonエンジンを読み込み中...", "Active": "有効", "Add photos, files and more": "写真やファイルなどを追加", "Add step": "ステップを追加", "All": "すべて", "Allow microphone access for this page in Chrome.": "Chromeでこのページのマイクを許可してください。", "Apply edit": "編集を適用", "Apply filter": "フィルターを適用", "Archived": "アーカイブ済み", "Auto size": "自動サイズ", "Automation": "自動化", "Back": "戻る", "Brief": "概要", "Bulk delete": "一括削除", "Choose a passcode:": "パスコードを選択してください：", "Copied": "コピーしました", "Could not read this file.": "このファイルを読み込めませんでした。", "Count 1-100": "件数 1〜100", "Create backup": "バックアップを作成", "Delete all notes": "すべてのメモを削除", "Delete all notes in this category?": "このカテゴリのメモをすべて削除しますか？", "Delete this category": "このカテゴリを削除", "Delete this collection?": "このコレクションを削除しますか？", "Delete this memory?": "この記憶を削除しますか？", "Delete this?": "削除しますか？", "Describe a task to preview a tool plan...": "ツール計画をプレビューするタスクを入力...", "Describe the image to generate...": "生成する画像を説明...", "Details": "詳細", "Dictate a message": "音声入力", "Done": "完了", "Download": "ダウンロード", "Download export": "エクスポートをダウンロード", "Draft": "下書き", "Edit instruction...": "指示を編集...", "Edit note:": "メモを編集：", "End voice conversation": "音声会話を終了", "Exact prompt": "正確なプロンプト", "Find related items": "関連項目を検索", "Generate": "生成", "Height": "高さ", "High quality": "高品質", "Image": "画像", "Image preview": "画像プレビュー", "Import file": "ファイルを読み込む", "Improve prompt": "プロンプトを改善", "List sessions": "セッション一覧", "Listening...": "聞いています...", "Load": "読み込む", "Lock style": "スタイルを固定", "Medium": "中", "Menu": "メニュー", "Message to queue...": "キューに入れるメッセージ...", "Multimodal": "マルチモーダル", "Mute microphone": "マイクをミュート", "New step...": "新しいステップ...", "No chats found": "チャットが見つかりません", "No goal": "目標なし", "No images yet": "画像はまだありません", "Only images and text files are supported.": "画像とテキストファイルのみ対応しています。", "Open": "開く", "Paused": "一時停止", "Pin": "ピン留め", "Pinned reminders": "ピン留めしたリマインダー", "Plan report": "プランレポート", "Preview": "プレビュー", "Preview tool plan": "ツール計画をプレビュー", "Priority": "優先度", "Process as speech": "音声として処理", "Refresh list": "一覧を更新", "Restore": "復元", "Restore your data from this backup?": "このバックアップからデータを復元しますか？", "Run": "実行", "Run heartbeats": "ハートビートを実行", "Run now": "今すぐ実行", "Save selected image": "選択した画像を保存", "Save to image memory": "画像メモリに保存", "Saved": "保存しました", "Search": "検索", "Search by #tag or keyword...": "#タグまたはキーワードで検索...", "Search goals...": "目標を検索...", "Search image memory...": "画像メモリを検索...", "Search saved summaries...": "保存した要約を検索...", "Search tags": "タグを検索", "Search tasks...": "タスクを検索...", "Send rating": "評価を送信", "Session id": "セッションID", "Set backend": "バックエンドを設定", "Set size": "サイズを設定", "Set uncertainty threshold": "不確実性のしきい値を設定", "Set up passcode": "パスコードを設定", "Something Ophis should always keep in mind...": "Ophisが常に覚えておくこと...", "Speech recognition is not available in this browser. Try Chrome.": "このブラウザでは音声認識を使えません。Chromeをお試しください。", "Speech recognition language": "音声認識の言語", "Spoken reply language": "読み上げ返答の言語", "Start voice conversation": "音声会話を開始", "Synthesize session": "セッションを統合", "Take photo": "写真を撮る", "Tap to interrupt": "タップして中断", "Test natural voice": "自然な音声をテスト", "The Python engine is not ready yet. Please wait a few seconds.": "Pythonエンジンの準備ができていません。数秒お待ちください。", "The attachment is no longer available. Please add it again in a new message.": "添付ファイルは利用できません。新しいメッセージでもう一度追加してください。", "The camera is blocked here. Open this file in Chrome and allow camera access.": "ここではカメラがブロックされています。Chromeでこのファイルを開き、カメラを許可してください。", "This file is long, so only the first 20,000 characters will be sent.": "ファイルが長いため、最初の20,000文字のみ送信されます。", "To delete all notes, type: delete": "すべてのメモを削除するには「delete」と入力してください", "Topic to find related items...": "関連項目を探すトピック...", "Unpin": "ピン留めを解除", "Voice conversation": "音声会話", "Voice language settings": "音声言語の設定", "Width": "幅", "API base URL": "APIベースURL", "Add routine": "ルーティンを追加", "Add user": "ユーザーを追加", "Allowlist mode": "許可リストモード", "App name, e.g. Notes": "アプリ名（例：メモ）", "Audit": "監査", "Audit log": "監査ログ", "Authorization": "認可", "Auto-summary off": "自動要約オフ", "Auto-summary on": "自動要約オン", "Autonomous decisions": "自律的な判断", "Bad": "悪い", "Bad response": "良くない回答", "Be silent": "静かにする", "Behavior evaluation": "行動評価", "Block a task type": "タスクの種類をブロック", "Cancel running": "実行中をキャンセル", "Chat and sessions": "チャットとセッション", "Check conflicts": "矛盾をチェック", "Check for repetition": "繰り返しをチェック", "Citations": "引用", "Clear IPC": "IPCをクリア", "Clear all feedback history?": "フィードバック履歴をすべて消去しますか？", "Clear all queued IPC messages?": "キュー内のIPCメッセージをすべて消去しますか？", "Clear citations": "引用をクリア", "Clear feedback": "フィードバックをクリア", "Clear history": "履歴をクリア", "Clear logs": "ログをクリア", "Clear search history and cache?": "検索履歴とキャッシュを消去しますか？", "Clear stored citations?": "保存された引用を消去しますか？", "Clear the tool audit log?": "ツール監査ログを消去しますか？", "Clear vault": "保管庫をクリア", "Compact history": "履歴を圧縮", "Confidence": "信頼度", "Continuous": "連続", "Conversation": "会話", "Could not start speech recognition. Try reopening voice mode.": "音声認識を開始できませんでした。音声モードを開き直してください。", "Create collection": "コレクションを作成", "Create image": "画像を作成", "Delete all saved summaries?": "保存した要約をすべて削除しますか？", "Denylist mode": "拒否リストモード", "Deployment": "デプロイ", "Describe an intent, e.g. open the notes": "意図を入力（例：メモを開く）", "Describe the image you want...": "欲しい画像を説明...", "Diagnostics": "診断", "Disapprove": "否認", "Drift": "ドリフト", "Emergency lockdown": "緊急ロックダウン", "Enter": "入力", "Escape": "エスケープ", "Evaluate quality": "品質を評価", "Execution report": "実行レポート", "Fallback off": "フォールバックオフ", "Fallback on": "フォールバックオン", "Family": "家族", "Feedback": "フィードバック", "Flow status": "フロー状況", "Flow test": "フローテスト", "Fusion": "統合", "Gemini TTS failed, using browser voice": "Gemini音声に失敗したため、ブラウザの音声を使います", "Gemini voice: audio could not be played.": "Gemini音声：再生できませんでした。", "General": "一般", "Generated image": "生成された画像", "Go offline": "オフラインにする", "Go online": "オンラインにする", "Good": "良い", "Good response": "良い回答", "Grant": "許可", "Here is your image.": "画像はこちらです。", "Hide steps": "ステップを隠す", "History": "履歴", "Identity": "アイデンティティ", "Image editing": "画像編集", "Image generation": "画像生成", "Image memory": "画像メモリ", "Input off": "入力オフ", "Input on": "入力オン", "Input status": "入力状況", "Input types": "入力の種類", "Japanese": "日本語", "English": "英語", "Persian": "ペルシア語", "Landscape": "横向き", "Portrait": "縦向き", "Square": "正方形", "Square 2K": "正方形 2K", "Tall 4K": "縦長 4K", "Wide 4K": "横長 4K", "Last plan": "直近のプラン", "List summaries": "要約一覧", "List tools": "ツール一覧", "List users": "ユーザー一覧", "Log in": "ログイン", "Log out": "ログアウト", "Logs": "ログ", "Manifest": "マニフェスト", "Manual tick": "手動ティック", "Master orchestrator": "マスターオーケストレーター", "Memory vault": "メモリ保管庫", "Microphone muted": "マイクはミュート中", "Mock": "モック", "Model": "モデル", "Model and network": "モデルとネットワーク", "Model status": "モデル状況", "Name of the user to switch to:": "切り替えるユーザー名：", "Note text": "メモの本文", "Notes timeline": "メモのタイムライン", "Nothing found.": "見つかりません。", "Offline status": "オフライン状況", "Online": "オンライン", "Open app": "アプリを開く", "Ophis behavior": "Ophisの動作", "Optimize": "最適化", "Output off": "出力オフ", "Output on": "出力オン", "Overview": "概要", "Pause": "一時停止", "Payload": "ペイロード", "Pending actions": "保留中の操作", "Performance": "パフォーマンス", "Persona": "ペルソナ", "Persona stability": "ペルソナの安定性", "Plan": "プラン", "Please look at the attached file.": "添付ファイルを見てください。", "Profile": "プロフィール", "Prompt": "プロンプト", "Quality": "品質", "Quality report": "品質レポート", "Query to search inside the selected collection": "選択したコレクション内を検索", "Queue IPC message": "IPCメッセージをキューに追加", "Ratings": "評価", "Read IPC": "IPCを読む", "Read replies aloud with the browser voice": "ブラウザの音声で返答を読み上げる", "Reasoning and quality": "推論と品質", "Reasoning off": "推論オフ", "Reasoning on": "推論オン", "Reasoning status": "推論状況", "Recover": "復旧", "Recover from the last snapshot?": "最後のスナップショットから復旧しますか？", "Reinforcement": "強化", "Release info": "リリース情報", "Reliability": "信頼性", "Reliability and performance": "信頼性とパフォーマンス", "Remove this user?": "このユーザーを削除しますか？", "Remove user": "ユーザーを削除", "Research": "リサーチ", "Resume": "再開", "Retry last message": "最後のメッセージを再試行", "Revoke": "取り消し", "Revoke ALL permissions now?": "すべての権限を今すぐ取り消しますか？", "Routines": "ルーティン", "Runtime": "ランタイム", "Screenshot": "スクリーンショット", "Search the built-in knowledge corpus...": "内蔵の知識コーパスを検索...", "Security": "セキュリティ", "Send multimodal request": "マルチモーダルリクエストを送信", "Short description": "短い説明", "Size": "サイズ", "Snapshot": "スナップショット", "Something went wrong. You can try speaking again.": "問題が発生しました。もう一度話してみてください。", "Speak again": "もう一度話す", "Speaking… tap the circle to interrupt": "話しています… 円をタップして中断", "Speech input and voice flow": "音声入力と音声フロー", "Stats": "統計", "Status": "状況", "Steps": "ステップ", "Stop running": "実行を停止", "Suggest alternatives": "代替案を提案", "Suggestion status": "提案の状況", "Suggestions off": "提案オフ", "Suggestions on": "提案オン", "Summarize chat": "チャットを要約", "Summarize session": "セッションを要約", "Switch user": "ユーザーを切り替え", "Switching to browser speech recognition…": "ブラウザの音声認識に切り替え中…", "System": "システム", "TTS model": "TTSモデル", "Task type to unblock:": "ブロック解除するタスクの種類：", "Telemetry": "テレメトリ", "Test": "テスト", "The request timed out.": "リクエストがタイムアウトしました。", "The server returned no image.": "サーバーから画像が返されませんでした。", "Tick now": "今すぐティック", "Time, e.g. 08:00 or mon@09:00": "時刻（例：08:00 または mon@09:00）", "Tool safety": "ツールの安全性", "Tools": "ツール", "Try again": "もう一度試す", "Unblock a task type": "タスクの種類のブロックを解除", "Uncertainty off": "不確実性オフ", "Uncertainty on": "不確実性オン", "Undo": "元に戻す", "Unlock style": "スタイルの固定を解除", "Update data structure": "データ構造を更新", "Users": "ユーザー", "Voice engine": "音声エンジン", "Wake off": "ウェイクオフ", "Wake on": "ウェイクオン", "Whisper failed, using browser recognition": "Whisperに失敗したため、ブラウザ認識を使います", "Window info": "ウィンドウ情報", "Workflows": "ワークフロー", "Speed 0.75": "速度 0.75", "Speed 1.0": "速度 1.0", "Speed 1.5": "速度 1.5", "Collection name (one word)": "コレクション名（1語）", "Name (one word)": "名前（1語）", "Note (optional)": "メモ（任意）", "Phone automation (simulated, nothing real is controlled)": "スマホ自動化（シミュレーション、実際の操作はなし）", "Push-to-talk": "押して話す", "Seconds (optional)": "秒数（任意）", "Security (local passcode)": "セキュリティ（ローカルパスコード）", "Self-test": "セルフテスト", "Self-test (stress)": "セルフテスト（ストレス）", "Show:": "表示：", "Simulated speech to process...": "処理する模擬音声...", "Source (optional)": "ソース（任意）", "Speak": "話す", "Steps, separated by ; (optional)": "ステップを ; で区切る（任意）", "Tags, e.g. tag=cat mood=happy (optional)": "タグ（例：tag=cat mood=happy）（任意）", "The background daemon (start/stop) needs threads, which browsers do not allow, so only manual ticks are available.": "バックグラウンドのデーモンにはスレッドが必要で、ブラウザでは使えないため、手動ティックのみ利用できます。", "The mock backend only makes placeholder files. The pollinations backend needs internet and is untested.": "モックバックエンドはプレースホルダーのファイルのみ作成します。pollinationsバックエンドはインターネットが必要で、未検証です。", "Use Whisper for speech input (falls back to browser recognition)": "音声入力にWhisperを使う（失敗時はブラウザ認識）", "Use natural Gemini voice (falls back to browser voice)": "自然なGemini音声を使う（失敗時はブラウザ音声）", "Voice": "音声", "Voice (browser)": "音声（ブラウザ）", "Web search (built-in sample corpus, not the internet)": "Web検索（内蔵サンプル、インターネットではありません）", "Priority 1-30 (optional)": "優先度 1〜30（任意）", "mock (placeholder)": "モック（プレースホルダー）", "pollinations (online)": "pollinations（オンライン）", "calm": "穏やか", "direct": "率直", "energetic": "活発", "formal": "丁寧", "playful": "遊び心", "warm": "温かい", "daily": "毎日", "weekly": "毎週", "reminder": "リマインダー", "text": "テキスト", "vision": "画像認識", "voice": "音声", "grayscale": "グレースケール", "invert": "反転", "sepia": "セピア", "contrast": "コントラスト", "blur_mock": "ぼかし（モック）", "This format is not supported. Please save it as PDF or DOCX first.": "この形式には対応していません。PDFまたはDOCXで保存してからお試しください。", "No readable text was found in this file.": "このファイルから読み取れるテキストが見つかりませんでした。", "This file is long, so only the first 50,000 characters will be sent.": "ファイルが長いため、最初の50,000文字のみ送信されます。", "This PDF has no readable text, so only its first page will be sent as a picture.": "このPDFには読み取れるテキストがないため、最初のページのみ画像として送信されます。", "Reading file...": "ファイルを読み込み中...", "Could not load a file reader. Check your internet connection.": "ファイルリーダーを読み込めませんでした。インターネット接続を確認してください。", "Choose pages": "ページを選択", "From page": "開始ページ", "To page": "終了ページ", "Read": "読み込む", "Could not read this file:": "このファイルを読み込めませんでした:", "Rename": "名前を変更", "Copy chat": "チャットをコピー", "OK": "OK", "Sources": "情報源"};
const ORIG=new WeakMap(),ATTR=['placeholder','aria-label','title'];
let L='en';try{L=localStorage.getItem('ophis_lang')==='ja'?'ja':'en'}catch(e){}
const tr=k=>{
  if(L!=='ja')return k;
  const t=k.trim(),v=D[t];if(v)return k.replace(t,v);
  for(const [a,b] of PRE)if(t.startsWith(a)&&t.length>a.length)return k.replace(a,b);
  return k;
};
const SKIP='script,style,textarea,.m,.txt,.out,#att,.langs',KEEP=['New chat','No chats found','Nothing found'],PRE=[['Priority ','優先度 '],['Goal ','目標 '],['Session ','セッション '],['Voice ','音声 '],['Speak ','読み上げ '],['Grant ','許可 '],['Error: ','エラー: '],['Startup failed: ','起動に失敗しました: ']];
function walk(n){
  if(n.nodeType===3){
    if(n.parentElement?.closest(SKIP))return;
    if(n.parentElement?.closest('.item')&&!KEEP.includes((ORIG.has(n)?ORIG.get(n):n.nodeValue).trim()))return;
    if(!ORIG.has(n))ORIG.set(n,n.nodeValue);
    const v=tr(ORIG.get(n));if(v!==n.nodeValue)n.nodeValue=v;return;
  }
  if(n.nodeType!==1||n.matches('script,style'))return;
  for(const a of ATTR)if(n.hasAttribute(a)){
    const o=ORIG.get(n)||{};ORIG.set(n,o);if(!(a in o))o[a]=n.getAttribute(a);n.setAttribute(a,tr(o[a]));
  }
  n.childNodes.forEach(walk);
}
function apply(){
  document.documentElement.lang=L;walk(document.body);
}
for(const f of ['alert','confirm','prompt']){const o=window[f].bind(window);window[f]=(m,...r)=>o(tr(String(m)),...r)}
const $id=x=>document.getElementById(x),page=$id('setpage'),langs=[...page.querySelectorAll('[data-l]')];
const mark=()=>langs.forEach(b=>b.classList.toggle('on',b.dataset.l===L));
langs.forEach(b=>b.onclick=()=>{L=b.dataset.l;try{localStorage.setItem('ophis_lang',L)}catch(e){}mark();apply()});
$id('gear').onclick=()=>{$id('side').classList.remove('open');page.classList.add('open')};
$id('setback').onclick=()=>page.classList.remove('open');
$id('persona').onclick=()=>{page.classList.remove('open');show('prefs')};
mark();
new MutationObserver(ms=>ms.forEach(m=>m.addedNodes.forEach(walk))).observe(document.body,{childList:true,subtree:true});
apply();
})();

$('hvm').onclick=()=>$('vm').click();
$('hbrand').onclick=()=>{const g=document.getElementById('gear');if(g)g.click();else{const p=document.getElementById('setpage');if(p)p.classList.add('open')}};
$('tab-home').onclick=()=>$('new').click();
$('tab-img').onclick=()=>{if(!IMG)startImg();show('images')};
$('tab-more').onclick=()=>show('feat');
</script>
</body>
</html>
