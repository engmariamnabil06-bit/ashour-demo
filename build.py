# -*- coding: utf-8 -*-
import json, pathlib
OUT = pathlib.Path('/tmp/ash')

T = {'name':'محمد عاشور','brand':'النحو أسهل','sub':'لغة عربية · جميع المراحل',
     'channel':'https://www.youtube.com/@Mohammed-Ashour',
     'wa':'https://wa.me/201014395495','phone':'01014395495',
     'fb':'https://www.facebook.com/groups/1074610176625800/',
     'tiktok':'https://www.tiktok.com/@usermohammedashour'}

def d(sec):
    m = max(1, round(sec/60)); return f'{m} دقيقة'

I1 = [
 ('Mf24CanQWcw','نص الاستماع: مصر مهد العلم',1329),
 ('XQtTbcN66pQ','الفعل اللازم والفعل المتعدي',1960),
 ('Heh0az43MZQ','أسطورة مصرية: البطل أحمد منسي',2120),
 ('shfAVoL18GU','كتابة الهمزة على الألف',652),
 ('jTpmr_AqTys','الفعل المجرد والفعل المزيد',2581),
 ('O_AvFerk7Xk','رسالة إلى المرأة المصرية',1649),
 ('_Bxk_TWQEX4','اللمحة البلاغية: التشبيه',717),
 ('2Ggq95Hq2M8','النص الشعري: وجه الوطن',1523),
 ('Jc2vdmQt4Zs','التعبير الكتابي: كتابة السيرة الذاتية',1341),
 ('T60Sgnqv5q8','الأسلوب الخبري والأسلوب الإنشائي',738),
 ('zdvsOZCjFZs','كتابة الهمزة على الواو',670),
 ('3l244JNCXcg','تاريخنا أساس لمستقبلنا: المتحف المصري الكبير',1539),
 ('Op3L2F_sKv8','أنواع الفعل الصحيح',888),
 ('z-IKhH5HbSc','أشياء صنعت مني كاتبا',1564),
]
I2 = [
 ('RqIzzxogH1A','نص الاستماع: سيدة المقاومة المصرية آمنة دهشان',1681),
 ('EORzPzH3Kyk','المعرب والمبني من الأسماء والحروف',3163),
 ('EKLssIY0PLs','اللمحة الأدبية: دلالات الكلمات والجو العام',827),
 ('HOgnVqUXdeE','العبور إلى المستقبل: حرب أكتوبر',2085),
 ('OgecnzS0xFM','الألف اللينة في الأسماء',955),
 ('k0gDUOBOthU','المعرب والمبني من الأفعال',3055),
 ('y-8D4wYZIRE','من صقور الوطنية: محمد مبروك',2098),
 ('9pqZhwfKwQM','اللمحة البلاغية: المعنى المباشر والضمني',567),
 ('NeZgiz46Kfk','النص الشعري: مصر التي في خاطري',1778),
 ('ghjIpDFaPEo','التعبير الكتابي: كتابة مقال وصف مكان',1211),
 ('o2QNeRR-WCU','نص الاستماع: أقدم وديعة في يد المصري',1431),
 ('xBFqxeP4gM8','الضمائر البارزة والمستترة',2029),
 ('daQY9iQHWys','الألف اللينة في الأفعال',642),
 ('kNvR4zTyM2I','من أجل غد',1622),
]
I3 = [
 ('1rsSYljm-hM','اسم الفاعل',2736),
 ('kHLMdG2Iv3g','نص الاستماع: آداب التعامل مع الوالدين',1972),
 ('FYDjevZhrgw','الميزان الصرفي',1218),
 ('JTMGdkGCDfk','أغلى من الذهب',2356),
 ('4Xfh0l1dzf4','تدريبات مهارات القرائية — كتاب الامتحان',795),
 ('p9Oqp4ac8iw','تدريبات مفاهيم أدبية — كتاب الامتحان',1363),
 ('WVjJzjM1NvQ','اسم المفعول',2857),
 ('tfnXMdjVXnw','الألف اللينة في الأسماء والأفعال والحروف',1305),
 ('KyINK1ViDB4','تدريبات تحليل النصوص وتذوقها — الأضواء',2504),
 ('hbz1tPAEggs','الصداقة',1383),
 ('TjaRQIcYKrI','كتابة نص إقناعي',1395),
 ('TKkCqnHqFsw','النص الشعري: تحية للشباب',1587),
 ('h1y7vFlEHos','صيغ المبالغة',948),
 ('lKN4lhdLPMc','مشاركة طلاب الأونلاين وحل أمثلة متنوعة',624),
]
LIB = [
 ('النماذج الاسترشادية للوزارة', 'نماذج الوزارة محلولة بالكامل، لغة عربية أولى وثانية وثالثة إعدادي', [
   ('v80HQ3mL_AI','النموذج السابع عشر — ثالثة إعدادي',1476),
   ('49_VY5eTGVs','النموذج السادس عشر — ثالثة إعدادي',1192),
   ('6igq6gZ6PhU','النموذج الخامس عشر — ثالثة إعدادي',1421),
   ('_dZRAseHaC4','النموذج الرابع عشر — ثالثة إعدادي',1291),
   ('4K_b_rKMwKQ','النموذج الثالث عشر — ثالثة إعدادي',1289),
   ('R4egLnuX92M','النموذج الثاني عشر — ثالثة إعدادي',1438),
   ('OygjJcrSZZ0','النموذج الحادي عشر — ثالثة إعدادي',1377),
   ('P4ZdC06Kqcg','النموذج الأول — ثانية إعدادي',1036),
   ('DX19SqefQiA','النموذج الأول — أولى إعدادي',1007)]),
 ('المراجعة النهائية', 'مراجعة النحو قبل الامتحان: من أول المنهج لآخره', [
   ('QaLqN94Ckx0','مراجعة النحو النهائية — ثانية إعدادي',4359),
   ('353c0Zkz8wI','مراجعة النحو النهائية — أولى إعدادي',3443),
   ('AGonvKz-D_U','مراجعة النحو النهائية — ثالثة إعدادي',4807)]),
 ('امتحانات المحافظات', 'امتحانات المحافظات محلولة من ملحق الأضواء وكتاب الامتحان', [
   ('NXxENwBRJwE','الدقهلية — ثانية إعدادي',655),
   ('C1GWy8J1ezA','الشرقية — أولى إعدادي',536),
   ('qze3nKQ4WFo','كفر الشيخ — ثانية إعدادي',657),
   ('niUoaSB8eyo','القاهرة — أولى إعدادي',595),
   ('MhOo7M8ybAQ','المنوفية — ثانية إعدادي',855),
   ('bHABFJWGeGY','المنيا — أولى إعدادي',890),
   ('kgRgc0JdVog','الفيوم — ثانية إعدادي',1240),
   ('y1iwNDCRuys','بني سويف — أولى إعدادي',917)]),
 ('قطع نحو', 'قطع النحو مصورة ومجابة، مع إعراب كل كلمة', [
   ('d9ff8F22gi0','قطع نحو — اختبارات الأضواء المصورة',1119),
   ('GnIHiSfmDSU','قطع نحو — الأضواء المصورة (ص 3)',952),
   ('NgwyPqUVhag','اختبارات الأضواء الاختيارية (نحو)',2019),
   ('ZCZfGs4PLBo','اختبارات الأضواء الاختيارية ص47-50',1723)]),
 ('كتب الأضواء والامتحان', 'حل تدريبات وامتحانات الكتب الخارجية صفحة بصفحة', [
   ('CsKFW8JgAs0','اختبارات الأضواء الاختيارية ص41-46',1968),
   ('hwPfaag10CE','امتحان 15 — ملحق كتاب الامتحان',952),
   ('i229pKuNIPA','امتحان 14 — ملحق كتاب الامتحان',859),
   ('X-002EtBKko','امتحان 13 — ملحق كتاب الامتحان',916),
   ('jZ4zV31UgG4','امتحان 13 — امتحانات الأضواء الاسترشادية',1063),
   ('4-9gq5rGouI','امتحان 12 — امتحانات الأضواء الاسترشادية',1027)]),
 ('كتاب الأداءات والتقييمات', 'حل كتاب الأداءات والتقييمات 2027 أسبوع بأسبوع', [
   ('m9aTAuawXZU','ص 70-71 — مراجعة الترم الأول',1099),
   ('E0crd5VbOAA','ص 70-71 — مراجعة الفصل الدراسي الأول',815),
   ('zGKtq9A8be0','ص 56-61 — الأسبوع الرابع عشر',1360),
   ('0nqJBFkwrcM','ص 52-55 — الأسبوع الثالث عشر',1424),
   ('n0ZuGp9Iq5g','ص 69-70 — مراجعة الوحدة الثالثة',1004)]),
 ('طلاب الدمج', 'شرح وحل مخصص لطلاب الدمج في المرحلة الإعدادية', [
   ('gIeC_DyiC8Y','الامتحان 2 — أولى إعدادي',728),
   ('d89KdfQ_vI0','الامتحان 2 — ثانية إعدادي',652),
   ('-5RFRnDiZeM','الامتحان 1 — أولى إعدادي',566),
   ('GHIFuKAWXKY','الامتحان 1 — ثانية إعدادي',713)]),
]

