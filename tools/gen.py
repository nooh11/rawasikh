# -*- coding: utf-8 -*-
"""Builds the four Rawasikh pages from shared parts so header, footer and styles stay identical."""
import os, sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'project')
HOME, SERV, ABOUT, REQ = 'Main.dc.html', 'Services.dc.html', 'About.dc.html', 'Request.dc.html'
LOGO = '/_blob/77c06de5c83f44086a653978dd0e9367'
LOGO_W = '/_blob/f56654bd62b4f2e931846d3fd7a05251'
GRAD = 'linear-gradient(120deg, #271A34 0%, #332B45 35%, #4F747A 70%, #8DC2B8 104%)'
GRAD2 = 'linear-gradient(235deg, #271A34 0%, #302840 45%, #47606B 85%, #6FA39C 120%)'
GLASS = 'assets/glass.webp'
LIC = 'ترخيص الهيئة السعودية للمقيّمين المعتمدين رقم [رقم الترخيص]'
CR = 'سجل تجاري رقم [رقم السجل]'

CSS = '''
@font-face{font-family:"Thmanyah Sans";font-weight:400;font-display:swap;src:url(/_blob/5830a9e9f7064d341d3e9f31d737a72e) format("woff2")}
@font-face{font-family:"Thmanyah Sans";font-weight:500;font-display:swap;src:url(/_blob/e6a00d7c26175acecd40cf93bcbc7784) format("woff2")}
@font-face{font-family:"Thmanyah Sans";font-weight:700;font-display:swap;src:url(/_blob/135146db2b4396a046d17b27f487cf85) format("woff2")}
html{scroll-behavior:smooth}
body{margin:0;background:#F6F8F7}
a{color:#271A34;text-decoration:none}a:hover{color:#3A354C}
a:focus-visible{outline:3px solid #8DC2B8;outline-offset:3px}
.onDark a{color:#F6F8F7}.onDark a:hover{color:#A7D0CA}
.btn{transition:transform .15s}.btn:hover{transform:translateY(-2px)}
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
.g6{display:grid;grid-template-columns:repeat(6,minmax(0,1fr))}
.bento{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:20px}
.s7{grid-column:span 7}.s5{grid-column:span 5}
.cell{min-height:280px}
.srow{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,6fr) auto;gap:clamp(24px,3.4vw,56px);align-items:center}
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
.hero{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:clamp(24px,4vw,56px);min-height:clamp(560px,48vw,760px)}
.hero-txt{display:flex;flex-direction:column;align-items:flex-start;gap:22px;align-self:center;padding-block:clamp(40px,6vw,88px);color:#F6F8F7}
.hero-txt>*{animation:rise .9s cubic-bezier(.22,.8,.2,1) both}
.hero-txt>:nth-child(2){animation-delay:.08s}.hero-txt>:nth-child(3){animation-delay:.16s}.hero-txt>:nth-child(4){animation-delay:.24s}.hero-txt>:nth-child(5){animation-delay:.32s}
.hl{background:#8DC2B8;color:#271A34;padding:0 .22em;box-decoration-break:clone;-webkit-box-decoration-break:clone;white-space:nowrap}
.hero-art{position:relative;min-height:440px}
.pat{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:left top;opacity:.75;-webkit-mask-image:linear-gradient(to right,#000 30%,transparent 96%),linear-gradient(to bottom,#000 38%,transparent 64%);mask-image:linear-gradient(to right,#000 30%,transparent 96%),linear-gradient(to bottom,#000 38%,transparent 64%);-webkit-mask-composite:source-in;mask-composite:intersect;animation:bldg 1.4s .1s cubic-bezier(.22,.8,.2,1) both}
.dia{position:absolute;left:0;bottom:clamp(24px,4vw,56px);width:min(62%,360px);height:auto;animation:rise 1s .45s cubic-bezier(.22,.8,.2,1) both}
.tri{position:absolute;display:block;animation:tri 1.1s cubic-bezier(.22,.8,.2,1) both}
.t1{inset:10% 2% 0 8%;background:#8DC2B8;clip-path:polygon(100% 0,100% 100%,0 100%)}
.t2{width:24%;aspect-ratio:1;top:12%;left:0;background:#4F747A;clip-path:polygon(0 0,100% 0,0 100%);animation-delay:.15s}
.t3{width:13%;aspect-ratio:1;bottom:12%;right:-2%;background:#CBE5E2;clip-path:polygon(0 0,100% 100%,0 100%);animation-delay:.3s}
@keyframes rise{from{opacity:0;transform:translateY(28px)}}
@keyframes bldg{from{opacity:0;transform:translateY(70px)}}
@keyframes tri{from{opacity:0;transform:scale(.82) translateY(30px)}}
.svcp{position:relative;overflow:hidden;background:#F6F8F7;border-radius:32px;padding:clamp(28px,5vw,72px);display:flex;flex-direction:column;gap:clamp(32px,4vw,56px)}
.svcp .wm{position:absolute;left:-4%;top:50%;width:56%;translate:0 -50%;opacity:.05;pointer-events:none}
.svc{position:relative;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(28px,3.4vw,52px) clamp(24px,4vw,64px)}
.svci{display:flex;align-items:flex-start;gap:18px;width:100%;box-sizing:border-box}
.svci:nth-child(even){margin-top:clamp(28px,4vw,60px)}
.svci .num{flex:none;width:64px;height:64px;display:flex;align-items:center;justify-content:center;background:#271A34;color:#F6F8F7;font-weight:700;font-size:26px;line-height:1;transition:background .3s,color .3s,transform .3s cubic-bezier(.22,.8,.2,1)}
.svci:hover .num{background:#8DC2B8;color:#271A34;transform:translateY(-4px)}
.svci .t{display:block;font-weight:700;font-size:clamp(20px,2vw,27px);line-height:1.45}
.svci .en{font-size:.62em;font-weight:700;letter-spacing:.08em;color:#4F747A;margin:0;white-space:nowrap;display:block;text-align:right}
.svci .d{display:block;font-size:16.5px;color:#3A354C;margin-top:2px}
.rv{opacity:0;transform:translateY(30px);transition:opacity .8s cubic-bezier(.22,.8,.2,1),transform .8s cubic-bezier(.22,.8,.2,1);transition-delay:calc(var(--i,0)*90ms)}
.rv.in{opacity:1;transform:none}
@view-transition{navigation:auto}
.vt-logo{view-transition-name:logo}.vt-cta{view-transition-name:cta}.vt-title{view-transition-name:title}.vt-main{view-transition-name:main}
::view-transition-group(*){animation-duration:.6s;animation-timing-function:cubic-bezier(.22,.8,.2,1)}
::view-transition-old(root),::view-transition-new(root){animation-duration:.5s}
::view-transition-old(main){animation:vtout .32s cubic-bezier(.4,0,1,1) both}
::view-transition-new(main){animation:vtin .6s .12s cubic-bezier(.22,.8,.2,1) both}
@keyframes vtout{to{opacity:0;transform:translateY(-18px)}}
@keyframes vtin{from{opacity:0;transform:translateY(34px)}}
.mbar{display:none}
@media(max-width:1100px){.g6{grid-template-columns:repeat(3,minmax(0,1fr))}.g4{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:900px){.g3,.g2,.split,.split7,.srow,.hero,.svc{grid-template-columns:minmax(0,1fr)}.svci:nth-child(even){margin-top:0}.hero{min-height:0}.hero-txt{padding-bottom:8px}.hero-art{min-height:300px}.srow .btn{text-align:center}.s7,.s5{grid-column:1/-1}.cell{min-height:200px}
.nav,.hcta{display:none!important}.mnav{display:block}
.mbar{display:block;position:fixed;inset-inline:0;bottom:0;z-index:20;padding:12px 20px calc(12px + env(safe-area-inset-bottom));background:#FFFFFF;box-shadow:0 -8px 24px rgba(39,26,52,.12)}
.root:has(form :focus) .mbar{display:none}
.foot{padding-bottom:104px!important}}
@media(max-width:520px){.g6{grid-template-columns:repeat(2,minmax(0,1fr))}.ctas a{flex:1 1 100%}.g4{grid-template-columns:minmax(0,1fr)}.g4.stats{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:520px){.svci .num{width:54px;height:54px;font-size:22px}.svci .en{display:block;margin:0;text-align:right}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.btn,a.cell,.svci .num{transition:none}.rv{opacity:1;transform:none;transition:none}.hero-txt>*,.pat,.dia{animation:none}::view-transition-group(*),::view-transition-old(*),::view-transition-new(*){animation:none!important}}
'''

