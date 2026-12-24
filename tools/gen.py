# -*- coding: utf-8 -*-
"""Builds the four Rawasikh pages from shared parts so header, footer and styles stay identical."""
import os, sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'project')
HOME, SERV, ABOUT, REQ = 'Main.dc.html', 'Services.dc.html', 'About.dc.html', 'Request.dc.html'
LOGO = '/_blob/77c06de5c83f44086a653978dd0e9367'
LOGO_W = '/_blob/f56654bd62b4f2e931846d3fd7a05251'
GRAD = 'linear-gradient(120deg, #271A34 0%, #332B45 35%, #4F747A 70%, #8DC2B8 104%)'
GRAD2 = 'linear-gradient(235deg, #271A34 0%, #302840 45%, #47606B 85%, #6FA39C 120%)'
LIC = 'ترخيص الهيئة السعودية للمقيّمين المعتمدين رقم [رقم الترخيص]'
CR = 'سجل تجاري رقم [رقم السجل]'

CSS = '''
@font-face{font-family:"Thmanyah Sans";font-weight:400;font-display:swap;src:url(/_blob/5830a9e9f7064d341d3e9f31d737a72e) format("woff2")}
@font-face{font-family:"Thmanyah Sans";font-weight:500;font-display:swap;src:url(/_blob/e6a00d7c26175acecd40cf93bcbc7784) format("woff2")}
@font-face{font-family:"Thmanyah Sans";font-weight:700;font-display:swap;src:url(/_blob/135146db2b4396a046d17b27f487cf85) format("woff2")}
html{scroll-behavior:smooth}
p{text-wrap:pretty}p.serif{text-wrap:balance}
body{margin:0;background:#F6F8F7}
a{color:#271A34;text-decoration:none}a:hover{color:#3A354C}
a:focus-visible{outline:3px solid #8DC2B8;outline-offset:3px}
.onDark a{color:#F6F8F7}.onDark a:hover{color:#A7D0CA}
.btn{transition:filter .2s}.btn:hover{filter:brightness(1.08)}
a.cell{transition:transform .2s}a.cell:hover{transform:translateY(-4px)}
.wrap{padding-inline:clamp(20px,5vw,72px)}
.in{max-width:1200px;margin:0 auto}
.gap{padding-block:clamp(72px,9vw,120px)}
.stack{display:flex;flex-direction:column;gap:clamp(36px,4.4vw,60px)}
input,select,textarea{font:inherit;color:inherit}
input:focus-visible,select:focus-visible,textarea:focus-visible,summary:focus-visible,button:focus-visible{outline:3px solid #271A34;outline-offset:2px}
summary{cursor:pointer;list-style:none}summary::-webkit-details-marker{display:none}
details[open] .pm{transform:rotate(45deg)}
.serif{font-family:"Thmanyah Sans",sans-serif;font-weight:700}
.h2{margin:0;font-size:clamp(28px,3.4vw,46px);line-height:1.35;text-align:start}
[style*="text-align: center"] .h2{text-align:center}
.sub{margin:12px 0 0;font-size:clamp(16px,1.35vw,19px);color:#3A354C;text-align:start;max-width:600px}
.h3{margin:0;font-size:clamp(20px,1.7vw,23px);font-weight:700;line-height:1.5}
.txt{margin:0;font-size:16.5px;color:#3A354C}
.card{box-sizing:border-box;border-radius:24px;padding:clamp(24px,2.6vw,36px);display:flex;flex-direction:column;gap:12px}
.g4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr))}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}
.g2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))}
.mq{margin-inline:calc(-1*clamp(20px,5vw,72px));overflow:hidden;-webkit-mask-image:linear-gradient(to right,transparent,#000 7%,#000 93%,transparent);mask-image:linear-gradient(to right,transparent,#000 7%,#000 93%,transparent)}
.mq-t{display:flex;width:max-content;animation:mq 60s linear infinite}.mq:hover .mq-t{animation-play-state:paused}
.mq-g{flex:none;display:flex;gap:20px;padding-inline-end:20px}
@keyframes mq{to{transform:translateX(50%)}}
.bento{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:20px}
.s7{grid-column:span 7}.s5{grid-column:span 5}
.cell{min-height:280px}
.split{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(28px,4vw,64px);align-items:start}
.split7{grid-template-columns:minmax(0,7fr) minmax(0,5fr)}
.ctas a{text-align:center}
.pill{display:inline-block;background:#FFFFFF;border-radius:999px;padding:8px 18px;font-size:16px;font-weight:500}
.nav a{position:relative;padding:10px 2px}
.nav a[aria-current]{font-weight:700}
.nav a[aria-current]::after{content:"";position:absolute;inset-inline:0;bottom:2px;height:2px;border-radius:2px;background:#8DC2B8;view-transition-name:navmark}
.hbar{position:relative;z-index:30}
.mnav{display:none}
.mnav summary{width:48px;height:48px;border-radius:999px;background:rgba(255,255,255,.14);display:flex;align-items:center;justify-content:center}
.mnav .panel{position:absolute;inset-inline:0;top:calc(100% + 10px);background:#FFFFFF;border-radius:24px;padding:12px;display:flex;flex-direction:column;gap:2px;box-shadow:0 24px 48px rgba(20,12,30,.28)}
.mnav .panel a{color:#271A34;padding:14px 18px;border-radius:14px;font-size:18px;font-weight:500}
.mnav .panel a[aria-current]{background:#F0F2F1;font-weight:700}
.foot a{display:inline-block;padding:8px 0}
.hw{--band:clamp(44px,5vw,72px);position:relative;padding-bottom:calc(var(--band) + 28px)}
.hw::before{content:"";position:absolute;inset:0;background:url(../assets/villa.webp) left center/cover no-repeat;opacity:.12;-webkit-mask-image:linear-gradient(to right,#000 35%,transparent 80%);mask-image:linear-gradient(to right,#000 35%,transparent 80%);pointer-events:none}
.hw::after{content:"";position:absolute;inset-inline:0;bottom:28px;height:var(--band);background:url(../assets/pattern-band.svg) left center/auto 100% repeat-x;opacity:.4;pointer-events:none}
.hw>*{position:relative;z-index:1}
.hw>header{z-index:30}
.hero{min-height:clamp(440px,38vw,600px);display:flex;align-items:center}
.hero-txt{display:flex;flex-direction:column;align-items:flex-start;gap:22px;width:100%;max-width:640px;padding-block:clamp(40px,5vw,72px);color:#F6F8F7}
.hero-txt>*{animation:rise .9s cubic-bezier(.22,.8,.2,1) both}
.hero-txt>:nth-child(2){animation-delay:.08s}.hero-txt>:nth-child(3){animation-delay:.16s}.hero-txt>:nth-child(4){animation-delay:.24s}.hero-txt>:nth-child(5){animation-delay:.32s}
.hl{display:block;width:fit-content;background:#8DC2B8;color:#271A34;padding:0 .22em;box-decoration-break:clone;-webkit-box-decoration-break:clone;white-space:nowrap}
@keyframes rise{from{opacity:0;transform:translateY(28px)}}
.svcp{position:relative;overflow:hidden;background:#F6F8F7;border-radius:32px;padding:clamp(28px,5vw,72px);display:flex;flex-direction:column;gap:clamp(32px,4vw,56px)}
.svc{position:relative;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(28px,3.4vw,52px) clamp(24px,4vw,64px)}
.svci{display:flex;align-items:flex-start;gap:18px;width:100%;box-sizing:border-box}
.svci .num{flex:none;width:64px;height:64px;display:flex;align-items:center;justify-content:center;background:#271A34;color:#F6F8F7;font-weight:700;font-size:26px;line-height:1;transition:background .3s,color .3s,transform .3s cubic-bezier(.22,.8,.2,1)}
.svci:hover .num{background:#8DC2B8;color:#271A34;transform:translateY(-4px)}
.svci .t{display:block;font-weight:700;font-size:clamp(20px,2vw,27px);line-height:1.45}
.svci .en{font-size:.62em;font-weight:700;letter-spacing:.08em;color:#4F747A;margin:0;white-space:nowrap;display:block;text-align:right}
.svci .d{display:block;font-size:16.5px;color:#3A354C;margin-top:2px}
.rv{opacity:0;transform:translateY(30px);transition:opacity .8s cubic-bezier(.22,.8,.2,1),transform .8s cubic-bezier(.22,.8,.2,1);transition-delay:calc(var(--i,0)*90ms)}
.rv.on{opacity:1;transform:none}
.ico{flex:none;width:76px;height:76px;border-radius:999px;overflow:hidden;background:#E3EFED;color:#271A34;display:flex;align-items:center;justify-content:center}
.ico svg{width:46px;height:46px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.ico .m{stroke:#5FA093}.ico .f{fill:#8DC2B8}
.onDark .ico{background:rgba(255,255,255,.1);color:#F6F8F7}.onDark .ico .m{stroke:#8DC2B8}
.steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:32px}
.steps li{position:relative;display:flex;flex-direction:column;align-items:flex-start;gap:20px}
.steps .tx{display:flex;flex-direction:column;gap:6px}
.ln{position:absolute;top:37px;inset-inline-start:92px;inset-inline-end:-16px;height:2px;background:repeating-linear-gradient(to left,#8DC2B8 0 6px,transparent 6px 12px)}
.ln b{position:absolute;inset:0;opacity:0}
.ln b::before{content:"";position:absolute;right:0;top:-4px;width:10px;height:10px;border-radius:99px;background:#271A34}
.steps>.rv{transform:translateX(56px);transition-delay:calc(var(--i,0)*170ms)}.steps>.rv.on{transform:none}
.rv .ln{clip-path:inset(-8px 0 -8px 100%);transition:clip-path .7s calc(var(--i,0)*170ms + .45s) ease-out}.rv.on .ln{clip-path:inset(-8px -8px -8px -8px)}
.live .ico *{animation-duration:5s;animation-iteration-count:infinite;animation-timing-function:cubic-bezier(.45,0,.25,1);animation-delay:calc(var(--n,0)*.5s + .6s)}
.steps.live .ico,.steps.live .ico *,.steps.live .ln b{animation-duration:8s;animation-iteration-count:infinite;animation-delay:calc(var(--n)*2s + 1s)}
.steps.live .ico{animation-name:glow}.steps.live .ln b{animation-name:run;animation-timing-function:linear}
.live .a-fly{animation-name:fly}.live .a-look{animation-name:look}.live .a-pin{animation-name:pin}
.a-draw{stroke-dasharray:1 1.2}.live .a-draw{animation-name:draw}.live .a-draw.d2{animation-name:draw2}
.live .a-s1{animation-name:smoke}.live .a-s2{animation-name:smoke2}
@keyframes glow{0%,24%,100%{background-color:#E3EFED}4%,18%{background-color:#8DC2B8}}
@keyframes run{0%,10%{opacity:0;transform:none}12%{opacity:1;transform:none}23%{opacity:1;transform:translateX(-100%)}25%,100%{opacity:0;transform:translateX(-100%)}}
@keyframes runy{0%,10%{opacity:0;transform:none}12%{opacity:1;transform:none}23%{opacity:1;transform:translateY(100%)}25%,100%{opacity:0;transform:translateY(100%)}}
@keyframes fly{0%,3%,22%,100%{transform:none}10%{transform:translate(-46px,-18px)}10.01%{transform:translate(46px,18px)}}
@keyframes look{0%,20%,100%{transform:none}5%{transform:translateX(6px)}13%{transform:translateX(-6px)}}
@keyframes pin{0%{opacity:0;transform:translateY(-14px)}10%{opacity:1;transform:none}15%{transform:translateY(-4px)}20%,100%{opacity:1;transform:none}}
@keyframes draw{0%,2%{stroke-dashoffset:1.1}11%,100%{stroke-dashoffset:0}}
@keyframes draw2{0%,8%{stroke-dashoffset:1.1}17%,100%{stroke-dashoffset:0}}
@keyframes smoke{0%{opacity:0;transform:translate(0,5px)}14%{opacity:1;transform:none}30%{opacity:0;transform:translate(-5px,-5px)}42%,100%{opacity:1;transform:none}}
@keyframes smoke2{0%,8%{opacity:0;transform:translate(0,7px)}22%{opacity:1;transform:none}38%{opacity:0;transform:translate(-6px,-4px)}50%,100%{opacity:1;transform:none}}
.railh{display:flex;align-items:center;justify-content:space-between;gap:20px}
.arr{display:flex;gap:10px}.arr[hidden]{display:none}
.arr button{width:52px;height:52px;border-radius:999px;border:0;background:#271A34;color:#F6F8F7;cursor:pointer;display:flex;align-items:center;justify-content:center;transition:background .2s,color .2s}
.arr button:hover{background:#8DC2B8;color:#271A34}.arr button:disabled{background:#E3E7E6;color:#8B8794;cursor:default}
.arr svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.rail{--pad:clamp(20px,5vw,72px);display:flex;gap:20px;margin-top:clamp(28px,3.4vw,44px);margin-inline:calc(-1*var(--pad));padding:4px max(var(--pad),calc((100% + 2*var(--pad) - 1200px)/2));overflow-x:auto;overscroll-behavior-x:contain;scroll-snap-type:x mandatory;scroll-padding-inline:max(var(--pad),calc((100% - 1200px)/2));scrollbar-width:none;cursor:grab}
.rail::-webkit-scrollbar{display:none}
.rail.drag{scroll-snap-type:none;cursor:grabbing;user-select:none;-webkit-user-select:none}
.rail:focus-visible{outline:3px solid #8DC2B8;outline-offset:-3px}
.scard{flex:none;scroll-snap-align:start;box-sizing:border-box;width:min(82vw,440px);border-radius:24px;padding:clamp(26px,2.8vw,38px);display:flex;flex-direction:column;align-items:flex-start;gap:18px}
.scard h3{margin:4px 0 0;font-size:clamp(23px,2.2vw,30px);line-height:1.4}
.scard p{margin:0;font-size:17px}
.scard .kinds{display:flex;flex-wrap:wrap;gap:8px;color:#271A34}
.scard .btn{margin-top:auto;padding:15px 30px;border-radius:999px;font-weight:700;font-size:16px}
.pcs{gap:20px}.pc .h3{margin-top:8px}
.vr{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:clamp(28px,5vw,80px);align-items:center}
.vr ul{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.vr li{position:relative;padding:18px 24px 18px 0;padding-inline:24px 0;border-inline-start:4px solid #DDE5E3;transition:border-color .35s}
.vr li.sel{border-color:#8DC2B8}
.vr h3{margin:0;font-size:clamp(24px,2.6vw,36px);line-height:1.4;color:#716C7C;transition:color .35s}.vr li.sel h3{color:#271A34}
.vr button{font:inherit;color:inherit;background:none;border:0;padding:0;margin:0;cursor:pointer;text-align:start}
.vr button::after{content:"";position:absolute;inset:0}
.vr button:focus-visible{outline:3px solid #5FA093;outline-offset:6px;border-radius:6px}
.vr li p{margin:4px 0 0;font-size:clamp(16px,1.3vw,18px);color:#3A354C;max-width:440px}
.vr-s{border-radius:32px;padding:clamp(18px,4vw,52px);background:''' + GRAD + '''}
.vr-p{background:#FFFFFF;border-radius:18px;padding:clamp(16px,2.2vw,30px);display:grid;gap:14px;max-width:470px;margin:0 auto;box-sizing:border-box;font-size:14px;line-height:1.6}
.vr-h{display:flex;justify-content:space-between;align-items:center;gap:12px;font-weight:700;font-size:17px}.vr-h img{height:38px;width:auto;display:block}
.vr-z{border-radius:12px;padding:14px;border:2px solid transparent;background:#F6F8F7;opacity:.42;transition:opacity .4s,transform .4s,border-color .4s,background-color .4s}
.vr-z.sel{opacity:1;border-color:#8DC2B8;background:#EEF6F4;transform:scale(1.035)}
.vr-c{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.vr-c span{background:#FFFFFF;border-radius:8px;padding:5px 2px;text-align:center;font-size:13px;white-space:nowrap}
.vr-2{display:grid;grid-template-columns:1fr 1fr;gap:12px}.vr-2 small{display:block;font-size:13px;margin-bottom:4px}.vr-2 img{width:100%;height:76px;object-fit:cover;border-radius:8px;display:block}
.vr-b{height:76px;display:flex;align-items:flex-end;gap:7px}.vr-b i{flex:1;background:#8DC2B8;border-radius:4px 4px 0 0}.vr-b i:nth-child(3){background:#271A34}
.vr-v{display:flex;justify-content:space-between;align-items:center;gap:10px;font-weight:700;font-size:16px}.vr-v span:last-child{background:#271A34;color:#FFFFFF;border-radius:8px;padding:5px 14px;white-space:nowrap}
@view-transition{navigation:auto}
.vt-logo{view-transition-name:logo}.vt-cta{view-transition-name:cta}.vt-title{view-transition-name:title}.vt-main{view-transition-name:main}
::view-transition-group(*){animation-duration:.6s;animation-timing-function:cubic-bezier(.22,.8,.2,1)}
::view-transition-old(root),::view-transition-new(root){animation-duration:.5s}
::view-transition-old(main){animation:vtout .32s cubic-bezier(.4,0,1,1) both}
::view-transition-new(main){animation:vtin .6s .12s cubic-bezier(.22,.8,.2,1) both}
@keyframes vtout{to{opacity:0;transform:translateY(-18px)}}
@keyframes vtin{from{opacity:0;transform:translateY(34px)}}
.mbar{display:none}
@media(max-width:1100px){.g4{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:900px){.g3,.g2,.split,.split7,.svc{grid-template-columns:minmax(0,1fr)}.hero{min-height:0}.hero-txt{max-width:none}.s7,.s5{grid-column:1/-1}.cell{min-height:200px}
.nav,.hcta,.dup{display:none!important}.mnav{display:block}
.mbar{display:block;transition:transform .3s;position:fixed;inset-inline:0;bottom:0;z-index:20;padding:12px 20px calc(12px + env(safe-area-inset-bottom));background:#FFFFFF;box-shadow:0 -8px 24px rgba(39,26,52,.12)}
.root:has(form :focus) .mbar{display:none}.mbar.off{transform:translateY(110%);visibility:hidden}
.foot{padding-bottom:104px!important}}
@media(max-width:900px){.steps{grid-template-columns:minmax(0,1fr);gap:0}.steps li{flex-direction:row;gap:20px;padding-bottom:36px}.steps li:last-child{padding-bottom:0}.steps .tx{padding-top:8px}
.ln{top:84px;bottom:8px;inset-inline-start:37px;inset-inline-end:auto;width:2px;height:auto;background:repeating-linear-gradient(to bottom,#8DC2B8 0 6px,transparent 6px 12px)}
.ln b::before{right:-4px;top:0}.steps.live .ln b{animation-name:runy}
.rv .ln{clip-path:inset(0 -8px 100% -8px)}}
@media(max-width:520px){.ctas a{flex:1 1 100%}.g4{grid-template-columns:minmax(0,1fr)}.g4.stats{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:520px){.svci .num{width:54px;height:54px;font-size:22px}.svci .en{display:block;margin:0;text-align:right}}
@media(max-width:700px){.pcs{grid-template-columns:minmax(0,1fr);gap:12px}.pc{display:grid;grid-template-columns:52px minmax(0,1fr);gap:2px 16px;align-items:center;padding:16px 18px;border-radius:20px}.pc .ico{grid-row:1/3;width:52px;height:52px}.pc .ico svg{width:32px;height:32px}.pc .h3{margin:0;font-size:18px;align-self:end}.pc .txt{font-size:15px;line-height:1.6;align-self:start}}
@media(max-width:760px){.vr{display:block}.vr-s{display:none}.vr ul{gap:0;border-radius:28px;overflow:hidden}.vr li,.vr li.sel{border:0;padding:32px 24px}.vr li h3,.vr li.sel h3{font-size:32px;color:inherit}.vr li p{color:inherit;max-width:480px}
.vr li:nth-child(1){background:#271A34;color:#F6F8F7;z-index:3}.vr li:nth-child(2){background:#8DC2B8;color:#271A34;z-index:2}.vr li:nth-child(3){background:#DCEBE8;color:#271A34}
.vr li:nth-child(n+2){padding-top:50px}.vr li:nth-child(-n+2){padding-bottom:58px;margin-bottom:-26px;clip-path:polygon(0 0,100% 0,100% 100%,0 calc(100% - 26px))}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.btn,a.cell,.svci .num{transition:none}.rv,.steps>.rv{opacity:1;transform:none;transition:none}.vr *{transition:none!important}.live *,.mq-t{animation:none!important}.mq{overflow-x:auto}.hero-txt>*{animation:none}::view-transition-group(*),::view-transition-old(*),::view-transition-new(*){animation:none!important}}
'''