def classify(title):
    if 'مشاركة' in title or 'طلاب الأونلاين' in title: return 'مشاركات الطلاب'
    if 'تدريب' in title or 'اختبارات' in title: return 'تدريبات الكتب'
    if 'التعبير' in title or 'الهمزة' in title or 'الألف اللينة' in title: return 'التعبير والإملاء'
    if any(k in title for k in ('نص الاستماع','النص الشعري','اللمحة','درس')) or 'أغلى' in title or 'الصداقة' in title or 'من أجل غد' in title or 'أشياء صنعت' in title or 'تاريخنا' in title or 'أسطورة' in title or 'رسالة إلى' in title or 'العبور' in title or 'من صقور' in title:
        return 'النصوص والقراءة'
    return 'النحو والصرف'

def units(lessons):
    order = ['النحو والصرف','النصوص والقراءة','التعبير والإملاء','تدريبات الكتب','مشاركات الطلاب']
    g = {}
    for (y,t,s) in lessons:
        g.setdefault(classify(t), []).append({'yt':y,'title':t,'sec':s,'dur':d(s)})
    return [{'name':k,'lessons':g[k]} for k in order if k in g]

COURSES = {
 'i1': {'id':'i1','stage':'الصف الأول الإعدادي','title':'أولى إعدادي','desc':'منهج اللغة العربية كامل للترم الأول 2027: النحو والصرف، النصوص والقراءة، والتعبير والإملاء — بترتيب المنهج وبنفس شرح الحصة.','lessons':I1},
 'i2': {'id':'i2','stage':'الصف الثاني الإعدادي','title':'ثانية إعدادي','desc':'نحو تانية إعدادي (المعرب والمبني، الضمائر، الألف اللينة) مع النصوص والقراءة والتعبير — كل درس بشرحه الكامل.','lessons':I2},
 'i3': {'id':'i3','stage':'الصف الثالث الإعدادي','title':'ثالثة إعدادي','desc':'منهج تالتة إعدادي كامل: اسم الفاعل والمفعول وصيغ المبالغة والميزان الصرفي، مع النصوص والتدريبات.','lessons':I3},
}
for c in COURSES.values():
    c['units'] = units(c['lessons'])
    c['n'] = len(c['lessons'])