NAV = [(HOME, 'الرئيسية'), (SERV, 'خدماتنا'), (ABOUT, 'من نحن'), (REQ, 'تواصل معنا')]
SLANT = '<svg aria-hidden="true" width="200" height="18" viewBox="0 0 220 20"><polygon points="0,17 218,0 214,7 14,20" fill="#8DC2B8"></polygon></svg>'
DIAMOND = '<svg aria-hidden="true" width="22" height="22" viewBox="0 0 22 22"><rect x="4" y="4" width="14" height="14" rx="2" fill="#8DC2B8" transform="rotate(45 11 11)"></rect></svg>'
PLUS = '<svg class="pm" aria-hidden="true" width="20" height="20" viewBox="0 0 20 20" style="flex: none; transition: transform .2s"><path d="M10 3v14M3 10h14" stroke="#271A34" stroke-width="2" fill="none"></path></svg>'
IC_HOME = '<svg aria-hidden="true" width="56" height="56" viewBox="0 0 56 56" fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round"><path d="M8 26L28 9l20 17v21H8z"></path><path d="M22 47V33h12v14"></path></svg>'
IC_COM = '<svg aria-hidden="true" width="56" height="56" viewBox="0 0 56 56" fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round"><path d="M12 47V11h20v36M32 23h12v24M8 47h40"></path><path d="M19 19h6M19 27h6M19 35h6"></path></svg>'
IC_LAND = '<svg aria-hidden="true" width="56" height="56" viewBox="0 0 56 56" fill="none" stroke="%s" stroke-width="2" stroke-linejoin="round"><path d="M8 40l14-24 26 6-8 26z"></path><path d="M8 40l32 8" stroke="#8DC2B8"></path></svg>'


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
    return '''<div id="top" style="background: %s">
%s<section class="wrap onDark" style="padding-block: clamp(48px,6vw,84px) clamp(56px,7vw,100px)">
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
    out = '<div style="width: 100%; max-width: 860px; align-self: center; border-top: 1px solid #D9DDDB">\n'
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
    ('تمويل عقاري', 'تحتاج قيمة العقار لطلب تمويل أو رهن. ونوضّح لك أولًا إن كانت جهة التمويل تشترط مقيّمًا من قائمتها.'),
    ('تقسيم تركة', 'قيمة مستقلة لكل عقار في التركة، تكون أساسًا للقسمة بين الورثة.'),
    ('قوائم مالية', 'تقييم عقارات المنشأة لأغراض القوائم المالية والتقارير الدورية.'),
]


def purposes(card_bg):
    return ''.join('<div class="card" style="background: %s">%s<h3 class="h3">%s</h3><p class="txt">%s</p></div>\n' % (card_bg, DIAMOND, t, d) for t, d in PURPOSES)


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
def home():
    cell = 'box-sizing: border-box; border-radius: 24px; padding: clamp(28px,3vw,44px); display: flex; flex-direction: column; justify-content: space-between; gap: 40px'
    ct = lambda t, d, c: '<span style="display: flex; flex-direction: column; gap: 8px"><span class="serif" style="font-size: clamp(22px,2.2vw,30px); line-height: 1.4">%s</span><span style="font-size: 17px; color: %s; max-width: 440px">%s</span></span>' % (t, c, d)
    step = lambda n, t, d: '<div style="display: flex; flex-direction: column; gap: 10px"><div class="serif" style="font-size: 60px; line-height: 1; color: #8DC2B8">%d</div><div style="height: 2px; background: #271A34; margin: 12px 0 8px"></div><h3 class="h3">%s</h3><p class="txt">%s</p></div>\n' % (n, t, d)
    promise = lambda t: '<li style="display: flex; gap: 12px; align-items: flex-start; font-size: 17px"><span style="flex: none; margin-top: 4px">%s</span><span>%s</span></li>\n' % (DIAMOND, t)
    val = lambda t, d: '<div style="display: flex; flex-direction: column; align-items: flex-start; text-align: start; gap: 12px">%s<h3 class="h3">%s</h3><p class="txt" style="max-width: 320px">%s</p></div>\n' % (DIAMOND, t, d)
    slot = '<div data-picture-slot="contain" style="height: 104px; background: #FFFFFF; border-radius: 20px; display: flex; align-items: center; justify-content: center; font-size: 14px; color: #3A354C">شعار شريك</div>\n'
    b = '<div style="background: %s; overflow: hidden">\n%s' % (GRAD, header(HOME, '#request'))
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
<div class="hero-art" aria-hidden="true">
<img class="pat" src="assets/pattern-slants.webp" alt="" width="940" height="1240">
<img class="dia" src="assets/pattern-diamonds.webp" alt="" width="846" height="406">
</div>
</div>
</section>
</div>
<main class="vt-main">

''' % (SLANT, LIC)

    b += '''<section id="when" class="wrap gap">
<div class="in stack">
%s<div class="g4" style="gap: 20px">
%s</div>
</div>
</section>

''' % (head('متى تحتاج إلى تقييم؟', 'اختر الحالة الأقرب لك.'), purposes('#FFFFFF'))

    svc = lambda n, t, en, d: '<a class="svci" href="%s"><span class="num">%s</span><span><span class="t">%s<span class="en" dir="ltr">%s</span></span><span class="d">%s</span></span></a>\n' % (SERV, n, t, en, d)
    b += '''<section id="services" class="wrap gap" style="background: #FFFFFF">
<div class="in">
<div class="svcp">
<img class="wm" src="%s" alt="">
<h2 class="serif h2" style="position: relative">خدماتنا</h2>
<div class="svc">
%s</div>
<a href="%s" style="position: relative; align-self: flex-start; font-weight: 700; font-size: 17px; border-bottom: 2px solid #8DC2B8; padding: 10px 2px">تفاصيل الخدمات</a>
</div>
</div>
</section>

''' % (LOGO, svc('01', 'التقييم العقاري', 'REAL ESTATE VALUATION', 'العقارات السكنية والتجارية والأراضي') + svc('02', 'التقييم الصناعي', 'INDUSTRIAL VALUATION', 'المصانع والمستودعات والأراضي الصناعية') + svc('03', 'الدراسات العقارية', 'STUDIES', 'دراسات السوق والجدوى وأفضل استخدام للأرض') + svc('04', 'الاستشارات العقارية', 'ADVISORY', 'رأي مهني قبل البيع أو الشراء أو التطوير'), SERV)

    b += '''<section id="process" class="wrap gap">
<div class="in stack">
%s<div class="g4" style="gap: 40px 32px">
%s</div>
<div class="split" style="background: #FFFFFF; border-radius: 24px; box-sizing: border-box; padding: clamp(26px,3.4vw,48px); align-items: center">
<div style="display: flex; flex-direction: column; gap: 10px">
<h3 class="serif" style="margin: 0; font-size: clamp(22px,2.2vw,30px); line-height: 1.4">ما نلتزم به</h3>
<p class="txt">تعرفه قبل أن تدفع أي مبلغ.</p>
</div>
<ul style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 14px">
%s</ul>
</div>
<a class="btn" href="#request" style="align-self: center; background: #271A34; color: #F6F8F7; padding: 17px 38px; border-radius: 999px; font-weight: 700; font-size: 17px">اطلب عرض السعر</a>
</div>
</section>

''' % (head('خطوات التقييم', 'من طلبك إلى استلام التقرير.'),
       step(1, 'ترسل الطلب', 'بيانات العقار والغرض من التقييم.') + step(2, 'تستلم عرض السعر', 'نراجع المستندات ونحدّد السعر والمدة.') + step(3, 'نعاين ونحلّل', 'معاينة العقار وتحليل بيانات السوق المحيط.') + step(4, 'تستلم التقرير', 'تقرير مكتوب يوضّح القيمة وأساسها.'),
       promise('السعر والمدة مكتوبان في العرض قبل أن نبدأ.') + promise('السعر في العرض شامل ضريبة القيمة المضافة.') + promise('مستنداتك تُستخدم للتقييم فقط.') + promise('التقييم رأي مستقل، لا يتأثر بالقيمة التي يتمناها أي طرف.'))

    b += '''<section id="about" class="wrap gap" style="background: #FFFFFF">
<div class="in stack" style="gap: clamp(44px,5.4vw,76px)">
<p class="serif" style="margin: 0; font-size: clamp(22px,2.5vw,34px); line-height: 1.7; max-width: 880px; text-align: start">رواسخ علامة متخصصة في التقييم العقاري، تعتمد على الدقة والخبرة والموثوقية لتقدّم قيمة واضحة وقرارات مبنية على أسس موضوعية.</p>
<div class="g3" style="gap: 36px 48px">
%s</div>
<a href="%s" style="align-self: center; font-weight: 700; font-size: 17px; border-bottom: 2px solid #8DC2B8; padding: 10px 2px">تعرّف على رواسخ</a>
</div>
</section>

''' % (val('الثبات', 'منهجية واحدة موثّقة في كل تقرير، مهما كان حجم العقار.') + val('الموثوقية', 'رأي مهني مستقل يستند إلى بيانات السوق والمعاينة الفعلية.') + val('الدقة', 'قياس وتحليل يحدّدان القيمة كما هي، بلا مبالغة ولا تقدير عام.'), ABOUT)

    b += '''<section class="wrap gap">
<div class="stack" style="gap: clamp(56px,7vw,96px)">
%s<div id="partners" class="in stack" style="width: 100%%">
%s<div class="g6" style="gap: 20px">
%s</div>
</div>
</div>
</section>

''' % (numbers(), head('شركاؤنا'), slot * 6)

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
    def row(icon, title, lead, kinds, bg, onDark=False):
        col = '#E8EAE9' if onDark else '#3A354C'
        pills = ''.join('<span class="pill"%s>%s</span>' % (' style="background: #F0F2F1"' if bg == '#FFFFFF' else '', k) for k in kinds)
        btn = ('background: #8DC2B8; color: #271A34' if onDark else 'background: #271A34; color: #F6F8F7')
        return '''<div class="srow%s" style="background: %s; %sborder-radius: 24px; box-sizing: border-box; padding: clamp(26px,3.6vw,52px)">
<div style="display: flex; flex-direction: column; gap: 14px; align-items: flex-start">
%s
<h3 class="serif" style="margin: 0; font-size: clamp(24px,2.4vw,32px); line-height: 1.4">%s</h3>
</div>
<div style="display: flex; flex-direction: column; gap: 18px; align-items: flex-start">
<p style="margin: 0; font-size: 18px; color: %s; max-width: 560px">%s</p>
<div style="display: flex; flex-wrap: wrap; gap: 10px; color: #271A34">%s</div>
</div>
<a class="btn" href="%s" style="%s; padding: 15px 30px; border-radius: 999px; font-weight: 700; font-size: 16px; white-space: nowrap">اطلب عرض السعر</a>
</div>
''' % (' onDark' if onDark else '', bg, 'color: #F6F8F7; ' if onDark else '', icon, title, col, lead, pills, REQ, btn)
    item = lambda t, d: '<div style="padding: 20px 0; border-top: 1px solid #D9DDDB"><h3 class="h3">%s</h3><p class="txt" style="margin-top: 4px">%s</p></div>\n' % (t, d)
    b = band(SERV, REQ, 'خدمات التقييم والدراسات العقارية', 'تقييم عقاري وصناعي، ودراسات واستشارات عقارية. اختر الخدمة الأقرب لحاجتك واطلب عرض السعر.')
    b += '''<section id="types" class="wrap gap">
<div class="in stack">
%s<div style="display: flex; flex-direction: column; gap: 20px">
%s%s%s%s</div>
</div>
</section>

''' % (head('خدماتنا'),
       row(IC_HOME % '#8DC2B8', 'التقييم العقاري', 'نعاين العقار ونقارنه بعقارات مشابهة في الحي نفسه. والعقار المؤجَّر ندرس عقوده ودخله، والأرض نراجع نظام البناء المسموح فيها.', ['فيلا', 'شقة', 'عمارة', 'محل', 'مكتب', 'مجمع تجاري', 'أرض'], '#271A34', True),
       row(IC_COM % '#271A34', 'التقييم الصناعي', 'نقيّم العقار الصناعي بأرضه ومبانيه، مع مراعاة موقعه من الطرق والخدمات واستخدامه المرخَّص.', ['مصنع', 'مستودع', 'ورشة', 'أرض صناعية'], '#A7D0CA'),
       row(IC_LAND % '#271A34', 'الدراسات العقارية', 'قبل أن تبني أو تشتري أرضًا، ندرس لك السوق المحيط والطلب المتوقع، ونبيّن أي استخدام يعطي الأرض أعلى قيمة.', ['دراسة سوق', 'دراسة جدوى', 'أعلى وأفضل استخدام'], '#FFFFFF'),
       row(IC_HOME % '#271A34', 'الاستشارات العقارية', 'تعرض علينا القرار الذي أمامك، ونعطيك رأيًا مهنيًا مكتوبًا مبنيًا على أرقام السوق.', ['بيع أو شراء', 'تطوير', 'إدارة محفظة عقارية'], '#CBE5E2'))

    b += '''<section id="purposes" class="wrap gap" style="background: #FFFFFF">
<div class="in stack">
%s<div class="g4" style="gap: 20px">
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
    val = lambda t, d: '<div class="card" style="background: #F6F8F7">%s<h3 class="h3">%s</h3><p class="txt">%s</p></div>\n' % (DIAMOND, t, d)
    meth = lambda t, d, f: '<div class="card" style="background: #FFFFFF"><h3 class="h3">%s</h3><p class="txt">%s</p><p style="margin: 6px 0 0; font-size: 15px; font-weight: 500; border-top: 1px solid #D9DDDB; padding-top: 14px">%s</p></div>\n' % (t, d, f)
    rowkv = lambda k, v: '<div style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 6px 24px; padding: 18px 0; border-top: 1px solid #D9DDDB; font-size: 17px"><span style="color: #3A354C">%s</span><span style="font-weight: 700">%s</span></div>\n' % (k, v)
    person = '<div class="card" style="background: #F6F8F7; align-items: center; text-align: center"><div data-picture-slot="cover" style="width: 112px; height: 112px; border-radius: 999px; background: #E8EAE9; display: flex; align-items: center; justify-content: center; font-size: 13px; color: #3A354C">صورة</div><h3 class="h3">[اسم المقيّم]</h3><p class="txt">[فئة العضوية ورقمها]</p></div>\n'
    b = band(ABOUT, REQ, 'من نحن', 'رواسخ علامة متخصصة في التقييم العقاري، تعتمد على الدقة والخبرة والموثوقية لتقدّم قيمة واضحة وقرارات مبنية على أسس موضوعية.')
    b += '''<section class="wrap gap">