NAV = [(HOME, 'الرئيسية'), (SERV, 'خدماتنا'), (ABOUT, 'من نحن'), (REQ, 'تواصل معنا')]
SLANT = '<svg aria-hidden="true" width="200" height="18" viewBox="0 0 220 20"><polygon points="0,17 218,0 214,7 14,20" fill="#8DC2B8"></polygon></svg>'
PLUS = '<svg class="pm" aria-hidden="true" width="20" height="20" viewBox="0 0 20 20" style="flex: none; transition: transform .2s"><path d="M10 3v14M3 10h14" stroke="#271A34" stroke-width="2" fill="none"></path></svg>'
# animated icons, 48 x 48; .m is the mint line, a-* names the motion in the stylesheet
def ico(inner):
    return '<span class="ico" aria-hidden="true"><svg viewBox="0 0 48 48">%s</svg></span>' % inner


IC_SALE = ico('<path d="M11 43V6M6 13h36"></path><g><path d="M18 13v6M36 13v6"></path><rect x="15" y="19" width="24" height="17" rx="2"></rect><path class="m" d="M22 31v-5l5-4 5 4v5z"></path></g>')
IC_LOAN = ico('<path d="M3 23l12-10 12 10M7 20v19h16V20"></path><path d="M13 39v-9h4v9"></path><g class="m"><ellipse cx="37" cy="36" rx="7" ry="3"></ellipse><ellipse cx="37" cy="30" rx="7" ry="3"></ellipse><ellipse cx="37" cy="24" rx="7" ry="3"></ellipse></g>')
IC_SPLIT = ico('<rect x="8" y="8" width="15" height="15" rx="1.5"></rect><rect class="m f" x="25" y="8" width="15" height="15" rx="1.5"></rect><rect x="8" y="25" width="15" height="15" rx="1.5"></rect><rect x="25" y="25" width="15" height="15" rx="1.5"></rect>')
IC_BOOKS = ico('<path d="M10 5h19l9 9v29H10z"></path><path d="M29 5v9h9"></path><path d="M17 36v-7"></path><path d="M24 36V25"></path><path class="m" d="M31 36V20"></path>')
IC_SEND = ico('<g class="a-fly"><path d="M6 9l36 12-15 6-6 15z"></path><path class="m" d="M6 9l21 18"></path></g>')
IC_OFFER = ico('<path d="M11 6h26v37l-4.3-3-4.4 3-4.3-3-4.3 3-4.4-3-4.3 3z"></path><path class="a-draw" pathLength="1" d="M31 15H17"></path><path class="a-draw d2" pathLength="1" d="M31 22H17"></path><path class="a-draw d2 m" pathLength="1" d="M31 30h-7"></path>')
IC_LOOK = ico('<path class="m" d="M15 26v-6l6-5 6 5v6z"></path><g class="a-look"><circle cx="21" cy="21" r="14"></circle><path d="M31 31l11 11"></path></g>')
IC_DONE = ico('<path d="M10 5h19l9 9v29H10z"></path><path d="M29 5v9h9"></path><path class="a-draw m" pathLength="1" d="M17 28l5 5 10-10"></path>')
IC_PLANT = ico('<path d="M6 42V24l9 6v-6l9 6v-6l6 4V14h8v28z"></path><path d="M14 36h3M22 36h3"></path><circle class="a-s1 m" cx="33" cy="8" r="2"></circle><circle class="a-s2 m" cx="26" cy="5" r="2"></circle>')
IC_STUDY = ico('<path d="M13 27H9L4 42h40l-5-15h-4"></path><g class="a-pin"><path d="M24 36c-6-7-9-11-9-16a9 9 0 0118 0c0 5-3 9-9 16z"></path><circle class="m" cx="24" cy="20" r="3"></circle></g>')
IC_ADVICE = ico('<path d="M6 8h36v25H22l-9 8v-8H6z"></path><path class="a-draw m" pathLength="1" d="M34 17H14"></path><path class="a-draw d2 m" pathLength="1" d="M34 24H21"></path>')