ALL = []
for c in COURSES.values():
    for u in c['units']:
        for l in u['lessons']:
            ALL.append({'yt':l['yt'],'title':l['title'],'dur':l['dur'],'sec':l['sec'],
                        'course':c['id'],'course_title':c['stage'],'unit':u['name']})
for name,desc,items in LIB:
    for (y,t,s) in items:
        ALL.append({'yt':y,'title':t,'dur':d(s),'sec':s,'course':'lib','course_title':'المكتبة','unit':name})

def head(title, desc):
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow,noarchive,nosnippet">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#12100D">
<link rel="icon" href="assets/img/mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/mark-180.png">
<link rel="stylesheet" href="assets/css/style.css?v=3">
<script>document.documentElement.className+=" js";</script>
</head>
<body>
<div class="ribbon" aria-hidden="true"></div>
'''

def brand():
    return f'''<a class="brand" href="index.html">
  <span class="ring"><img src="assets/img/teacher.jpg" alt=""></span>
  <span class="brand-txt"><b>النحو أسهل</b><i>أستاذ {T['name']}</i></span>
</a>'''

def nav():
    items=[('index.html','الرئيسية'),('course-i1.html','أولى إعدادي'),('course-i2.html','ثانية إعدادي'),('course-i3.html','ثالثة إعدادي'),('library.html','المكتبة'),('exam.html','امتحان تجريبي'),('plans.html','الباقات')]
    links=''.join(f'<a href="{h}">{t}</a>' for h,t in items)
    return f'''<header class="top">
  <div class="wrap top-in">
    {brand()}
    <nav class="navlinks">{links}</nav>
    <div class="nav-cta"><a class="btn ghost sm" href="login.html">دخول الطلبة</a><a class="btn gold sm" href="{T['wa']}" target="_blank" rel="noopener">احجز حصة</a></div>
    <button class="burger" aria-label="القائمة" onclick="document.querySelector('.mnav').classList.toggle('open')">☰</button>
  </div>
  <div class="mnav">{links}<div class="mnav-cta"><a class="btn ghost sm" href="login.html">دخول الطلبة</a><a class="btn gold sm" href="{T['wa']}" target="_blank" rel="noopener">احجز حصة</a></div></div>
</header>
'''

def orn():
    return '''<div class="orn"><svg viewBox="0 0 120 14" fill="none" stroke="currentColor" stroke-width="1"><path d="M60 2c6 0 9 5 9 5s-3 5-9 5-9-5-9-5 3-5 9-5z"/><circle cx="60" cy="7" r="1.6" fill="currentColor" stroke="none"/><path d="M20 7h28M72 7h28"/><path d="M12 7l4-3v6z" fill="currentColor" stroke="none"/><path d="M108 7l-4-3v6z" fill="currentColor" stroke="none"/></svg></div>'''

def footer():
    return f'''<footer class="ft">
  <div class="ft-glow"></div>
  <div class="wrap">
    <div class="ft-in">
      <div class="ft-brandcol">
        <div class="ft-id">
          <img class="ft-face" src="assets/img/teacher.jpg" alt="" width="64" height="64" loading="lazy">
          <b class="ft-wordmark">Mohammed Ashour</b>
        </div>
        <p class="ft-tag">النحو أسهل · لغة عربية لجميع المراحل</p>
        <div class="ft-credit">
          <a class="ft-name" href="https://mariamnabilawad.vercel.app/" target="_blank" rel="noopener">Built by Mariam Nabil Awad <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg></a>
        </div>
        <div class="ft-h">تواصل</div>
        <ul class="ft-rows">
          <li><div class="ft-row"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><path d="M6.5 3.5h3l1.5 4-2 1.5a12 12 0 0 0 6 6l1.5-2 4 1.5v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2Z"/></svg><div><span class="lbl">واتساب</span><span class="val"><a href="{T['wa']}" target="_blank" rel="noopener">{T['phone']}</a></span></div></div></li>
          <li><div class="ft-row"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="3" y="6" width="18" height="12" rx="3"/><path d="m10 9 5 3-5 3z" fill="currentColor" stroke="none"/></svg><div><span class="lbl">يوتيوب</span><span class="val"><a href="{T['channel']}" target="_blank" rel="noopener">قناة النحو أسهل</a></span></div></div></li>
          <li><div class="ft-row"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 9h3V6h-3c-2.2 0-4 1.8-4 4v2H7v3h3v6h3v-6h3l1-3h-4v-2c0-.6.4-1 1-1Z"/></svg><div><span class="lbl">فيسبوك</span><span class="val"><a href="{T['fb']}" target="_blank" rel="noopener">مجموعة القناة</a></span></div></div></li>
        </ul>
      </div>
      <div class="ft-cols">
        <div class="ft-col"><div class="ft-h2">الصفوف</div><ul class="ft-links">
          <li><a href="course-i1.html">أولى إعدادي <span>›</span></a></li>
          <li><a href="course-i2.html">ثانية إعدادي <span>›</span></a></li>
          <li><a href="course-i3.html">ثالثة إعدادي <span>›</span></a></li>
          <li><a href="library.html">المكتبة <span>›</span></a></li>
        </ul></div>
        <div class="ft-col"><div class="ft-h2">المنصة</div><ul class="ft-links">
          <li><a href="exam.html">امتحان تجريبي <span>›</span></a></li>
          <li><a href="plans.html">الباقات <span>›</span></a></li>
          <li><a href="login.html">دخول الطلبة <span>›</span></a></li>
          <li><a href="teacher.html">لوحة المدرس <span>›</span></a></li>
        </ul></div>
      </div>
    </div>
    <div class="ft-word" aria-hidden="true">النحو أسهل</div>
    <div class="ft-bot"><span>© 2026 النحو أسهل · أستاذ {T['name']}</span><span>كل الحقوق محفوظة</span></div>
  </div>