<div class="in" style="display: flex; justify-content: center">
<p class="serif" style="margin: 0; font-size: clamp(21px,2.3vw,31px); line-height: 1.8; max-width: 900px; text-align: start">أغلب من يطلب تقييمًا يقف أمام قرار كبير: بيع أو شراء أو تمويل أو قسمة بين ورثة. دورنا أن نعطيه قيمة مبنية على معاينة وبيانات سوق، ونشرح له كيف وصلنا إليها.</p>
</div>
</section>

<section id="values" class="wrap gap" style="background: #FFFFFF">
<div class="in stack">
%s<div class="g3" style="gap: 20px">
%s</div>
</div>
</section>

<section id="methods" class="wrap gap">
<div class="in stack">
%s<div class="g3" style="gap: 20px">
%s</div>
</div>
</section>

<section id="licence" class="wrap gap" style="background: #FFFFFF">
<div class="in stack">
%s<div style="width: 100%%; max-width: 860px; align-self: center; border-bottom: 1px solid #D9DDDB">
%s</div>
</div>
</section>

<section id="team" class="wrap gap" style="background: #FFFFFF; padding-top: 0">
<div class="in stack">
%s<div class="g3" style="gap: 20px">
%s</div>
</div>
</section>

<section class="wrap gap" style="padding-bottom: 0">
%s</section>