def link(cur, target, home_anchor=None):
    """Href to a page; on the page itself use an in-page anchor."""
    if cur == target:
        return home_anchor or '#top'
    return target


def header(cur, cta_href):
    items = ''.join('<a href="%s"%s>%s</a>\n' % (link(cur, f), ' aria-current="page"' if f == cur else '', t) for f, t in NAV)
    return '''<header class="wrap onDark" style="padding-top: 22px">
<div class="in hbar" style="display: flex; align-items: center; justify-content: space-between; gap: 24px">
<a class="vt-logo" href="%s" aria-label="رواسخ، الصفحة الرئيسية" style="display: flex"><img src="%s" alt="رواسخ القيمة للتقييم العقاري" style="height: 64px; width: auto; display: block"></a>
<nav class="nav" aria-label="القائمة الرئيسية" style="display: flex; gap: 38px; font-size: 16.5px; font-weight: 500">
%s</nav>
<a class="btn hcta vt-cta" href="%s" style="background: #8DC2B8; color: #271A34; padding: 14px 28px; border-radius: 999px; font-weight: 700; font-size: 16px; white-space: nowrap">اطلب عرض السعر</a>
<details class="mnav">
<summary aria-label="القائمة"><svg aria-hidden="true" width="22" height="22" viewBox="0 0 22 22"><path d="M3 6h16M3 11h16M3 16h16" stroke="#F6F8F7" stroke-width="2" stroke-linecap="round" fill="none"></path></svg></summary>
<div class="panel">
%s<a href="%s" style="background: #271A34; color: #F6F8F7; text-align: center; font-weight: 700; border-radius: 999px; margin-top: 8px">اطلب عرض السعر</a>
</div>
</details>
</div>
</header>
''' % (link(cur, HOME), LOGO_W, items, cta_href, items, cta_href)