</footer>
<script src="assets/js/app.js?v=3"></script>
</body>
</html>
'''

def page_index():
    n_all = sum(c['n'] for c in COURSES.values()) + sum(len(x[2]) for x in LIB)
    body = f'''{nav()}
<main>
<section class="hero">
  <div class="wrap hero-in">
    <div>
      <span class="eyebrow">لغة عربية · نحو وبلاغة ونصوص · جميع المراحل</span>
      <h1 class="display">النحو <span>أسهل</span><br>مما تتخيل.</h1>
      <p class="typed" aria-label="بنتعلم النحو والبلاغة والنصوص وقطع النحو"><span class="tw">النحو والصرف</span><span class="caret" aria-hidden="true"></span></p>
      <p class="lede">مع أستاذ {T['name']}: شرح المنهج درس ورا درس، وحل تدريبات الأضواء والامتحان والأداءات والتقييمات، وقطع نحو مجابة، ونماذج الوزارة محلولة — للصفوف الإعدادية والثانوية.</p>
      <div class="hero-actions">
        <a class="btn gold" href="course-i3.html">ابدأ من صفك</a>
        <a class="btn ghost" href="exam.html">جرّب امتحان نحو</a>
      </div>
      <dl class="hero-meta">
        <div><dt data-count="331" data-suffix="K">331K</dt><dd>مشترك على يوتيوب</dd></div>
        <div><dt data-count="4.3" data-dec="1" data-suffix="K">4.3K</dt><dd>فيديو شرح وحل</dd></div>
        <div><dt data-count="6">6</dt><dd>صفوف دراسية</dd></div>
        <div><dt data-count="{n_all}">{n_all}</dt><dd>حصة على المنصة</dd></div>
      </dl>
    </div>
    <div class="board">
      <div class="board-h"><span>لوحة الإعراب</span><b>الجملة الأولى</b></div>
      <span class="scan" aria-hidden="true"></span>
      <div class="ibarab">
        <div class="word word--m"><span class="w">الطالبُ</span><span class="tag">مبتدأ<small>مرفوع بالضمة</small></span></div>
        <div class="word word--m"><span class="w">المجتهدُ</span><span class="tag">نعت<small>مرفوع بالضمة</small></span></div>
        <div class="word word--k"><span class="w">يفوزُ</span><span class="tag">فعل مضارع<small>مرفوع بالضمة</small></span></div>
        <div class="word word--n"><span class="w">بالتفوقِ</span><span class="tag">جار ومجرور<small>الكاف: اسم مجرور</small></span></div>
      </div>
      <div class="board-f">إعراب كامل، كلمة كلمة، في كل حصة نحو على المنصة.</div>
      <div class="board-legend"><span><i class="dot-m"></i> مرفوع</span><span><i class="dot-k"></i> منصوب</span><span><i class="dot-n"></i> مجرور</span></div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">الصفوف</span>
      <h2>اختار صفك وابدأ من أول درس</h2>
      <p class="lede">كل صف مقسّم زي المنهج: النحو والصرف، النصوص والقراءة، التعبير والإملاء — وكل درس بفيديوه وتمرينه.</p>
    </div>
    <div class="cards">
      {''.join(f"""<article class="card">
        <span class="stage">{c['stage']}</span>
        <h3>{c['title']}</h3>
        <p>{c['desc']}</p>
        <ul>{''.join(f'<li>{u["name"]} · {len(u["lessons"])} دروس</li>' for u in c['units'])}</ul>
        <div class="foot"><span>{c['n']} حصة</span><a class="btn sm" href="course-{c['id']}.html">افتح الصف</a></div>
      </article>""" for c in COURSES.values())}
    </div>
  </div>
</section>

<section class="sec paper2">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">المكتبة</span>
      <h2>اللي بيحتاجه الطالب قبل الامتحان</h2>
      <p class="lede">نماذج الوزارة، امتحانات المحافظات، قطع النحو، وكتاب الأداءات والتقييمات — كلها محلولة صفحة بصفحة.</p>
    </div>
    <div class="lib">
      {''.join(f"""<div class="libcard">
        <h3>{name}</h3><p>{desc}</p>
        {''.join(f'<a href="lesson.html?id={y}">{t}</a>' for (y,t,s) in items[:4])}
      </div>""" for name,desc,items in LIB[:4])}
    </div>
    <div style="text-align:center;margin-top:1.8rem"><a class="btn ghost" href="library.html">افتح المكتبة كاملة</a></div>
  </div>
</section>

<section class="sec dark">
  <div class="wrap" style="display:grid;grid-template-columns:1fr 1fr;gap:2.4rem;align-items:center">
    <div>
      <span class="eyebrow">امتحان</span>
      <h2 class="display" style="font-size:clamp(1.7rem,3.2vw,2.4rem);margin:.6rem 0 .8rem">امتحان نحو بيتصحح في ثانية</h2>
      <p class="lede">ست أسئلة في الإعراب والنحو، وكل سؤال بيقولك الإجابة الصحيحة وسببها — مش درجة وخلاص.</p>
      <div class="hero-actions"><a class="btn gold" href="exam.html">ابدأ الامتحان</a><a class="btn ghost" href="login.html">دخول الطلبة</a></div>
    </div>
    <div style="background:#FBF6EA;color:var(--text);padding:1.4rem;border:1px solid var(--gold)">
      <div style="display:flex;justify-content:space-between;font-size:.72rem;color:var(--muted);margin-bottom:.6rem"><span>سؤال 2 من 6</span><span>09:12</span></div>
      <h4 style="font-size:.98rem;margin-bottom:.7rem">في جملة «نجحَ الطلابُ» — إعراب «الطلابُ»؟</h4>
      <div class="opts">
        <label class="opt ok"><input type="radio" checked disabled> فاعل مرفوع وعلامة رفعه الضمة</label>
        <label class="opt"><input type="radio" disabled> مبتدأ مرفوع</label>
        <label class="opt"><input type="radio" disabled> مفعول به منصوب</label>
      </div>
      <div class="exp show">الفاعل هو من قام بالفعل، وعلامة رفعه الضمة لأنه اسم مفرد.</div>
    </div>
  </div>