''' % (head('قيمنا'),
       val('الثبات', 'منهجية واحدة موثّقة في كل تقرير، مهما كان حجم العقار. ما نطبّقه على برج تجاري نطبّقه على شقة.') + val('الموثوقية', 'رأي مهني مستقل يستند إلى بيانات السوق والمعاينة الفعلية، ولا يتأثر بالقيمة التي يتمناها أي طرف.') + val('الدقة', 'قياس وتحليل يحدّدان القيمة كما هي، بلا مبالغة ولا تقدير عام. وكل رقم في التقرير له مصدر.'),
       head('أساليب التقييم', 'نختار الأسلوب بحسب نوع العقار والغرض، ونذكره في التقرير.'),
       meth('أسلوب السوق', 'نقارن العقار بعقارات مشابهة بيعت أو عُرضت حديثًا، ونعدّل الفروق بينها.', 'يناسب الأراضي والعقارات السكنية') + meth('أسلوب الدخل', 'نحسب القيمة من الدخل الذي يحقّقه العقار أو يمكن أن يحقّقه.', 'يناسب العقارات المؤجَّرة والتجارية') + meth('أسلوب التكلفة', 'نحسب تكلفة إنشاء مبنى مماثل اليوم، ونطرح منها الإهلاك، ونضيف قيمة الأرض.', 'يناسب المباني الجديدة والخاصة'),
       head('التراخيص والاعتمادات'),
       rowkv('ترخيص الهيئة السعودية للمقيّمين المعتمدين', '[رقم الترخيص]') + rowkv('فرع التقييم', 'العقار') + rowkv('السجل التجاري', '[رقم السجل]') + rowkv('العنوان', '[العنوان]'),
       head('فريق التقييم'), person * 3, numbers())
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