def band(cur, cta_href, title, sub):
    return '''<div id="top" class="hw" style="background: %s">
%s<section class="wrap onDark" style="padding-block: clamp(44px,5vw,72px)">
<div class="in" style="display: flex; flex-direction: column; align-items: flex-start; text-align: start; gap: 20px; color: #F6F8F7">
<h1 class="serif vt-title" style="margin: 0; font-size: clamp(32px,4.4vw,60px); line-height: 1.35; max-width: 860px">%s</h1>
%s
<p style="margin: 0; font-size: clamp(17px,1.45vw,20px); color: #E8EAE9; max-width: 640px">%s</p>
</div>
</section>
</div>
<main class="vt-main">
''' % (GRAD, header(cur, cta_href), title, SLANT, sub)


def head(title, sub=None, tag='h2'):
    s = '<p class="sub">%s</p>' % sub if sub else ''
    return '<div><%s class="serif h2">%s</%s>%s</div>\n' % (tag, title, tag, s)


def footer(cur):
    links = ''.join('<a href="%s">%s</a>\n' % (link(cur, f), t) for f, t in NAV)
    return '''<footer id="contact" class="wrap onDark foot" style="background: #271A34; color: #E8EAE9; padding-top: clamp(56px,7vw,96px); padding-bottom: 32px">
<div class="in" style="display: flex; flex-direction: column; gap: 48px">
<div style="display: flex; flex-wrap: wrap; gap: 40px 64px; justify-content: space-between">
<div style="flex: 1 1 300px; display: flex; flex-direction: column; gap: 16px; max-width: 380px; align-items: flex-start">
<img src="%s" alt="رواسخ القيمة للتقييم العقاري" style="height: 96px; width: auto">
<p style="margin: 0; font-size: 16px">%s</p>
<p style="margin: 0; font-size: 16px">%s</p>
</div>
<div style="flex: 0 1 160px; display: flex; flex-direction: column; font-size: 16px">
<div style="font-weight: 700; color: #8DC2B8; padding-bottom: 6px">الموقع</div>
%s</div>
<div style="flex: 0 1 280px; display: flex; flex-direction: column; gap: 10px; font-size: 16px">
<div style="font-weight: 700; color: #8DC2B8; padding-bottom: 4px">تواصل معنا</div>
<div>[رقم الهاتف]</div>
<div>[البريد الإلكتروني]</div>
<div>[العنوان]</div>
<div>الأحد إلى الخميس، [ساعات العمل]</div>
</div>
</div>
<div style="border-top: 1px solid #3A354C; padding-top: 24px; font-size: 14px">© 2026 رواسخ القيمة للتقييم العقاري. جميع الحقوق محفوظة.</div>
</div>
</footer>
''' % (LOGO_W, LIC, CR, links)


def mbar(href):
    return '<div class="mbar"><a class="btn" href="%s" style="display: block; text-align: center; background: #271A34; color: #F6F8F7; padding: 15px 24px; border-radius: 999px; font-weight: 700; font-size: 17px">اطلب عرض السعر</a></div>\n' % href


def faq(items):
    out = '<div style="width: 100%; max-width: 860px; align-self: flex-start; border-top: 1px solid #D9DDDB">\n'
    for q, a in items:
        out += '<details style="border-bottom: 1px solid #D9DDDB"><summary style="display: flex; justify-content: space-between; align-items: center; gap: 20px; padding: 24px 0; font-size: clamp(18px,1.6vw,21px); font-weight: 700"><span>%s</span>%s</summary><p style="margin: 0; padding: 0 0 26px; font-size: 17px; color: #3A354C; max-width: 760px">%s</p></details>\n' % (q, PLUS, a)
    return out + '</div>\n'