</section>

<section class="sec">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">الباقات</span><h2>اشتراك يفتح كل حصص صفك</h2><p class="lede">أو كورس النحو لوحده، أو مراجعة قبل الامتحان.</p></div>
    <div class="plans">
      <div class="plan"><h4>المراجعة</h4><div class="price">100 <small>ج</small></div><ul><li>مراجعة النحو كاملة</li><li>نماذج محلولة</li></ul><a class="btn ghost sm" href="plans.html">التفاصيل</a></div>
      <div class="plan pick"><span class="pick-tag">الأكثر طلبًا</span><h4>باقة الترم</h4><div class="price">400 <small>ج / ترم</small></div><ul><li>كل حصص الصف</li><li>كل الامتحانات</li><li>قطع النحو والتدريبات</li></ul><a class="btn gold sm" href="plans.html">اشترك</a></div>
      <div class="plan"><h4>باقة السنة</h4><div class="price">700 <small>ج / سنة</small></div><ul><li>كل حاجة طول السنة</li><li>المكتبة كاملة</li><li>متابعة في لوحة الطالب</li></ul><a class="btn ghost sm" href="plans.html">التفاصيل</a></div>
      <div class="plan"><h4>حصة أونلاين</h4><div class="price">حجز <small>واتساب</small></div><ul><li>حصة مباشرة مع الأستاذ</li><li>ميعاد يناسبك</li></ul><a class="btn ghost sm" href="{T['wa']}" target="_blank" rel="noopener">احجز</a></div>
    </div>
    <p class="note" style="text-align:center">الأسعار مبدئية وبتتظبط من لوحة المدرس.</p>
  </div>
</section>

<section class="sec paper2">
  <div class="wrap about">
    <div class="about-img"><span class="halo"></span><img src="assets/img/teacher.jpg" alt="أستاذ {T['name']}"></div>
    <div>
      <span class="eyebrow">عن الأستاذ</span>
      <h2>أستاذ {T['name']} — اللغة العربية</h2>
      <p class="lede">معلّم اللغة العربية لجميع المراحل. شرح المنهج كامل على قناة «النحو أسهل»، مع حل تدريبات كتاب الأضواء وكتاب الامتحان وكتاب الأداءات والتقييمات، وقطع النحو مجابة، وملخصات لكل صف — ومشاركات طلاب مجموعات الأونلاين.</p>
      <dl class="facts">
        <div class="fact"><dt>المادة</dt><dd>لغة عربية (نحو، بلاغة، نصوص)</dd></div>
        <div class="fact"><dt>المراحل</dt><dd>إعدادي وثانوي</dd></div>
        <div class="fact"><dt>القناة</dt><dd>331 ألف مشترك</dd></div>
        <div class="fact"><dt>حصص أونلاين</dt><dd>حجز على واتساب</dd></div>
      </dl>
    </div>
  </div>
</section>
</main>
{footer()}'''
    (OUT/'index.html').write_text(head(f"النحو أسهل · أستاذ {T['name']}", 'منصة اللغة العربية لأستاذ محمد عاشور: شرح المنهج، حل تدريبات الأضواء والامتحان، قطع نحو، نماذج الوزارة، وامتحانات بتتصحح فورًا.') + body, encoding='utf-8')

def rows(units):
    out=[]
    for i,u in enumerate(units,1):
        out.append(f'''<div class="unit rv">
  <div class="unit-h"><span class="n">{i:02d}</span><h3>{u['name']}</h3><span class="c">{len(u['lessons'])} دروس</span></div>
  <div class="rows">''')
        for l in u['lessons']:
            out.append(f'''    <a class="row" href="lesson.html?id={l['yt']}">
      <img class="th" src="assets/lessons/{l['yt']}.webp" alt="" loading="lazy">
      <div><span class="t">{l['title']}</span><span class="s">{u['name']}</span></div>
      <span class="d">{l['dur']}</span>
    </a>''')
        out.append('  </div>\n</div>')
    return '\n'.join(out)

def page_course(cid):
    c=COURSES[cid]
    body=f'''{nav()}
<main>
<section class="phead">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">الرئيسية</a><span>·</span><span>{c['stage']}</span></div>
    <h1>{c['stage']}</h1>
    <p>{c['desc']}</p>
    <span class="pill">{c['n']} حصة مسجلة · ترم أول 2027</span>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    {rows(c['units'])}
    <div style="text-align:center;margin-top:2rem">
      <a class="btn gold" href="plans.html">اشترك في الصف كامل</a>
    </div>
  </div>
</section>
</main>
{footer()}'''
    (OUT/f'course-{cid}.html').write_text(head(f"{c['stage']} · النحو أسهل", c['desc'])+body, encoding='utf-8')

def page_library():
    blocks=''.join(f'''<div class="libcard rv">
      <h3>{name}</h3><p>{desc}</p>
      {''.join(f'<a href="lesson.html?id={y}">{t}<span style="margin-inline-start:auto;font-size:.72rem;color:var(--muted)">{d(s)}</span></a>' for (y,t,s) in items)}
    </div>''' for name,desc,items in LIB)
    body=f'''{nav()}
<main>
<section class="phead">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">الرئيسية</a><span>·</span><span>المكتبة</span></div>
    <h1>المكتبة</h1>
    <p>كل اللي بينزل على القناة، مرتب: نماذج الوزارة، امتحانات المحافظات، قطع النحو، كتب الأضواء والامتحان، وكتاب الأداءات والتقييمات.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap"><div class="lib">{blocks}</div></div>
