"""Generates every inner page (EN + AR). Index pages are already built.
Run: python3 build_pages.py   -> content is the bilingual tuples (en, ar) below."""
import os
ROOT = os.path.dirname(os.path.abspath(__file__))
HEAD = '''<!DOCTYPE html>
<html lang="__L__" dir="__D__">
<head>
  <meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <title>__T__ | EMicroLearn</title><meta name="description" content="__M__">
  <link rel="canonical" href="https://emicrolearn.com/__L__/__F__">
  <link rel="alternate" hreflang="en" href="../en/__F__"><link rel="alternate" hreflang="ar" href="../ar/__F__">
  <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
  <script src="https://cdn.tailwindcss.com"></script>
  <script>tailwind.config={theme:{extend:{colors:{brand:'#0076A8',cyan:'#36C4DF',accent:'#E953A0',navy:'#10243D',soft:'#F4F8FC'},fontFamily:{sans:['__FONT__','sans-serif']}}}}</script>
<link rel="stylesheet" href="../assets/css/style.css">
</head>
<body class="font-sans text-navy bg-white">
<header id="site-header" class="sticky top-0 z-50 bg-white/95 backdrop-blur shadow-sm"></header>
<main>
'''
TAIL = '''</main>
<footer id="site-footer" class="bg-navy text-white"></footer>
<script src="../assets/js/app.js"></script><script src="../assets/js/icons.js"></script>
</body></html>
'''
UI = {'en': dict(home='Home', go='Contact Us', send='Send Message', name='Full Name', email='Email Address', phone='Phone Number',
                 subject='Subject', msg='Your Message', search='Search...', all='All', none='No results found. Try another search.',
                 share='Share', related='Related Articles', read='Read more', ok='Form is valid. The backend is not connected yet, so nothing was sent.', bad='Please fill the required fields.', demo='Request a Demo'),
      'ar': dict(home='الرئيسية', go='تواصل معنا', send='إرسال الرسالة', name='الاسم الكامل', email='البريد الإلكتروني', phone='رقم الهاتف',
                 subject='الموضوع', msg='رسالتك', search='ابحث...', all='الكل', none='لا توجد نتائج. جرّب بحثاً آخر.',
                 share='مشاركة', related='مقالات ذات صلة', read='اقرأ المزيد', ok='البيانات صحيحة. لم يتم ربط الخلفية بعد، لذلك لم تُرسل الرسالة.', bad='يرجى تعبئة الحقول المطلوبة.', demo='اطلب عرضاً')}

HERO={'about':'team','services':'hero-services','interactive-books':'hero-books','language-learning':'lang-girl','live-lessons':'svc-3','digital-library':'lib-girl','educational-games':'svc-5','education-strategies':'svc-6','gallery':'hero-girl','blog':'art-2','article':'art-1','partners':'team','contact':'hero-contact'}