FAQ_COST = ('كم تكلفة التقييم؟', 'تختلف بحسب نوع العقار ومساحته وموقعه والغرض من التقييم. أرسل بيانات عقارك ونرسل لك عرض سعر مكتوبًا خلال [المدة].')
FAQ_TIME = ('كم يستغرق التقييم؟', '[المدة] من استلام المستندات كاملة إلى تسليم التقرير. وتُكتب المدة في عرض السعر.')
FAQ_DOCS = ('ما المستندات المطلوبة؟', '[قائمة المستندات، مثل صورة الصك ورخصة البناء]')
FAQ_GUAR = ('هل تضمنون أن تطابق القيمة السعر الذي أتوقعه؟', 'لا. المقيّم يحدّد القيمة من بيانات السوق والمعاينة، وقد تأتي أعلى أو أقل مما تتوقع. وتجد في التقرير الأساس الذي بُنيت عليه.')
FAQ_BANK = ('هل يُقبل التقرير لدى البنوك والجهات الرسمية؟', '[الجهات التي تقبل التقرير]')
FAQ_CITY = ('هل تخدمون مدينتي؟', 'نخدم حاليًا: [المدن والمناطق].')

FIELD = 'border: 1px solid #D9DDDB; border-radius: 12px; padding: 0 16px; height: 54px; box-sizing: border-box; background: #FFFFFF; width: 100%; font-size: 16px'
LABEL = 'display: flex; flex-direction: column; gap: 8px; font-size: 15px; font-weight: 500'


def form(bg, notes=False):
    extra = '<label style="%s">ملاحظات (اختياري)<textarea name="notes" rows="3" style="border: 1px solid #D9DDDB; border-radius: 12px; padding: 14px 16px; box-sizing: border-box; background: #FFFFFF; width: 100%%; font-size: 16px; resize: vertical"></textarea></label>\n' % LABEL if notes else ''
    return '''<form id="form" method="post" style="min-width: 0; background: %s; border-radius: 24px; padding: clamp(22px,3vw,36px); display: flex; flex-direction: column; gap: 18px; box-sizing: border-box">
<label style="%s">الاسم<input name="name" type="text" autocomplete="name" required style="%s"></label>
<label style="%s">رقم الجوال<input name="phone" type="tel" inputmode="tel" autocomplete="tel" dir="ltr" placeholder="05XXXXXXXX" required style="%s; text-align: right"></label>
<div style="display: flex; flex-wrap: wrap; gap: 18px">
<label style="flex: 1 1 160px; %s">نوع العقار<select name="type" style="%s"><option>سكني</option><option>تجاري</option><option>صناعي</option><option>أرض</option><option>غير ذلك</option></select></label>
<label style="flex: 1 1 160px; %s">الغرض<select name="purpose" style="%s"><option>بيع أو شراء</option><option>تمويل</option><option>تقسيم تركة</option><option>قوائم مالية</option><option>غير ذلك</option></select></label>
</div>
<label style="%s">المدينة والحي<input name="city" type="text" style="%s"></label>
%s<button type="submit" class="btn" style="font: inherit; font-weight: 700; font-size: 18px; background: #271A34; color: #F6F8F7; border: 0; border-radius: 999px; height: 60px; cursor: pointer">اطلب عرض السعر</button>
<p style="margin: 0; font-size: 14px; color: #3A354C; text-align: center">لا التزام عليك قبل موافقتك على العرض. رقمك للتواصل بخصوص طلبك فقط.</p>
</form>
''' % (bg, LABEL, FIELD, LABEL, FIELD, LABEL, FIELD, LABEL, FIELD, LABEL, FIELD, extra)


def cta_panel(mint=False):
    bg, fg, soft, small = (('#A7D0CA', '#271A34', '#271A34', '#271A34') if mint else (GRAD2, '#F6F8F7', '#E8EAE9', '#CBE5E2'))
    btn = 'background: #271A34; color: #F6F8F7' if mint else 'background: #8DC2B8; color: #271A34'
    return '''<section class="wrap gap">
<div class="in%s" style="background: %s; color: %s; border-radius: 32px; box-sizing: border-box; text-align: start; padding: clamp(40px,6vw,84px) clamp(24px,5vw,72px); display: flex; flex-direction: column; align-items: flex-start; gap: 22px">
<h2 class="serif h2" style="max-width: 720px">أرسل بيانات عقارك ونرسل لك عرض السعر</h2>
<p style="margin: 0; font-size: 18px; color: %s; max-width: 520px">نتواصل معك خلال [المدة] وقت الدوام. لا التزام عليك قبل موافقتك على العرض.</p>
<a class="btn" href="%s" style="%s; padding: 17px 40px; border-radius: 999px; font-weight: 700; font-size: 17px; margin-top: 6px">اطلب عرض السعر</a>
<div style="font-size: 14px; color: %s">%s</div>
</div>
</section>
''' % ('' if mint else ' onDark', bg, fg, soft, REQ, btn, small, LIC)


def numbers(extra_top=''):
    stat = lambda t: '<div style="display: flex; flex-direction: column; gap: 6px"><div class="serif" style="font-size: clamp(34px,4vw,56px); color: #8DC2B8; line-height: 1.3">[العدد]</div><div style="font-size: 17px; color: #E8EAE9">%s</div></div>\n' % t
    return '''<div class="in" style="width: 100%%; background: %s; color: #F6F8F7; border-radius: 32px; box-sizing: border-box; text-align: center; padding: clamp(36px,6vw,80px); display: flex; flex-direction: column; gap: clamp(32px,4.4vw,56px)">
<h2 class="serif h2">رواسخ بالأرقام</h2>
<div class="g4 stats" style="gap: 36px 32px">
%s</div>
<div style="font-size: 16px; color: #CBE5E2">تقييمنا في قوقل: [الرقم] من 5، من [العدد] تقييمًا</div>
</div>
''' % (GRAD2, stat('تقرير تقييم') + stat('سنة خبرة') + stat('مقيّم معتمد') + stat('مدينة نخدمها'))


PURPOSES = [
    ('بيع أو شراء', 'تدخل التفاوض وأنت تعرف القيمة السوقية للعقار، ومعك تقرير تستند إليه.'),
    ('تمويل عقاري', 'قيمة العقار لطلب تمويل أو رهن. ونوضّح لك إن كانت الجهة تشترط مقيّمًا من قائمتها.'),
    ('تقسيم تركة', 'قيمة مستقلة لكل عقار في التركة، تكون أساسًا للقسمة بين الورثة.'),
    ('قوائم مالية', 'تقييم عقارات المنشأة لأغراض القوائم المالية والتقارير الدورية.'),
]


def purposes(card_bg):
    icons = [IC_SALE, IC_LOAN, IC_SPLIT, IC_BOOKS]
    return ''.join('<div class="card pc" style="background: %s">%s<h3 class="h3">%s</h3><p class="txt">%s</p></div>\n' % (card_bg, icons[n], t, d) for n, (t, d) in enumerate(PURPOSES))


MOCK_ROW = '<div style="display: flex; justify-content: space-between; align-items: center; gap: 16px; padding: 13px 0; border-top: 1px solid #D9DDDB; font-size: 15px"><span style="color: #3A354C">%s</span><span style="width: %dpx; height: 10px; border-radius: 5px; background: #CBE5E2"></span></div>\n'