</section>
</main>
{footer()}'''
    (OUT/'library.html').write_text(head('المكتبة · النحو أسهل','نماذج الوزارة وامتحانات المحافظات وقطع النحو وحل كتب الأضواء والامتحان والأداءات والتقييمات.')+body,encoding='utf-8')

def page_lesson():
    body=f'''{nav()}
<main>
<section class="phead">
  <div class="wrap">
    <div class="crumbs" id="crumbs"><a href="index.html">الرئيسية</a></div>
    <h1 id="ltitle">الحصة</h1>
    <p id="lnote"></p>
  </div>
</section>
<section class="sec tight">
  <div class="wrap lgrid">
    <div>
      <div class="player" id="player"></div>
      <div class="practice">
        <h3 style="font-family:var(--display);font-size:1.15rem;margin-bottom:.5rem">تمرين على الحصة</h3>
        <p id="pq" style="font-size:.94rem;color:var(--muted)">—</p>
        <div class="opts" id="pquiz" style="margin-top:.7rem"></div>
        <div class="exp" id="pexp"></div>
      </div>
      <div style="border:1px dashed var(--line-gold);padding:1rem 1.1rem;margin-top:1.2rem;background:rgba(251,246,234,.6)">
        <strong style="font-size:.9rem">مذكرة الحصة</strong>
        <p style="font-size:.86rem;color:var(--muted);margin-top:.25rem">ملزمة الدرس والأسئلة المحلولة بتنزل مع الحصة في لوحة الطالب، وبتفضل معاك طول الاشتراك.</p>
      </div>
    </div>
    <aside class="side">
      <h4>حصص الوحدة</h4>
      <div id="side"></div>
      <a class="btn gold sm" href="plans.html" style="width:100%;margin-top:.9rem">افتح كل الحصص</a>
    </aside>
  </div>
</section>
</main>
<script src="assets/js/lessons.js"></script>
{footer()}'''
    (OUT/'lesson.html').write_text(head('حصة · النحو أسهل','حصة لغة عربية مسجلة مع تمرين.')+body,encoding='utf-8')

QS = [
 ('في جملة «نجحَ الطلابُ» — إعراب «الطلابُ»؟',['فاعل مرفوع وعلامة رفعه الضمة','مبتدأ مرفوع وعلامة رفعه الضمة','مفعول به منصوب','اسم مجرور'],0,
  '«الطلابُ» هو من قام بالفعل، فهو فاعل مرفوع، وعلامة رفعه الضمة لأنه جمع تكسير.'),
 ('في جملة «العلمُ نورٌ» — إعراب «نورٌ»؟',['خبر مرفوع وعلامة رفعه الضمة','مبتدأ مؤخر','فاعل مرفوع','نعت مرفوع'],0,
  'المبتدأ هو «العلمُ»، و«نورٌ» خبر للمبتدأ مرفوع وعلامة رفعه الضمة.'),
 ('في جملة «قرأتُ الكتابَ» — إعراب «الكتابَ»؟',['مفعول به منصوب وعلامة نصبه الفتحة','فاعل منصوب','خبر منصوب','اسم مجرور'],0,
  '«الكتابَ» وقع عليه فعل الفاعل (أنا)، فهو مفعول به منصوب بالفتحة.'),
 ('في جملة «مررتُ بمحمدٍ» — إعراب «محمدٍ»؟',['اسم مجرور بالباء وعلامة جره الكسرة','مفعول به منصوب','فاعل مرفوع','مبتدأ مرفوع'],0,
  'الباء حرف جر، و«محمدٍ» اسم مجرور بها وعلامة جره الكسرة الظاهرة.'),
 ('في جملة «كان الجوُّ جميلًا» — إعراب «جميلًا»؟',['خبر كان منصوب وعلامة نصبه الفتحة','نعت منصوب','مفعول به','حال منصوبة'],0,
  '«كان» فعل ناقص يرفع الاسم وينصب الخبر، فـ«الجوُّ» اسمها مرفوع، و«جميلًا» خبرها منصوب بالفتحة.'),
 ('في جملة «إنّ العلمَ نورٌ» — إعراب «العلمَ»؟',['اسم إنّ منصوب وعلامة نصبه الفتحة','مبتدأ مرفوع','خبر إنّ مرفوع','فاعل مرفوع'],0,
  '«إنّ» حرف توكيد ونصب ينصب الاسم ويرفع الخبر، فـ«العلمَ» اسمها منصوب، و«نورٌ» خبرها مرفوع.'),
]

def page_exam():
    blocks=''
    for i,(q,opts,c,e) in enumerate(QS,1):
        o=''.join(f'<label class="opt" data-i="{j}"><input type="radio" name="q{i}" value="{j}"> {t}</label>' for j,t in enumerate(opts))
        blocks+=f'''<div class="q" data-correct="{c}"><h4>{i}. {q}</h4><div class="opts">{o}</div><div class="exp"><strong>الإجابة:</strong> {opts[c]} — {e}</div></div>'''
    body=f'''{nav()}
<main>
<section class="phead">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">الرئيسية</a><span>·</span><span>امتحان تجريبي</span></div>
    <h1>امتحان نحو تجريبي</h1>
    <p>ست أسئلة في الإعراب، من غير تسجيل. كل سؤال بيتصحح لوحده وبيقولك السبب.</p>
  </div>
</section>
<section class="sec tight">
  <div class="wrap">
    <div class="exam">
      <div style="display:flex;justify-content:space-between;font-size:.76rem;color:var(--muted);margin-bottom:1rem"><span>لغة عربية · المرحلة الإعدادية</span><span id="clock">10:00</span></div>
      {blocks}
      <div class="score"><div><div style="font-size:.76rem;color:#B9AC92">نتيجتك</div><div><b id="score">—</b> <span style="font-size:.8rem;color:#B9AC92">من 6</span></div></div><button class="btn gold" id="grade">صحّح الامتحان</button></div>
      <p class="note">ده امتحان تجريبي على المنصة — الدرجة مش بتتحفظ.</p>
    </div>
  </div>