def make(lang):
    t = lambda p: p if isinstance(p, str) else p[0 if lang == 'en' else 1]
    u = UI[lang]
    arrow = '<span class="inline-block rtl:rotate-180">→</span>'
    def sec(title, inner, sub='', soft=False):
        return (f'<section class="{"bg-soft" if soft else ""}"><div class="max-w-6xl mx-auto px-4 py-14">'
                f'<h2 class="text-2xl md:text-3xl font-extrabold mb-2">{t(title)}</h2>'
                f'{"<p class=&quot;text-slate-600 mb-8&quot;>"+t(sub)+"</p>" if sub else "<div class=&quot;mb-6&quot;></div>"}{inner}</div></section>\n').replace('&quot;', '"')
    def card(i, ti, d, cat='', href=''):
        ico = (f'<img src="../assets/images/{i[4:]}.webp" alt="" loading="lazy" class="h-32 w-full object-cover rounded-xl mb-3">' if i.startswith('img:') else f'<div class="text-3xl mb-3">{i}</div>')
        tag, a = ('a', f' href="{href}"') if href else ('div', '')
        return (f'<{tag}{a} class="item bg-white rounded-2xl p-6 shadow-sm border border-slate-100 hover:shadow-lg transition block" data-cat="{cat}">'
                f'{ico}<h3 class="font-bold mb-1">{t(ti)}</h3><p class="text-sm text-slate-600">{t(d)}</p></{tag}>')
    def grid(items, cols='lg:grid-cols-3', gid=''):
        return f'<div {f"id={gid} " if gid else ""}class="grid gap-5 sm:grid-cols-2 {cols}">' + ''.join(items) + '</div>'
    def steps(items):
        return grid([f'<div class="bg-white rounded-2xl p-6 shadow-sm text-center"><div class="w-10 h-10 mx-auto mb-3 rounded-full bg-accent text-white font-bold grid place-items-center">{n}</div><h3 class="font-bold mb-1">{t(a)}</h3><p class="text-sm text-slate-600">{t(b)}</p></div>' for n, (a, b) in enumerate(items, 1)], 'lg:grid-cols-4')
    def bullets(items):
        return '<ul class="grid sm:grid-cols-2 gap-3">' + ''.join(f'<li class="flex gap-2"><span class="text-accent">✔</span><span>{t(x)}</span></li>' for x in items) + '</ul>'
    def para(x): return f'<p class="text-slate-700 max-w-3xl leading-relaxed">{t(x)}</p>'
    def tools(chips):  # search box + category chips (+ #empty state)
        c = f'<button data-chip="all" class="px-4 py-1.5 rounded-full border text-sm bg-brand text-white">{u["all"]}</button>' + ''.join(
            f'<button data-chip="{k}" class="px-4 py-1.5 rounded-full border text-sm">{t(n)}</button>' for k, n in chips)
        return (f'<div class="flex flex-wrap gap-3 items-center mb-6"><input data-search type="search" placeholder="{u["search"]}" aria-label="{u["search"]}" class="border rounded-full px-4 py-2 text-sm w-full sm:w-64">{c}</div>'
                f'<p id="empty" class="hidden text-center text-slate-500 py-10">{u["none"]}</p>')
    def cta(h, d, label=None, href='contact.html'):
        return (f'<section class="px-4 pb-14"><div class="max-w-6xl mx-auto rounded-3xl bg-gradient-to-r from-brand to-cyan text-white p-8 flex flex-wrap items-center justify-between gap-5">'
                f'<div><h2 class="text-2xl font-extrabold">{t(h)}</h2><p class="text-white/90">{t(d)}</p></div>'
                f'<a href="{href}" class="bg-accent font-semibold rounded-full px-6 py-3">{t(label) if label else u["go"]} {arrow}</a></div></section>\n')
    def faq(items):
        return '<div class="space-y-3">' + ''.join(f'<details class="bg-white rounded-xl border p-4"><summary class="font-semibold cursor-pointer">{t(q)}</summary><p class="text-slate-600 mt-2 text-sm">{t(a)}</p></details>' for q, a in items) + '</div>'
    def field(name, label, typ='text', req=True):
        star = ' *' if req else ''
        return f'<label class="block text-sm font-medium">{label}{star}<input name="{name}" type="{typ}" {"required" if req else ""} class="mt-1 w-full border rounded-xl px-3 py-2"></label>'
    def form():
        return (f'<form data-form data-ok="{u["ok"]}" data-bad="{u["bad"]}" novalidate class="bg-white rounded-2xl p-6 shadow-sm border space-y-4">'
                f'<div class="grid sm:grid-cols-2 gap-4">{field("name", u["name"])}{field("email", u["email"], "email")}{field("phone", u["phone"], "tel", False)}{field("subject", u["subject"])}</div>'
                f'<label class="block text-sm font-medium">{u["msg"]} *<textarea name="msg" rows="5" required class="mt-1 w-full border rounded-xl px-3 py-2"></textarea></label>'
                f'<button class="bg-accent text-white font-semibold rounded-full px-6 py-3">{u["send"]} {arrow}</button><p class="form-msg" role="status"></p></form>')
    def tile(i, ti, cat):
        if i.startswith('img:'):
            src = f'../assets/images/{i[4:]}.webp'
            return (f'<button class="zoom item aspect-[4/3] rounded-2xl overflow-hidden" data-cat="{cat}" data-icon="" data-img="{src}" data-title="{t(ti)}" aria-label="{t(ti)}">'
                    f'<img src="{src}" alt="{t(ti)}" loading="lazy" class="w-full h-full object-cover hover:scale-105 transition"></button>')
        return f'<button class="zoom item aspect-[4/3] rounded-2xl bg-gradient-to-br from-soft to-cyan/30 grid place-items-center text-6xl hover:scale-[1.02] transition" data-cat="{cat}" data-icon="{i}" data-title="{t(ti)}" aria-label="{t(ti)}">{i}</button>'

    P_ = {}  # slug -> (title, lead, body_html)
    # ---------- 02 ABOUT ----------
    P_['about'] = (('About Us', 'من نحن'), ('A digital learning partner for a better future.', 'شريك تعلم رقمي لمستقبل أفضل.'),
      sec(('Our Story', 'قصتنا'), para(('EMicroLearn was founded to use technology and creativity to make quality education more engaging, flexible and accessible.', 'تأسست EMicroLearn لتسخير التقنية والإبداع لجعل التعليم الجيد أكثر تفاعلاً ومرونة وإتاحة.'))) +
      sec(('Vision & Mission', 'الرؤية والرسالة'), grid([card('🎯', ('Our Mission', 'رسالتنا'), ('Deliver innovative and inclusive digital learning.', 'تقديم تعلم رقمي مبتكر وشامل.')),
        card('👁️', ('Our Vision', 'رؤيتنا'), ('A leading EdTech platform enabling lifelong learning.', 'منصة تقنية تعليمية رائدة تتيح التعلم مدى الحياة.'))], 'lg:grid-cols-2'), soft=True) +
      sec(('Core Values', 'قيمنا'), grid([card('💡', ('Innovation', 'الابتكار'), ('Turning ideas into learning.', 'تحويل الأفكار إلى تعلم.')), card('🧒', ('Learner-Centered', 'المتعلم أولاً'), ('Designed for real needs.', 'مصمم لاحتياجات حقيقية.')),
        card('🏅', ('Quality', 'الجودة'), ('Reliable, rich content.', 'محتوى موثوق وغني.')), card('🤝', ('Collaboration', 'التعاون'), ('Strong partnerships.', 'شراكات قوية.')), card('🌍', ('Inclusion', 'الشمول'), ('Education for everyone.', 'تعليم للجميع.'))])) +
      sec(('Our Team', 'فريقنا'), para(('A team of educators, technologists and creative professionals united by one mission. (Team members to be added after approval.)', 'فريق من التربويين والتقنيين والمبدعين يجمعهم هدف واحد. (يُضاف أعضاء الفريق بعد الاعتماد.)')), soft=True) +
      cta(('Let’s shape the future of learning together', 'لنصنع مستقبل التعلم معاً'), ('Explore our solutions or get in touch.', 'استكشف حلولنا أو تواصل معنا.')))
    # ---------- 03 SERVICES ----------
    P_['services'] = (('Our Services', 'خدماتنا'), ('Integrated digital learning solutions for everyone.', 'حلول تعلم رقمية متكاملة للجميع.'),
      sec(('Explore Our Services', 'استكشف خدماتنا'), '<div id="services-grid" class="grid gap-5 sm:grid-cols-2 lg:grid-cols-3"></div>') +
      sec(('How It Works', 'كيف نعمل'), steps([(('Choose a service', 'اختر الخدمة'), ('Pick what fits your needs.', 'اختر ما يناسب احتياجك.')), (('Get ready', 'جهّز بيئتك'), ('Set up your account.', 'أنشئ حسابك.')),
        (('Learn & engage', 'تعلّم وتفاعل'), ('Use content and live sessions.', 'استخدم المحتوى والحصص.')), (('Track progress', 'تابع تقدمك'), ('Measure your results.', 'قس نتائجك.'))]), soft=True) +
      cta(('Start your digital learning journey', 'ابدأ رحلتك التعليمية الرقمية'), ('Request a demo today.', 'اطلب عرضاً اليوم.'), u['demo']))
    # ---------- 04 INTERACTIVE BOOKS ----------
    P_['interactive-books'] = (('Interactive Books (IBOOK)', 'الكتب التفاعلية (IBOOK)'), ('Rich, media-powered books that bring knowledge to life.', 'كتب غنية بالوسائط تجعل المعرفة حيّة.'),
      sec(('Powerful Features', 'مزايا قوية'), grid([card('🎬', ('Multimedia', 'وسائط متعددة'), ('Video, audio, animation.', 'فيديو وصوت ورسوم متحركة.')), card('🧩', ('Activities', 'أنشطة'), ('Quizzes, drag & drop.', 'اختبارات وسحب وإفلات.')),
        card('🔬', ('Rich resources', 'موارد غنية'), ('Images and simulations.', 'صور ومحاكاة.')), card('🎮', ('Games', 'ألعاب'), ('Learn through challenge.', 'تعلم عبر التحدي.')), card('📈', ('Progress tracking', 'تتبع التقدم'), ('Monitor achievement.', 'راقب الإنجاز.')), card('📶', ('Online & offline', 'متصل وغير متصل'), ('Anytime, anywhere.', 'في أي وقت ومكان.'))])) +
      sec(('Sample Books', 'نماذج من الكتب'), grid([card('img:book-1', ('Science', 'العلوم'), ('Grade 7 sample', 'نموذج للصف السابع')), card('img:book-2', ('Mathematics', 'الرياضيات'), ('Grade 8 sample', 'نموذج للصف الثامن')), card('img:book-3', ('English', 'اللغة الإنجليزية'), ('Grade 9 sample', 'نموذج للصف التاسع')), card('img:book-4', ('Arabic Language', 'اللغة العربية'), ('Grade 7 sample', 'نموذج للصف السابع')), card('img:book-5', ('Social Studies', 'الدراسات الاجتماعية'), ('Grade 8 sample', 'نموذج للصف الثامن'))]), soft=True) +
      cta(('Bring your curriculum to life', 'أحيِ منهجك'), ('Ask for an interactive books demo.', 'اطلب عرضاً للكتب التفاعلية.'), u['demo']))
    # ---------- 05 LANGUAGE LEARNING ----------
    P_['language-learning'] = (('Language Learning', 'تعليم اللغات'), ('Learn languages through interactive lessons and real practice.', 'تعلم اللغات عبر دروس تفاعلية وتطبيق عملي.'),
      sec(('Languages & Levels', 'اللغات والمستويات'), grid([card('🇬🇧', ('English', 'الإنجليزية'), ('Beginner to advanced', 'من المبتدئ إلى المتقدم')), card('🇸🇦', ('Arabic', 'العربية'), ('Beginner to advanced', 'من المبتدئ إلى المتقدم')), card('🇫🇷', ('French', 'الفرنسية'), ('Beginner to intermediate', 'من المبتدئ إلى المتوسط'))])) +
      sec(('Our Method', 'منهجيتنا'), steps([(('Assess', 'تقييم'), ('Find your level.', 'حدد مستواك.')), (('Learn', 'تعلّم'), ('Interactive lessons.', 'دروس تفاعلية.')), (('Practice', 'تدرّب'), ('Real-life scenarios.', 'مواقف واقعية.')), (('Improve', 'تطوّر'), ('Smart feedback.', 'تغذية راجعة ذكية.'))]), soft=True) +
      cta(('Start learning a language', 'ابدأ تعلم لغة'), ('Talk to us about the right level.', 'تحدث معنا عن المستوى المناسب.')))
    # ---------- 06 LIVE LESSONS ----------
    P_['live-lessons'] = (('Live Virtual Lessons', 'الحصص الافتراضية'), ('Real-time interactive classes with expert instructors.', 'حصص مباشرة وتفاعلية مع معلمين مختصين.'),
      sec(('About the Service', 'عن الخدمة'), para(('Join live sessions from anywhere with interactive tools, discussion and instant feedback.', 'انضم إلى حصص مباشرة من أي مكان مع أدوات تفاعلية ونقاش وتغذية راجعة فورية.'))) +
      sec(('How a Lesson Works', 'آلية الحصة'), steps([(('Book', 'احجز'), ('Choose a session.', 'اختر حصة.')), (('Join', 'انضم'), ('Open the link.', 'افتح الرابط.')), (('Interact', 'تفاعل'), ('Ask and practice.', 'اسأل وتدرب.')), (('Review', 'راجع'), ('Revisit materials.', 'راجع المواد.'))]), soft=True) +
      sec(('Benefits', 'المزايا'), bullets([('Expert instructors', 'معلمون مختصون'), ('Small interactive groups', 'مجموعات صغيرة تفاعلية'), ('Flexible schedules', 'مواعيد مرنة'), ('Works on any device', 'يعمل على كل الأجهزة')])) +
      cta(('Need more information?', 'تحتاج معلومات أكثر؟'), ('Our team will get back to you.', 'سيرد عليك فريقنا.'), ('Request Information', 'اطلب معلومات')))
    # ---------- 07 DIGITAL LIBRARY (search + categories + empty state) ----------
    res = [('📘', ('Science eBook', 'كتاب العلوم'), 'books'), ('📗', ('Math Workbook', 'دفتر الرياضيات'), 'books'), ('🎧', ('Story Audiobook', 'كتاب صوتي قصصي'), 'audio'),
           ('🎧', ('Arabic Poetry Audio', 'شعر عربي صوتي'), 'audio'), ('🎞️', ('Cell Biology Video', 'فيديو علم الخلية'), 'video'), ('🎞️', ('Geometry Basics Video', 'أساسيات الهندسة'), 'video')]
    P_['digital-library'] = (('Digital Library', 'المكتبة الرقمية'), ('A diverse collection of eBooks, audio, video and learning resources.', 'مجموعة متنوعة من الكتب والصوتيات والفيديو والموارد.'),
      sec(('Browse Resources', 'تصفح الموارد'), tools([('books', ('eBooks', 'كتب')), ('audio', ('Audio', 'صوتيات')), ('video', ('Video', 'فيديو'))]) +
        grid([card(i, n, ('Sample resource', 'مورد تجريبي'), c) for i, n, c in res])) +
      cta(('Want your content here?', 'تريد إضافة محتواك؟'), ('Talk to us about resources.', 'تحدث معنا عن الموارد.')))
    # ---------- 08 GAMES ----------
    P_['educational-games'] = (('Educational Games', 'الألعاب التعليمية'), ('Fun games that build knowledge and problem-solving skills.', 'ألعاب ممتعة تبني المعرفة ومهارات حل المشكلات.'),
      sec(('Game Categories', 'تصنيفات الألعاب'), tools([('math', ('Math', 'رياضيات')), ('lang', ('Languages', 'لغات')), ('logic', ('Logic', 'منطق'))]) +
        grid([card('img:book-2', ('Number Quest', 'مغامرة الأرقام'), ('Practice arithmetic.', 'تدرب على الحساب.'), 'math'), card('img:lang-girl', ('Word Builder', 'بنّاء الكلمات'), ('Grow vocabulary.', 'نمِّ مفرداتك.'), 'lang'),
                    card('img:svc-5', ('Puzzle Lab', 'مختبر الألغاز'), ('Train critical thinking.', 'درّب التفكير الناقد.'), 'logic')])) +
      sec(('Learning Goals', 'أهداف التعلم'), bullets([('Critical thinking', 'التفكير الناقد'), ('Problem solving', 'حل المشكلات'), ('Curriculum alignment', 'التوافق مع المنهج'), ('Motivation through play', 'التحفيز عبر اللعب')]), soft=True) +
      cta(('Make learning fun', 'اجعل التعلم ممتعاً'), ('See the games in a demo.', 'شاهد الألعاب في عرض.'), u['demo']))
    # ---------- 09 STRATEGIES ----------
    P_['education-strategies'] = (('Education Strategies', 'استراتيجيات التعليم'), ('Proven methods and tools to improve teaching and learning.', 'أساليب وأدوات مجربة لتحسين التعليم والتعلم.'),
      sec(('Our Methods', 'منهجياتنا'), grid([card('🧒', ('Learner-centered', 'المتعلم محور العملية'), ('Content around learner needs.', 'محتوى حول احتياجات المتعلم.')), card('🧩', ('Interactive content', 'محتوى تفاعلي'), ('Active participation.', 'مشاركة فعالة.')), card('📱', ('Flexible access', 'وصول مرن'), ('Learn anywhere.', 'تعلم في أي مكان.'))])) +
      sec(('Learning Goals', 'أهداف التعلم'), bullets([('Deep understanding', 'فهم عميق'), ('Applying knowledge', 'تطبيق المعرفة'), ('Skill development', 'تنمية المهارات'), ('Independence', 'الاستقلالية')]), soft=True) +
      sec(('Support for Teachers & Institutions', 'دعم المعلمين والمؤسسات'), para(('Training, ready resources and guidance to apply these strategies in classrooms.', 'تدريب وموارد جاهزة وإرشاد لتطبيق هذه الاستراتيجيات في الصفوف.'))) +
      cta(('Plan your strategy with us', 'خطط استراتيجيتك معنا'), ('We support schools and teachers.', 'ندعم المدارس والمعلمين.')))
    # ---------- 10 GALLERY ----------
    P_['gallery'] = (('Photo Gallery', 'معرض الصور'), ('Moments from our activities and learning environments.', 'لقطات من أنشطتنا وبيئات التعلم.'),
      sec(('Gallery', 'المعرض'), tools([('events', ('Events', 'فعاليات')), ('classes', ('Classes', 'حصص')), ('team', ('Team', 'فريق'))]) +
        grid([tile(i, n, c) for i, n, c in [('img:team', ('Workshop', 'ورشة'), 'events'), ('img:hero-girl', ('Graduation', 'تخرج'), 'events'), ('img:svc-3', ('Live class', 'حصة مباشرة'), 'classes'), ('img:lib-girl', ('Reading hour', 'ساعة قراءة'), 'classes'),
          ('img:art-3', ('Team day', 'يوم الفريق'), 'team'), ('img:art-1', ('School visit', 'زيارة مدرسة'), 'events'), ('img:svc-5', ('Game session', 'جلسة ألعاب'), 'classes'), ('img:art-2', ('Partners meeting', 'لقاء الشركاء'), 'team')]], 'lg:grid-cols-4') +
        '<!-- TODO: replace tiles with real licensed photos -->'))
    # ---------- 11 BLOG ----------
    arts = [('img:art-1', ('The Role of Interactive Books', 'دور الكتب التفاعلية'), 'learning'), ('img:art-3', ('Effective Language Learning', 'تعلم اللغات بفعالية'), 'languages'), ('img:svc-3', ('The Value of Live Lessons', 'قيمة الحصص المباشرة'), 'edtech'),
            ('img:svc-5', ('Games that Boost Engagement', 'ألعاب تعزز التفاعل'), 'learning'), ('img:art-2', ('AI in Education', 'الذكاء الاصطناعي في التعليم'), 'edtech'), ('img:svc-4', ('Digital Library Tips', 'نصائح المكتبة الرقمية'), 'learning')]
    P_['blog'] = (('Articles & Insights', 'المدونة والمقالات'), ('Tips, ideas and news about digital education.', 'نصائح وأفكار وأخبار عن التعليم الرقمي.'),
      sec(('Latest Articles', 'أحدث المقالات'), tools([('learning', ('Learning', 'تعلم')), ('languages', ('Languages', 'لغات')), ('edtech', ('EdTech', 'تقنية'))]) +
        grid([card(i, n, ('Sample summary — replace with real article text.', 'ملخص تجريبي — يُستبدل بنص المقال.'), c, 'article.html') for i, n, c in arts])))
    # ---------- 12 ARTICLE DETAIL ----------
    P_['article'] = (('The Role of Interactive Books', 'دور الكتب التفاعلية'), ('Nov 18, 2026 · Learning', '18 نوفمبر 2026 · تعلم'),
      sec(('', ''), para(('Sample article body. Interactive books combine text, audio, video and activities so learners stay engaged and remember more. Replace this text with approved content.', 'نص مقال تجريبي. تجمع الكتب التفاعلية بين النص والصوت والفيديو والأنشطة ليبقى المتعلم منخرطاً ويتذكر أكثر. استبدل هذا النص بمحتوى معتمد.')) +
        f'<div class="mt-6 flex gap-3 items-center"><span class="font-semibold">{u["share"]}:</span>' + ''.join(f'<a href="#" class="border rounded-full px-3 py-1 text-sm hover:bg-soft">{n}</a>' for n in ['LinkedIn', 'X', 'Facebook']) + '</div>') +
      sec(('Related Articles', 'مقالات ذات صلة'), grid([card(i, n, ('', ''), c, 'article.html') for i, n, c in arts[1:4]]), soft=True))
    # ---------- 13 PARTNERS ----------
    P_['partners'] = (('Our Partners', 'شركاؤنا'), ('Working with leading organizations to deliver great learning experiences.', 'نعمل مع جهات رائدة لتقديم تجارب تعلم متميزة.'),
      sec(('Approved Partners', 'الشركاء المعتمدون'), grid([f'<div class="h-24 rounded-xl border border-dashed grid place-items-center text-slate-400 text-sm">{t(("Partner logo", "شعار الشريك"))}</div>' for _ in range(8)], 'lg:grid-cols-4') + '<!-- TODO: add approved partners only -->') +
      sec(('How We Collaborate', 'كيف نتعاون'), para(('We partner on content, technology and training to widen access to quality education.', 'نتشارك في المحتوى والتقنية والتدريب لتوسيع الوصول إلى تعليم جيد.')), soft=True) +
      cta(('Become a partner', 'كن شريكاً'), ('Let’s build together.', 'لنبنِ معاً.'), ('Partner With Us', 'شاركنا')))
    # ---------- 14 CONTACT ----------
    info = grid([card('📞', ('Call Us', 'اتصل بنا'), '(+970) 2 123 4567'), card('✉️', ('Email', 'البريد'), 'info@emicrolearn.com'), card('📍', ('Location', 'الموقع'), ('Palestine', 'فلسطين')), card('🕘', ('Hours', 'الدوام'), ('Sun–Thu 9:00–19:30', 'الأحد–الخميس 9:00–19:30'))], 'lg:grid-cols-4')
    P_['contact'] = (('Contact Us', 'اتصل بنا'), ('Have a question or want to partner? We’d love to hear from you.', 'لديك سؤال أو تريد شراكة؟ يسعدنا سماعك.'),
      sec(('', ''), info) + sec(('Send Us a Message', 'أرسل لنا رسالة'), '<div class="grid lg:grid-cols-2 gap-6">' + form() +
        f'<div class="rounded-2xl bg-soft grid place-items-center min-h-64 text-slate-500 text-center p-6">🗺️<br>{t(("Map placeholder — add embed when the address is approved", "مكان الخريطة — تُضاف عند اعتماد العنوان"))}</div></div>') +
      sec(('Frequently Asked Questions', 'الأسئلة الشائعة'), faq([(('What services do you offer?', 'ما الخدمات التي تقدمونها؟'), ('Interactive books, language learning, live lessons, a digital library and games.', 'الكتب التفاعلية وتعلم اللغات والحصص المباشرة والمكتبة والألعاب.')),
        (('How can I request a demo?', 'كيف أطلب عرضاً؟'), ('Send us a message using the form above.', 'أرسل لنا رسالة عبر النموذج أعلاه.')), (('Do you support schools?', 'هل تدعمون المدارس؟'), ('Yes, we support schools and institutions.', 'نعم، ندعم المدارس والمؤسسات.'))]), soft=True))

    legal = lambda ti, la: (ti, la, sec(('', ''), para(('Placeholder text. Replace with the approved legal wording before publishing.', 'نص مؤقت. يُستبدل بالنص القانوني المعتمد قبل النشر.'))))
    P_['privacy'] = legal(('Privacy Policy', 'سياسة الخصوصية'), ('How we handle your data.', 'كيف نتعامل مع بياناتك.'))
    P_['terms'] = legal(('Terms of Use', 'شروط الاستخدام'), ('Rules for using EMicroLearn.', 'قواعد استخدام EMicroLearn.'))
    for slug, (title, lead, body) in P_.items():
        crumb = f'<nav class="text-sm text-slate-500 mb-3" aria-label="breadcrumb"><a href="index.html" class="hover:text-brand">{u["home"]}</a> › <span>{t(title)}</span></nav>'
        himg = HERO.get(slug)
        pic = f'<img src="../assets/images/{himg}.webp" alt="" class="rounded-3xl shadow-xl w-full h-60 md:h-72 object-cover">' if himg else ''
        hero = (f'<section class="bg-gradient-to-br from-soft via-white to-cyan/20"><div class="max-w-6xl mx-auto px-4 py-12 grid md:grid-cols-2 gap-8 items-center"><div>{crumb}'
                f'<h1 class="text-4xl font-extrabold mb-3">{t(title)}</h1><p class="text-lg text-slate-600 max-w-xl">{t(lead)}</p></div>{pic}</div></section>\n')
        page = HEAD.replace('__L__', lang).replace('__D__', 'ltr' if lang == 'en' else 'rtl').replace('__T__', t(title)).replace('__M__', t(lead)) \
                   .replace('__F__', slug + '.html').replace('__FONT__', 'Inter' if lang == 'en' else 'Cairo') + hero + body + TAIL
        open(f'{ROOT}/{lang}/{slug}.html', 'w', encoding='utf-8').write(page)

for l in ('en', 'ar'): make(l)
print('pages:', len(os.listdir(f'{ROOT}/en')), len(os.listdir(f'{ROOT}/ar')))