def mock(style):
    rows = ''.join(MOCK_ROW % r for r in [('نوع العقار', 96), ('الغرض من التقييم', 72), ('المساحة والموقع', 120), ('أسلوب التقييم', 84)])
    return '''<div style="background: #F6F8F7; color: #271A34; padding: 28px; display: flex; flex-direction: column; gap: 22px; box-sizing: border-box; text-align: start; border-radius: 22px; %s">
<div style="display: flex; align-items: center; justify-content: space-between; gap: 16px">
<div class="serif" style="font-size: 24px; line-height: 1.3">تقرير تقييم عقاري</div>
<img src="%s" alt="" style="height: 40px; width: auto">
</div>
<div style="display: flex; flex-direction: column">
%s</div>
<div style="background: #271A34; color: #F6F8F7; border-radius: 12px; padding: 18px 20px; display: flex; justify-content: space-between; align-items: center; gap: 16px">
<span style="font-size: 15px">القيمة السوقية</span>
<span style="width: 130px; height: 14px; border-radius: 7px; background: #8DC2B8"></span>
</div>
</div>
''' % (style, LOGO, rows)


def page(fname, title, body, height):
    return '''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<title>%s</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>%s</style>
</helmet>
<div class="root" dir="rtl" style="font-family: 'Thmanyah Sans', system-ui, sans-serif; color: #271A34; background: #F6F8F7; line-height: 1.75">

%s
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1440,"height":%d}}'>
class Component extends DCLogic {
renderVals() {
return {};
}
}
</script>
</body>
</html>
''' % (title, CSS, body, height)


# ---------------------------------------------------------------- home
# the three values beside a sample report: the chosen value lights the part of the report that proves it.
# On phones the report is hidden and the values are three slanted colour panels.
def val(t, d):
    first = t == 'الثبات'
    return '''<li%s><h3>%s</h3><p>%s</p></li>
''' % (' class="sel"' if first else '', t, d)


def values(items):
    return '''<div class="vr" data-live>
<ul>
%s</ul>
<div class="vr-s" aria-hidden="true"><div class="vr-p">
<div class="vr-h"><span>تقرير تقييم عقاري</span><img src="/_blob/77c06de5c83f44086a653978dd0e9367" alt=""></div>
<div class="vr-z sel"><div class="vr-c"><span>بيانات العقار</span><span>المعاينة</span><span>تحليل السوق</span><span>الأسلوب</span><span>القيمة</span><span>الافتراضات</span></div></div>
<div class="vr-z"><div class="vr-2"><div><small>المعاينة</small><img src="assets/report-villa.webp" alt="" width="560" height="279" loading="lazy"></div><div><small>بيانات السوق</small><div class="vr-b"><i style="height: 52%%"></i><i style="height: 74%%"></i><i style="height: 66%%"></i><i style="height: 88%%"></i><i style="height: 60%%"></i></div></div></div></div>
<div class="vr-z"><div class="vr-v"><span>القيمة السوقية</span><span>[القيمة] ريال</span></div></div>
</div></div>
</div>
''' % ''.join(val(t, d) for t, d in items)


def home():
    cell = 'box-sizing: border-box; border-radius: 24px; padding: clamp(28px,3vw,44px); display: flex; flex-direction: column; justify-content: space-between; gap: 40px'
    ct = lambda t, d, c: '<span style="display: flex; flex-direction: column; gap: 8px"><span class="serif" style="font-size: clamp(22px,2.2vw,30px); line-height: 1.4">%s</span><span style="font-size: 17px; color: %s; max-width: 440px">%s</span></span>' % (t, c, d)
    step = lambda n, ic, t, d: '<li style="--n: %d">%s%s<div class="tx"><h3 class="h3">%s</h3><p class="txt">%s</p></div></li>\n' % (n, ic, '<span class="ln" aria-hidden="true"><b></b></span>' if n < 3 else '', t, d)
    slot = '<div data-picture-slot="contain" style="flex: none; width: clamp(150px,15vw,200px); height: 104px; background: #FFFFFF; border-radius: 20px; display: flex; align-items: center; justify-content: center; font-size: 14px; color: #3A354C">شعار شريك</div>\n'
    b = '<div class="hw" style="background: %s">\n%s' % (GRAD, header(HOME, '#request'))
    b += '''<section id="top" class="wrap onDark">
<div class="in hero">
<div class="hero-txt">
<h1 class="serif vt-title" style="margin: 0; font-size: clamp(38px,5.4vw,76px); line-height: 1.42">اعرف قيمة عقارك <span class="hl">قبل أن تقرّر</span></h1>
%s
<p style="margin: 0; font-size: clamp(17px,1.5vw,21px); color: #E8EAE9; max-width: 540px">تقييم للعقارات السكنية والتجارية والأراضي. نعاين العقار ونحلّل سوقه، ثم نسلّمك تقريرًا مكتوبًا يبيّن القيمة وطريقة حسابها.</p>
<div class="ctas" style="display: flex; gap: 14px; flex-wrap: wrap; width: 100%%; margin-top: 4px">
<a class="btn" href="#request" style="background: #8DC2B8; color: #271A34; padding: 17px 38px; border-radius: 999px; font-weight: 700; font-size: 17px">اطلب عرض السعر</a>
<a class="btn" href="#process" style="border: 2px solid #F6F8F7; color: #F6F8F7; padding: 15px 32px; border-radius: 999px; font-weight: 700; font-size: 17px">كيف يتم التقييم</a>
</div>
<div style="font-size: 15px; color: #F6F8F7; background: rgba(39,26,52,.5); border-radius: 999px; padding: 9px 22px; max-width: 100%%; box-sizing: border-box">%s</div>
</div>
</div>
</section>
</div>
<main class="vt-main">

''' % (SLANT, LIC)

    b += '''<section id="when" class="wrap gap">
<div class="in stack">
%s<div class="g4 pcs">
%s</div>
</div>
</section>

''' % (head('متى تحتاج إلى تقييم؟', 'اختر الحالة الأقرب لك.'), purposes('#FFFFFF'))

    svc = lambda n, t, en, d: '<a class="svci" href="%s"><span class="num">%s</span><span><span class="t">%s<span class="en" dir="ltr">%s</span></span><span class="d">%s</span></span></a>\n' % (SERV, n, t, en, d)
    b += '''<section id="services" class="wrap gap" style="background: #FFFFFF">
<div class="in">
<div class="svcp">
<h2 class="serif h2" style="position: relative">خدماتنا</h2>
<div class="svc">
%s</div>
<a href="%s" style="position: relative; align-self: flex-start; font-weight: 700; font-size: 17px; border-bottom: 2px solid #8DC2B8; padding: 10px 2px">تفاصيل الخدمات</a>
</div>
</div>
</section>

''' % (svc('01', 'التقييم العقاري', 'REAL ESTATE VALUATION', 'العقارات السكنية والتجارية والأراضي') + svc('02', 'التقييم الصناعي', 'INDUSTRIAL VALUATION', 'المصانع والمستودعات والأراضي الصناعية') + svc('03', 'الدراسات العقارية', 'STUDIES', 'دراسات السوق والجدوى وأفضل استخدام للأرض') + svc('04', 'الاستشارات العقارية', 'ADVISORY', 'رأي مهني قبل البيع أو الشراء أو التطوير'), SERV)

    b += '''<section id="process" class="wrap gap">
<div class="in stack">
%s<ol class="steps" data-live>
%s</ol>
<a class="btn dup" href="#request" style="align-self: flex-start; background: #271A34; color: #F6F8F7; padding: 17px 38px; border-radius: 999px; font-weight: 700; font-size: 17px">اطلب عرض السعر</a>
</div>
</section>

''' % (head('خطوات التقييم', 'من طلبك إلى استلام التقرير.'),
       step(0, IC_SEND, 'ترسل الطلب', 'بيانات العقار والغرض من التقييم.') + step(1, IC_OFFER, 'تستلم عرض السعر', 'نراجع المستندات ونحدّد السعر والمدة.') + step(2, IC_LOOK, 'نعاين ونحلّل', 'معاينة العقار وتحليل بيانات السوق المحيط.') + step(3, IC_DONE, 'تستلم التقرير', 'تقرير مكتوب يوضّح القيمة وأساسها.'))

    b += '''<section id="about" class="wrap gap" style="background: #FFFFFF">
<div class="in stack" style="gap: clamp(44px,5.4vw,76px)">
<p class="serif" style="margin: 0; font-size: clamp(22px,2.5vw,34px); line-height: 1.7; max-width: 880px; text-align: start">رواسخ علامة متخصصة في التقييم العقاري، تعتمد على الدقة والخبرة والموثوقية لتقدّم قيمة واضحة وقرارات مبنية على أسس موضوعية.</p>
%s<a href="%s" style="align-self: flex-start; font-weight: 700; font-size: 17px; border-bottom: 2px solid #8DC2B8; padding: 10px 2px">تعرّف على رواسخ</a>
</div>
</section>

''' % (values([('الثبات', 'منهجية واحدة موثّقة في كل تقرير، مهما كان حجم العقار.'), ('الموثوقية', 'رأي مهني مستقل يستند إلى بيانات السوق والمعاينة الفعلية.'), ('الدقة', 'قياس وتحليل يحدّدان القيمة كما هي، بلا مبالغة ولا تقدير عام.')]), ABOUT)

    b += '''<section class="wrap gap">
<div class="stack" style="gap: clamp(56px,7vw,96px)">
%s<div id="partners" class="stack">
<div class="in" style="width: 100%%">%s</div>
<div class="mq"><div class="mq-t">
<div class="mq-g">
%s</div>
<div class="mq-g" aria-hidden="true">
%s</div>
</div></div>
</div>
</div>
</section>

''' % (numbers(), head('شركاؤنا'), slot * 12, slot * 12)

    b += '''<section id="faq" class="wrap gap" style="background: #FFFFFF">
<div class="in stack">
%s%s</div>
</section>

''' % (head('الأسئلة الشائعة'), faq([FAQ_COST, FAQ_TIME, FAQ_DOCS, FAQ_GUAR, FAQ_BANK, FAQ_CITY]))

    b += '''<section id="request" class="wrap gap">
<div class="in g2" style="background: #A7D0CA; border-radius: 32px; box-sizing: border-box; padding: clamp(24px,5vw,68px); gap: 32px clamp(32px,5vw,68px); align-items: start">
<div style="min-width: 0; display: flex; flex-direction: column; gap: 18px">
<h2 class="serif h2">اطلب تقييم عقارك</h2>
<p style="margin: 0; font-size: 19px; max-width: 460px">أرسل بيانات العقار، ونتواصل معك خلال [المدة] وقت الدوام بعرض السعر ومدة التنفيذ.</p>
<p style="margin: 0; font-size: 15px">%s</p>
<p style="margin: 0; font-size: 15px">%s</p>
</div>
%s</div>
</section>

''' % (LIC, CR, form('#F6F8F7'))
    return b + '</main>\n' + footer(HOME) + mbar('#request')