</section>
</main>
{footer()}'''
    (OUT/'exam.html').write_text(head('امتحان نحو تجريبي · النحو أسهل','امتحان إعراب ونحو بيتصحح فورًا مع سبب كل إجابة.')+body,encoding='utf-8')

def page_plans():
    body=f'''{nav()}
<main>
<section class="phead">
  <div class="wrap">
    <div class="crumbs"><a href="index.html">الرئيسية</a><span>·</span><span>الباقات</span></div>
    <h1>الباقات والأسعار</h1>
    <p>اشتراك واحد يفتح كل حصص صفك وامتحاناته، أو كورس النحو، أو مراجعة قبل الامتحان.</p>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="plans">
      <div class="plan"><h4>المراجعة</h4><div class="price">100 <small>ج</small></div><ul><li>مراجعة النحو كاملة</li><li>النماذج محلولة</li><li>امتحان نهائي</li></ul><a class="btn ghost sm" href="{T['wa']}?text=%D8%B9%D8%A7%D9%8A%D8%B2%20%D8%A3%D8%B4%D8%AA%D8%B1%D9%83%20%D8%A8%D8%A7%D9%82%D8%A9%20%D8%A7%D9%84%D9%85%D8%B1%D8%A7%D8%AC%D8%B9%D8%A9" target="_blank" rel="noopener">اشترك</a></div>
      <div class="plan"><h4>كورس النحو</h4><div class="price">250 <small>ج</small></div><ul><li>كل دروس النحو</li><li>قطع نحو مجابة</li><li>امتحانات على كل باب</li></ul><a class="btn ghost sm" href="{T['wa']}?text=%D8%B9%D8%A7%D9%8A%D8%B2%20%D8%A3%D8%B4%D8%AA%D8%B1%D9%83%20%D9%83%D9%88%D8%B1%D8%B3%20%D8%A7%D9%84%D9%86%D8%AD%D9%88" target="_blank" rel="noopener">اشترك</a></div>
      <div class="plan pick"><span class="pick-tag">الأكثر طلبًا</span><h4>باقة الترم</h4><div class="price">400 <small>ج / ترم</small></div><ul><li>كل حصص الصف</li><li>كل الامتحانات</li><li>قطع النحو والتدريبات</li><li>متابعة في لوحة الطالب</li></ul><a class="btn gold sm" href="{T['wa']}?text=%D8%B9%D8%A7%D9%8A%D8%B2%20%D8%A3%D8%B4%D8%AA%D8%B1%D9%83%20%D8%A8%D8%A7%D9%82%D8%A9%20%D8%A7%D9%84%D8%AA%D8%B1%D9%85" target="_blank" rel="noopener">اشترك</a></div>
      <div class="plan"><h4>باقة السنة</h4><div class="price">700 <small>ج / سنة</small></div><ul><li>كل حاجة طول السنة</li><li>المكتبة كاملة</li><li>مراجعة آخر السنة</li></ul><a class="btn ghost sm" href="{T['wa']}?text=%D8%B9%D8%A7%D9%8A%D8%B2%20%D8%A3%D8%B4%D8%AA%D8%B1%D9%83%20%D8%A8%D8%A7%D9%82%D8%A9%20%D8%A7%D9%84%D8%B3%D9%86%D8%A9" target="_blank" rel="noopener">اشترك</a></div>
    </div>
    <div class="lib" style="margin-top:2rem">
      <div class="libcard"><h3>حصة أونلاين مباشرة</h3><p>حصة فردية أو مع مجموعة، ميعاد يناسبك، وحجز على واتساب.</p><a href="{T['wa']}" target="_blank" rel="noopener">احجز على واتساب: {T['phone']}</a></div>
      <div class="libcard"><h3>الدفع</h3><p>فودافون كاش أو إنستاباي على رقم المنصة، والاشتراك بيتفتح بعد التأكيد. ولو حصلت مشكلة في الدفع كلّم الأستاذ على واتساب.</p><a href="{T['wa']}" target="_blank" rel="noopener">تواصل على واتساب</a></div>
    </div>
    <p class="note" style="text-align:center">الأسعار مبدئية وبتتظبط من لوحة المدرس. الدفع الأونلاين مش مفعّل في الديمو — زرار «اشترك» بيفتح واتساب الأستاذ.</p>
  </div>
</section>
</main>
{footer()}'''
    (OUT/'plans.html').write_text(head('الباقات · النحو أسهل','باقات النحو أسهل: مراجعة، كورس نحو، ترم، سنة، وحصة أونلاين.')+body,encoding='utf-8')

def page_login():
    body=f'''{nav()}
<main>
<div class="auth">
  <form class="auth-card" onsubmit="event.preventDefault();location.href='dashboard.html'">
    <h1>دخول الطلبة</h1>
    <p>ادخل على لوحتك: الحصص، الامتحانات، ووقفت فين.</p>
    <p class="note" style="text-align:center">الدخول هنا تجريبي للعرض — مفيش حسابات حقيقية متصلة، وأي بيانات بتفتح لوحة الطالب كنموذج.</p>
    <div class="field"><label>الإيميل أو رقم الموبايل</label><input type="text" placeholder="name@example.com"></div>
    <div class="field"><label>كلمة السر</label><input type="password" placeholder="••••••••"></div>
    <button class="btn gold" style="width:100%" type="submit">دخول</button>
    <p class="note" style="text-align:center">لسه معندكش حساب؟ <a href="plans.html" style="color:var(--oxblood);font-weight:600">اشترك الأول</a></p>
  </form>