# ---------------------------------------------------------------- services
def services():
    def row(n, icon, title, lead, kinds, bg, onDark=False):
        col = '#E8EAE9' if onDark else '#3A354C'
        pills = ''.join('<span class="pill"%s>%s</span>' % (' style="background: #F0F2F1"' if bg == '#FFFFFF' else '', k) for k in kinds)
        btn = ('background: #8DC2B8; color: #271A34' if onDark else 'background: #271A34; color: #F6F8F7')
        return '''<article class="scard%s" data-live style="--n: %d; background: %s%s">
%s
<h3 class="serif">%s</h3>
<p style="color: %s">%s</p>
<div class="kinds">%s</div>
<a class="btn" href="%s" style="%s">اطلب عرض السعر</a>
</article>
''' % (' onDark' if onDark else '', n, bg, '; color: #F6F8F7' if onDark else '', icon, title, col, lead, pills, REQ, btn)
    item = lambda t, d: '<div style="padding: 20px 0; border-top: 1px solid #D9DDDB"><h3 class="h3">%s</h3><p class="txt" style="margin-top: 4px">%s</p></div>\n' % (t, d)
    b = band(SERV, REQ, 'خدمات التقييم والدراسات العقارية', 'تقييم عقاري وصناعي، ودراسات واستشارات عقارية. اختر الخدمة الأقرب لحاجتك واطلب عرض السعر.')
    b += '''<section id="types" class="wrap gap">
<div class="in railh">
%s<div class="arr" hidden>
<button type="button" data-go="-1" aria-label="الخدمة السابقة"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"></path></svg></button>
<button type="button" data-go="1" aria-label="الخدمة التالية"><svg aria-hidden="true" viewBox="0 0 24 24"><path d="M19 12H5M11 6l-6 6 6 6"></path></svg></button>
</div>
</div>
<div class="rail" tabindex="0" role="region" aria-label="خدماتنا">
%s%s%s%s</div>
</section>

''' % (head('خدماتنا'),
       row(0, IC_LOOK, 'التقييم العقاري', 'نعاين العقار ونقارنه بعقارات مشابهة في الحي نفسه. والعقار المؤجَّر ندرس عقوده ودخله، والأرض نراجع نظام البناء المسموح فيها.', ['فيلا', 'شقة', 'عمارة', 'محل', 'مكتب', 'مجمع تجاري', 'أرض'], '#271A34', True),
       row(1, IC_PLANT, 'التقييم الصناعي', 'نقيّم العقار الصناعي بأرضه ومبانيه، مع مراعاة موقعه من الطرق والخدمات واستخدامه المرخَّص.', ['مصنع', 'مستودع', 'ورشة', 'أرض صناعية'], '#A7D0CA'),
       row(2, IC_STUDY, 'الدراسات العقارية', 'قبل أن تبني أو تشتري أرضًا، ندرس لك السوق المحيط والطلب المتوقع، ونبيّن أي استخدام يعطي الأرض أعلى قيمة.', ['دراسة سوق', 'دراسة جدوى', 'أعلى وأفضل استخدام'], '#FFFFFF'),
       row(3, IC_ADVICE, 'الاستشارات العقارية', 'تعرض علينا القرار الذي أمامك، ونعطيك رأيًا مهنيًا مكتوبًا مبنيًا على أرقام السوق.', ['بيع أو شراء', 'تطوير', 'إدارة محفظة عقارية'], '#CBE5E2'))

    b += '''<section id="purposes" class="wrap gap" style="background: #FFFFFF">
<div class="in stack">
%s<div class="g4 pcs">
%s</div>
</div>
</section>

''' % (head('بحسب الغرض من التقييم', 'الغرض يحدّد أساس القيمة، لذلك نسألك عنه قبل أن نبدأ.'), purposes('#F6F8F7'))

    b += '''<section id="report" class="wrap gap">
<div class="in stack">
%s<div class="split split7">
<div style="border-bottom: 1px solid #D9DDDB">
%s</div>
%s</div>
</div>
</section>

''' % (head('ماذا يحتوي التقرير', 'ستة أقسام تجدها في كل تقرير.'),
       item('بيانات العقار', 'الموقع والمساحة والوصف ونظام البناء.') + item('المعاينة', 'ما شاهده المقيّم في الموقع، مع الصور.') + item('تحليل السوق', 'العقارات والصفقات التي قارنّا بها.') + item('أسلوب التقييم', 'الأسلوب المستخدم وسبب اختياره.') + item('القيمة', 'الرقم النهائي وأساس القيمة وتاريخ التقييم.') + item('الافتراضات والقيود', 'ما بُني عليه التقييم وحدود استخدامه.'),
       mock('width: 100%; background: #FFFFFF; box-shadow: 0 24px 48px rgba(39,26,52,.12)').replace('background: #F6F8F7; color: #271A34;', 'color: #271A34;', 1))
    return b + cta_panel().replace('class="wrap gap"', 'class="wrap gap" style="padding-top: 0"', 1) + '</main>\n' + footer(SERV) + mbar(REQ)


# ---------------------------------------------------------------- about
def about():
    meth = lambda t, d, f: '<div class="card" style="background: #FFFFFF"><h3 class="h3">%s</h3><p class="txt">%s</p><p style="margin: 6px 0 0; font-size: 15px; font-weight: 500; border-top: 1px solid #D9DDDB; padding-top: 14px">%s</p></div>\n' % (t, d, f)
    rowkv = lambda k, v: '<div style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 6px 24px; padding: 18px 0; border-top: 1px solid #D9DDDB; font-size: 17px"><span style="color: #3A354C">%s</span><span style="font-weight: 700">%s</span></div>\n' % (k, v)
    b = band(ABOUT, REQ, 'من نحن', 'رواسخ علامة متخصصة في التقييم العقاري، تعتمد على الدقة والخبرة والموثوقية لتقدّم قيمة واضحة وقرارات مبنية على أسس موضوعية.')
    b += '''<section class="wrap gap">
<div class="in" style="display: flex; justify-content: flex-start">
<p class="serif" style="margin: 0; font-size: clamp(21px,2.3vw,31px); line-height: 1.8; max-width: 900px; text-align: start">أغلب من يطلب تقييمًا يقف أمام قرار كبير: بيع أو شراء أو تمويل أو قسمة بين ورثة. دورنا أن نعطيه قيمة مبنية على معاينة وبيانات سوق، ونشرح له كيف وصلنا إليها.</p>
</div>
</section>

<section id="values" class="wrap gap" style="background: #FFFFFF">
<div class="in stack">
%s%s</div>
</section>

<section id="methods" class="wrap gap">
<div class="in stack">
%s<div class="g3" style="gap: 20px">
%s</div>
</div>
</section>

<section id="licence" class="wrap gap" style="background: #FFFFFF">
<div class="in stack">
%s<div style="width: 100%%; max-width: 860px; align-self: flex-start; border-bottom: 1px solid #D9DDDB">
%s</div>
</div>
</section>

<section class="wrap gap" style="padding-bottom: 0">
%s</section>

''' % (head('قيمنا'),
       values([('الثبات', 'منهجية واحدة موثّقة في كل تقرير، مهما كان حجم العقار. ما نطبّقه على برج تجاري نطبّقه على شقة.'), ('الموثوقية', 'رأي مهني مستقل يستند إلى بيانات السوق والمعاينة الفعلية، ولا يتأثر بالقيمة التي يتمناها أي طرف.'), ('الدقة', 'قياس وتحليل يحدّدان القيمة كما هي، بلا مبالغة ولا تقدير عام. وكل رقم في التقرير له مصدر.')]),
       head('أساليب التقييم', 'نختار الأسلوب بحسب نوع العقار والغرض، ونذكره في التقرير.'),
       meth('أسلوب السوق', 'نقارن العقار بعقارات مشابهة بيعت أو عُرضت حديثًا، ونعدّل الفروق بينها.', 'يناسب الأراضي والعقارات السكنية') + meth('أسلوب الدخل', 'نحسب القيمة من الدخل الذي يحقّقه العقار أو يمكن أن يحقّقه.', 'يناسب العقارات المؤجَّرة والتجارية') + meth('أسلوب التكلفة', 'نحسب تكلفة إنشاء مبنى مماثل اليوم، ونطرح منها الإهلاك، ونضيف قيمة الأرض.', 'يناسب المباني الجديدة والخاصة'),
       head('التراخيص والاعتمادات'),
       rowkv('ترخيص الهيئة السعودية للمقيّمين المعتمدين', '[رقم الترخيص]') + rowkv('فرع التقييم', 'العقار') + rowkv('السجل التجاري', '[رقم السجل]') + rowkv('العنوان', '[العنوان]'),
       numbers())
    return b + cta_panel(mint=True) + '</main>\n' + footer(ABOUT) + mbar(REQ)


# ---------------------------------------------------------------- request
def request():
    nxt = lambda n, t: '<li style="display: flex; gap: 14px; align-items: flex-start; font-size: 17px"><span class="serif" style="flex: none; width: 34px; height: 34px; border-radius: 999px; background: #CBE5E2; display: flex; align-items: center; justify-content: center; font-size: 16px">%d</span><span style="padding-top: 2px">%s</span></li>\n' % (n, t)
    kv = lambda k, v: '<div style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 4px 20px; padding: 14px 0; border-top: 1px solid #D9DDDB; font-size: 16.5px"><span style="color: #3A354C">%s</span><span style="font-weight: 700">%s</span></div>\n' % (k, v)
    b = band(REQ, '#form', 'اطلب تقييم عقارك', 'أرسل بيانات العقار، ونعود إليك بعرض السعر ومدة التنفيذ خلال [المدة] وقت الدوام.')
    b += '''<section class="wrap gap">
<div class="in g2" style="gap: 40px clamp(32px,5vw,72px); align-items: start">
%s<div style="min-width: 0; display: flex; flex-direction: column; gap: clamp(32px,4vw,48px)">
<div style="display: flex; flex-direction: column; gap: 18px">
<h2 class="serif" style="margin: 0; font-size: clamp(22px,2.2vw,28px); line-height: 1.4">بعد إرسال الطلب</h2>
<ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 14px">
%s</ol>
</div>
<div style="display: flex; flex-direction: column; gap: 10px">
<h2 class="serif" style="margin: 0 0 8px; font-size: clamp(22px,2.2vw,28px); line-height: 1.4">التواصل المباشر</h2>
<div style="border-bottom: 1px solid #D9DDDB">
%s</div>
</div>
<div style="font-size: 15px; color: #3A354C; display: flex; flex-direction: column; gap: 4px">
<span>%s</span>
<span>%s</span>
</div>
</div>
</div>
</section>

<section id="faq" class="wrap gap" style="background: #FFFFFF">
<div class="in stack">
%s%s</div>
</section>

''' % (form('#FFFFFF', notes=True),
       nxt(1, 'نراجع بيانات عقارك.') + nxt(2, 'نتصل بك خلال [المدة] وقت الدوام.') + nxt(3, 'نرسل عرض السعر ومدة التنفيذ مكتوبين، والقرار لك.'),
       kv('الهاتف', '[رقم الهاتف]') + kv('البريد الإلكتروني', '[البريد الإلكتروني]') + kv('العنوان', '[العنوان]') + kv('أوقات العمل', 'الأحد إلى الخميس، [ساعات العمل]'),
       LIC, CR, head('قبل أن ترسل'), faq([FAQ_COST, FAQ_TIME, FAQ_DOCS, FAQ_GUAR]))
    return b + '</main>\n' + footer(REQ)


PAGES = [(HOME, 'رواسخ - الصفحة الرئيسية', home), (SERV, 'رواسخ - خدماتنا', services), (ABOUT, 'رواسخ - من نحن', about), (REQ, 'رواسخ - اطلب تقييم', request)]

if __name__ == '__main__':
    # Writes the canvas (.dc.html) version used for the design preview.
    os.makedirs(OUT, exist_ok=True)
    heights = dict(a.split('=') for a in sys.argv[1:])
    for f, t, fn in PAGES:
        with open(os.path.join(OUT, f), 'w', encoding='utf-8') as fh:
            fh.write(page(f, t, fn(), int(heights.get(f, 6000))))
        print(f, os.path.getsize(os.path.join(OUT, f)))