</div>
</main>
{footer()}'''
    (OUT/'login.html').write_text(head('دخول الطلبة · النحو أسهل','دخول لوحة الطالب.')+body,encoding='utf-8')

def page_dashboard():
    body=f'''{nav()}
<main>
<section class="phead"><div class="wrap"><div class="crumbs"><a href="index.html">الرئيسية</a><span>·</span><span>لوحة الطالب</span></div><h1>لوحة الطالب</h1><p>وقفت فين، واللي بعده، ودرجة آخر امتحان.</p>
  <p class="note" style="margin-top:.4rem">الأرقام دي بيانات تجريبية للعرض، مش حساب طالب حقيقي.</p></div></section>
<section class="sec tight"><div class="wrap">
  <dl class="kpis">
    <div class="kpi"><dt>آخر امتحان</dt><dd>5 / 6</dd></div>
    <div class="kpi"><dt>حصص خلصتها</dt><dd>9</dd></div>
    <div class="kpi"><dt>أيام متواصلة</dt><dd>4</dd></div>
    <div class="kpi"><dt>مستواك</dt><dd>المستوى 2</dd></div>
  </dl>
  <div class="lib">
    <div class="panel"><h3>كمّل من هنا</h3><p style="font-size:.88rem;color:var(--muted);margin-bottom:.8rem">المعرب والمبني من الأفعال · ثانية إعدادي</p><a class="btn gold sm" href="lesson.html?id=k0gDUOBOthU">افتح الحصة</a>
      <h3 style="margin-top:1.3rem">تقدمك</h3>
      <div style="font-size:.84rem;color:var(--muted)">النحو والصرف<div class="bar"><span style="width:64%"></span></div></div>
      <div style="font-size:.84rem;color:var(--muted);margin-top:.7rem">النصوص والقراءة<div class="bar"><span style="width:32%"></span></div></div>
    </div>
    <div class="panel"><h3>آخر الامتحانات</h3>
      <table class="tbl"><thead><tr><th>الامتحان</th><th>الدرجة</th><th>الحالة</th></tr></thead><tbody>
        <tr><td>الإعراب الأساسي</td><td>5 / 6</td><td><span class="tagx">ناجح</span></td></tr>
        <tr><td>المعرب والمبني</td><td>4 / 6</td><td><span class="tagx">ناجح</span></td></tr>
        <tr><td>الضمائر</td><td>3 / 6</td><td><span class="tagx warn">محتاج مراجعة</span></td></tr>
      </tbody></table>
      <a class="btn ghost sm" style="margin-top:.9rem" href="exam.html">امتحان تجريبي</a>
    </div>
  </div>
</div></section>
</main>
{footer()}'''
    (OUT/'dashboard.html').write_text(head('لوحة الطالب · النحو أسهل','لوحة الطالب.')+body,encoding='utf-8')

def page_teacher():
    body=f'''{nav()}
<main>
<section class="phead"><div class="wrap"><div class="crumbs"><a href="index.html">الرئيسية</a><span>·</span><span>لوحة المدرس</span></div><h1>لوحة المدرس</h1><p>الطلاب، الحصص، والامتحانات — من مكان واحد.</p></div></section>
<section class="sec tight"><div class="wrap">
  <dl class="kpis">
    <div class="kpi"><dt>طلاب مشتركين</dt><dd>412</dd></div>
    <div class="kpi"><dt>حصص منشورة</dt><dd>{len(ALL)}</dd></div>
    <div class="kpi"><dt>امتحانات</dt><dd>21</dd></div>
    <div class="kpi"><dt>متوسط الدرجات</dt><dd>74%</dd></div>
  </dl>
  <div class="lib">
    <div class="panel"><h3>آخر الطلاب</h3>
      <table class="tbl"><thead><tr><th>الطالب</th><th>الصف</th><th>آخر امتحان</th></tr></thead><tbody>
        <tr><td>مريم عادل</td><td>ثالثة إعدادي</td><td>6 / 6</td></tr>
        <tr><td>أحمد سيد</td><td>ثانية إعدادي</td><td>5 / 6</td></tr>
        <tr><td>نور محمود</td><td>أولى إعدادي</td><td>4 / 6</td></tr>
        <tr><td>يوسف حسن</td><td>ثالثة إعدادي</td><td>2 / 6</td></tr>
      </tbody></table>
    </div>
    <div class="panel"><h3>اعمل امتحان في دقيقة</h3>
      <p style="font-size:.88rem;color:var(--muted)">اختار الصف والدرس، حدد عدد الأسئلة، والمنصة تجهز الأسئلة وتصحح لوحدها.</p>
      <div class="field" style="margin-top:.8rem"><label>الدرس</label><input value="اسم الفاعل — ثالثة إعدادي" readonly></div>
      <div class="field"><label>عدد الأسئلة</label><input value="6" readonly></div>
      <button class="btn gold sm" type="button" id="mkexam">تجهيز الامتحان</button>
      <p class="note" id="mkout">في الديمو الأزرار بتعمل الشكل بس — دي معاينة لوحة المدرس.</p>
    </div>
  </div>
</div></section>
</main>
{footer()}'''
    (OUT/'teacher.html').write_text(head('لوحة المدرس · النحو أسهل','لوحة المدرس.')+body,encoding='utf-8')

def write_all():
    page_index()
    for cid in COURSES: page_course(cid)
    page_library(); page_lesson(); page_exam(); page_plans(); page_login(); page_dashboard(); page_teacher()
    (OUT/'assets/js/lessons.js').write_text('window.LESSONS='+json.dumps(ALL,ensure_ascii=False)+';\n',encoding='utf-8')
    (OUT/'robots.txt').write_text('User-agent: *\nDisallow: /\n',encoding='utf-8')
    (OUT/'.nojekyll').write_text('',encoding='utf-8')

if __name__=='__main__':
    write_all(); print('ok', sorted(p.name for p in OUT.glob('*.html')))
