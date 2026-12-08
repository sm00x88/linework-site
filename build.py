#!/usr/bin/env python3
"""Builds the Linework website (lineworkstudio.co.uk) from src/ and the pages below.

    python3 build.py

Writes index.html, one folder per page (e.g. architects/index.html), 404.html, sitemap.xml and robots.txt.
Every page shares the header, footer and styles.css. Keep claims true to what Linework actually does.
"""
import json, html, os, datetime

SITE = 'https://lineworkstudio.co.uk'
TODAY = datetime.date.today().isoformat()
EMAIL = 'hello@lineworkstudio.co.uk'
GUIDE = 'https://github.com/sm00x88/Datum-updates/raw/main/downloads/Linework-User-Guide.pdf'

LOGO_SVG = ('<svg viewBox="18 7 115 90" aria-hidden="true"><path d="M28 12V91" fill="none" stroke="currentColor" stroke-width="5"/>'
            '<rect x="28" y="26" width="48" height="10" rx="1" fill="currentColor"/><rect x="43" y="42" width="45" height="10" rx="1" fill="#263944"/>'
            '<rect x="58" y="58" width="47" height="10" rx="1" fill="#667d90"/><path d="M28 80H118" fill="none" stroke="currentColor" stroke-width="5"/>'
            '<circle cx="121" cy="80" r="7" fill="currentColor"/></svg>')

HEADER = f'''<header class="top"><div class="wrap">
 <a class="brand" href="/" aria-label="Linework home">{LOGO_SVG}<span>LINEWORK</span></a>
 <nav class="links" aria-label="Main">
  <a href="/#how">How it works</a><a href="/#studios">Who it’s for</a><a href="/#pricing">Pricing</a><a href="/guides/">Guides</a><a href="/#faq">FAQ</a>
  <a class="btn primary" href="/#contact">Join the launch list</a>
 </nav>
</div></header>'''

FOOTER = f'''<footer><div class="wrap">
 <div class="foot-cols">
  <div><h4>Who it’s for</h4><a href="/architects/">Architects</a><a href="/interior-designers/">Interior designers</a><a href="/landscape-architects/">Landscape architects</a><a href="/graphic-design-studios/">Graphic and brand studios</a></div>
  <div><h4>Guides</h4><a href="/guides/architecture-project-management-software/">Choosing architecture software</a><a href="/free-programme-template/">Free programme template</a><a href="/guides/feast-or-famine/">Feast or famine</a><a href="/resource-planning/">Resource planning</a><a href="/guides/pricing-a-design-job/">Pricing a job</a><a href="/guides/architecture-project-programme/">Architecture programmes</a><a href="/guides/staff-capacity-planning/">Staff capacity</a><a href="/guides/fee-burn/">Fee burn</a><a href="/guides/half-day-planning/">Planning in half days</a></div>
  <div><h4>Compare</h4><a href="/compare/spreadsheets/">vs a spreadsheet</a><a href="/compare/resource-guru/">vs Resource Guru</a><a href="/compare/float/">vs Float</a><a href="/compare/monday/">vs monday.com</a><a href="/compare/monograph/">vs Monograph</a></div>
  <div><h4>Linework</h4><a href="/about/">About</a><a href="/no-subscription/">No subscription</a><a href="{GUIDE}">User guide (PDF)</a><a href="mailto:{EMAIL}">Get in touch</a><a href="/privacy/">Privacy</a></div>
 </div>
 <div class="foot-legal"><span>© 2026 Ruby Software Systems. All rights reserved.</span><span>Linework was called DATUM until version 1.5.</span></div>
</div></footer>'''

ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "Ruby Software Systems", "url": SITE + "/",
       "logo": SITE + "/img/icon-180.png", "email": EMAIL}
APP = {"@type": "SoftwareApplication", "@id": SITE + "/#app", "name": "Linework",
       "alternateName": "DATUM",
       "applicationCategory": "BusinessApplication", "applicationSubCategory": "Resource planning and project scheduling",
       "operatingSystem": "Windows, macOS", "url": SITE + "/", "image": SITE + "/img/og.png",
       "description": "Resource planning and project programme software for design studios: programme each job in half days, see every person across every job, and track fee burn. One-off licence, no subscription.",
       "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-GB"}


def page(path, title, description, main, schema_extra=None, crumbs=None):
    url = SITE + path
    graph = [ORG, APP, {"@type": "WebPage", "@id": url, "url": url, "name": title, "description": description,
                        "isPartOf": {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "Linework",
                                     "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-GB"},
                        "about": {"@id": SITE + "/#app"}, "inLanguage": "en-GB"}]
    if crumbs:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(crumbs)]})
    if schema_extra:
        graph.extend(schema_extra)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    t, d = html.escape(title), html.escape(description)
    crumb_html = ''
    if crumbs:
        crumb_html = '<nav class="crumbs wrap" aria-label="Breadcrumb">' + ' › '.join(
            (f'<a href="{p}">{html.escape(n)}</a>' if i < len(crumbs) - 1 else f'<span>{html.escape(n)}</span>')
            for i, (n, p) in enumerate(crumbs)) + '</nav>'
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Linework">
<meta property="og:locale" content="en_GB">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/img/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{SITE}/img/og.png">
<meta name="theme-color" content="#1f2b32">
<link rel="icon" href="/img/icon-64.png">
<link rel="apple-touch-icon" href="/img/icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<script defer src="/site.js"></script>
<script type="application/ld+json">
{ld}
</script>
</head>
<body>

{HEADER}
{crumb_html}
<main>
{main.replace('@@PAGE@@', html.escape(path, quote=True))}
</main>

{FOOTER}
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "9d6cba94c74745fdb527f79ac8023764"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
'''


def cta(heading='Get the launch email'):
    return f'''<section class="alt contact" id="contact"><div class="wrap">
 <h2>{heading}</h2>
 <p class="intro">Leave your email and we’ll let you know when pricing and the free 30-day trial are available.</p>
 <form class="launch-form" name="launch" method="POST" action="/launch-thanks/" data-netlify="true" netlify-honeypot="website">
  <input type="hidden" name="form-name" value="launch">
  <label for="launch-email">Email address</label>
  <div class="signup-row"><input id="launch-email" type="email" name="email" autocomplete="email" maxlength="254" required><button class="btn primary">Notify me at launch</button></div>
  <input type="hidden" name="page" value="@@PAGE@@">
  <label hidden>Leave empty <input name="website" tabindex="-1" autocomplete="off"></label>
  <p class="consent">We’ll only use your email to tell you about Linework’s launch, and you can ask us to remove it at any time. <a href="/privacy/">Privacy notice</a>.</p>
  <p class="signup-status" role="status"></p>
 </form>
 <p class="note">Questions about your studio? <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></section>'''


def landing(kicker, h1, lead, image, alt, sections, related):
    body = [f'''<section class="hero sub"><div class="wrap">
 <div class="kicker">{kicker}</div>
 <h1>{h1}</h1>
 <p class="lead">{lead}</p>
 <div class="cta"><a class="btn primary" href="#contact">Notify me at launch</a><a class="btn ghost" href="/#how">See how it works</a></div>
 <p class="note">Windows and Mac. Runs on your own computers. One-off licence, no subscription.</p>
 <div class="shot"><img src="/img/{image}" alt="{html.escape(alt)}"></div>
</div></section>
<section><div class="wrap prose">''']
    for h, paras in sections:
        body.append(f'<h2>{h}</h2>')
        for p in paras:
            body.append(p if p.startswith('<') else f'<p>{p}</p>')
    body.append('<h2>Also on this site</h2><ul class="related">' + ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in related) + '</ul>')
    body.append('</div></section>')
    body.append(cta())
    return '\n'.join(body)


# ---------------------------------------------------------------- FAQ (home)
FAQ = [
    ("Is Linework a subscription?",
     "No. Linework is a one-off licence. It includes a year of updates; after that it keeps working, and you renew only if you want the newer versions."),
    ("Can I use Linework to quote for new work?",
     "Yes: it was designed for it. Plan the job as a quote, with its stages, the people who’d do it and the deadline. Linework works out the fee from the time planned and each person’s charge-out rate. Tick Include quotes in Studio to see whether the team could take it on. When you win the job, switch it to Live."),
    ("Who is Linework for?",
     "Design studios of every kind: architects, interior designers, landscape architects, graphic and brand studios, product designers, planning consultants and visualisation studios. It suits small and medium teams that plan creative work around people and deadlines."),
    ("Does it work on Mac as well as Windows?",
     "Yes. Linework runs on Windows and Mac, and there is an Android version too."),
    ("Is Linework timesheet or accounting software?",
     "No. Linework plans the work: who is doing what, when, and whether each job’s fee is holding up. It won’t ask your team to log every hour, and it doesn’t do invoicing or bookkeeping."),
    ("Do we need a server or a cloud account?",
     "No cloud account. Linework runs on your own computers. To share one studio across the office, one computer hosts it and the others join over your office network."),
    ("Does it handle leave, bank holidays and part-time staff?",
     "Yes. Linework knows UK bank holidays, and keeps each person’s working days, leave and office closures in one place, so programmes and capacity take them into account."),
    ("Can I send a programme to a client?",
     "Yes. Export a clean PDF programme, on the paper size you choose, with your practice logo at the top."),
    ("Who is licensed?",
     "A licence covers the people who sign in to Linework. You can plan work for people who never open it at no extra cost."),
    ("Can we try it first?",
     "A free 30-day trial will be available at launch. Join the launch list and we’ll email you when it opens."),
]


def faq_section():
    items = ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in FAQ)
    return f'''<section id="faq"><div class="wrap">
 <div class="kicker">Questions</div>
 <h2>Frequently asked questions</h2>
 <div class="faq">{items}</div>
</div></section>'''


FAQ_LD = {"@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

RELATED_ALL = [("Linework for architects", "/architects/"), ("Linework for interior designers", "/interior-designers/"),
               ("Linework for landscape architects", "/landscape-architects/"), ("Linework for graphic and brand studios", "/graphic-design-studios/"),
               ("Resource planning for small design studios: a guide", "/resource-planning/"), ("Project planning software with no subscription", "/no-subscription/"),
               ("Free project programme template (Excel)", "/free-programme-template/"), ("How Linework compares", "/compare/"),
               ("Choosing project software for an architecture practice", "/guides/architecture-project-management-software/")]


def related(skip):
    return [r for r in RELATED_ALL if r[1] != skip]


PAGES = []

# ---------------------------------------------------------------- Home
home = open('src/home.html').read().replace('@@FAQ@@', faq_section()).replace('@@CONTACT@@', cta())
VIDEO_LD = {"@type": "VideoObject", "name": "From a slipped survey to a revised studio workload",
            "description": "Move a survey, see linked work shift and hand work to someone with capacity.",
            "thumbnailUrl": SITE + "/img/survey-demo.webp", "uploadDate": "2026-12-03", "duration": "PT23S",
            "contentUrl": SITE + "/img/survey-demo.mp4", "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-GB"}
PAGES.append(('/', page('/', 'Linework · Project planning software for architects & design studios',
                        'Quoting, resource planning and programme software for design studios. Price jobs from the plan, see who’s free and track fee burn. Windows and Mac, no subscription.',
                        home, [FAQ_LD, VIDEO_LD])))

# ---------------------------------------------------------------- Architects
PAGES.append(('/architects/', page('/architects/', 'Project software for architects: programmes, resourcing & fees · Linework',
    'Architectural project software for UK practices: programme RIBA stages and planning applications, quote from the plan, see who’s free and track fees. No subscription.',
    landing('For architects', 'Project software for architects: programmes, people and fees',
            'Linework was born in an architectural studio. Programme each job from appointment to planning submission and tender, see your whole team across every job, and know whether each fee is holding up.',
            'programme-chart.webp', 'A Linework programme for an architectural project, with tasks, milestones and who is doing what',
            [('Programmes that follow the way architects work', [
                'Start with a <a href="/guides/architecture-project-programme/">planning application programme</a> or a template for <strong>RIBA Stages 0–4</strong>, or copy a past job and move it to a new start date. Plan tasks to the half day (AM / PM), set milestones such as the pre-app meeting, planning submission and tender issue, and link tasks so a slipped survey moves everything after it.',
                'Linework knows UK bank holidays, your office closures and everyone’s leave, so the dates it gives you are dates your team can actually hit. When it’s time to show the client, export a clean PDF programme with your practice logo at the top.']),
             ('When the survey slips', [
                'Suppose the measured survey arrives two days late. Move the survey in Project and choose to move its linked tasks. You can see where concept design now falls before agreeing a revised issue date.',
                '<figure class="worked-example"><img src="/img/survey-programme.webp" width="1200" height="394" loading="lazy" alt="Site survey and concept design linked on the Linework programme"><figcaption>The survey and concept design are linked. A change to one can carry through to the next.</figcaption></figure>',
                'Then check the revised week in Studio. In this example Alex has 5½ days booked into a five-day week. Mia has three days free. Moving the half-day handover to Mia would bring Alex back to five days.',
                '<figure class="worked-example capacity"><img src="/img/capacity-detail.webp" width="542" height="633" loading="lazy" alt="Alex is half a day over capacity. Mia has three days free in the same week."><figcaption>The workload breakdown shows where the extra half day comes from and who can take it.</figcaption></figure>']),
             ('Who’s free for the next job?', [
                'Linework Studio shows your whole team across the coming weeks: who’s fully booked, who has two days free, and when each person is next free. A red box means someone has more work than time. Click it to see what that week is made of and hand tasks to whoever has room.',
                'Departments let your planning, technical and visualisation teams each see their own people, or the whole practice at once.']),
             ('Is the fee holding up?', [
                'For every live job, Linework compares the fee spent so far with how far through the work you are, and gives a plain answer: on pace, a little fast, or burning too fast. Fees can be split by section or stage, so you can see which part of a job is eating the budget.',
                'They’re planning figures to help you quote and steer, not accounts.']),
             ('Quotes and live jobs side by side', [
                'Keep fee proposals as quotes until they’re won, then switch them to live. The fee pipeline shows what’s secured and what’s still potential, so you can see whether the studio can take on the next commission.']),
             ('Made for small and medium practices', [
                'Linework isn’t practice-management software and won’t turn into timesheets. It runs on your own computers, can be shared across the office network, and is bought once rather than rented. <a href="/no-subscription/">Why no subscription?</a>'])],
            related('/architects/')),
    crumbs=[('Home', '/'), ('For architects', '/architects/')])))

# ---------------------------------------------------------------- Interior designers
PAGES.append(('/interior-designers/', page('/interior-designers/', 'Resource scheduling for interior designers · Linework',
    'Simple project planning and resource scheduling for interior design studios. Programme every scheme, see who’s free and track fees. No subscription.',
    landing('For interior designers', 'Project planning and resource scheduling for interior design studios',
            'Plan every scheme from concept to completion, see who in the studio has time for the next project, and keep an eye on whether each fee is holding up. Simple enough to use without a manual.',
            'studio.webp', 'Linework Studio showing an interior design team’s workload across the coming weeks',
            [('A programme for every scheme', [
                'Start from the built-in <strong>interiors</strong> template or a copy of a past project, then shape it to the job: concept, design development, specification and the stages on site. Plan in half days, set the dates the client cares about as milestones, and mark fixed dates that should never move automatically.',
                'Export a tidy PDF programme with your studio’s logo to share with clients and contractors.']),
             ('See the whole studio at once', [
                'With several schemes running at once, it’s easy to lose track of who’s doing what. Linework Studio puts every designer’s next few weeks on one screen, with over-booked weeks in red and the date each person is next free. Hand tasks to someone with time free in a few clicks, and undo it if you change your mind.']),
             ('Know which projects are eating the fee', [
                'Every live project is listed worst first, with the fee spent so far against progress and a plain verdict on pace. Look back to any day, or print it for the weekly studio meeting.']),
             ('No timesheets, no subscription', [
                'Linework plans the work rather than policing it, so nobody has to log every hour. It runs on your own computers and is a one-off licence with a year of updates included.'])],
            related('/interior-designers/')),
    crumbs=[('Home', '/'), ('For interior designers', '/interior-designers/')])))

# ---------------------------------------------------------------- Landscape
PAGES.append(('/landscape-architects/', page('/landscape-architects/', 'Resource planning software for landscape architects · Linework',
    'Programme and resource planning for landscape architecture studios: plan projects in half days, see team capacity and track fees. No subscription.',
    landing('For landscape architects', 'Programme and resource planning for landscape architecture studios',
            'Plan each landscape project with its fixed dates and milestones, see who in the studio is free, and know which jobs are burning through their fees.',
            'programme-chart.webp', 'A Linework programme with tasks, milestones and linked dates',
            [('Programmes built around the dates that matter', [
                'Start from the built-in <strong>landscape</strong> template, or copy a past project. Set milestones for planning submissions and client reviews, and mark any date that must not move, so Linework never shifts it when other work slips. Linked tasks move together when a date changes, and you confirm before anything moves.']),
             ('Capacity across every project', [
                'Linework Studio shows each person’s workload across the coming weeks, including leave, part-time days and office closures. Spot an over-booked week early and hand tasks to someone with time free.']),
             ('Fees and pipeline', [
                'See every live project’s fee burn against progress, and the pipeline of secured and potential work, so you know when the studio can take on more.']),
             ('Simple, and yours', [
                'No cloud account, no timesheets and no subscription: Linework runs on your own computers and is bought once.'])],
            related('/landscape-architects/')),
    crumbs=[('Home', '/'), ('For landscape architects', '/landscape-architects/')])))

# ---------------------------------------------------------------- Graphic and brand
PAGES.append(('/graphic-design-studios/', page('/graphic-design-studios/', 'Resource scheduling for graphic design & brand studios · Linework',
    'Simple resource scheduling for graphic design and brand studios: see who’s free this week, plan projects and track fees. No subscription.',
    landing('For graphic design and brand studios', 'Resource scheduling for graphic design and brand studios',
            'Lots of projects, a small team and tight deadlines. Linework shows who’s free this week and next, keeps every project’s programme in one place, and tells you which jobs are burning through their fees.',
            'weekly.webp', 'The Linework weekly resource sheet: each designer’s week, day by day',
            [('Who’s free this week?', [
                'Linework Studio puts the whole team’s next few weeks on one screen: who’s fully booked, who has a day free and when everyone is next available. Print the <strong>weekly resource sheet</strong> for the Monday meeting or pin it on the wall.']),
             ('Plan projects in minutes', [
                'Start from the built-in <strong>brand and graphics</strong> template or a copy of a past job. Plan in half days, add milestones for client presentations and deadlines, and share a clean PDF timeline with the client.']),
             ('Quotes, pipeline and fees', [
                'Keep proposals as quotes until they’re signed, see the pipeline of secured and potential work, and check each live job’s fee burn against progress.']),
             ('Not another subscription', [
                'Linework is a one-off licence that runs on your own computers. Nobody has to fill in timesheets. <a href="/no-subscription/">Why we sell it this way</a>.'])],
            related('/graphic-design-studios/')),
    crumbs=[('Home', '/'), ('For graphic and brand studios', '/graphic-design-studios/')])))

# ---------------------------------------------------------------- Guide: resource planning
guide_main = f'''<section class="hero sub"><div class="wrap">
 <div class="kicker">Guide</div>
 <h1>Resource planning for small design studios</h1>
 <p class="lead">A practical guide to knowing who’s doing what, spotting busy weeks before they happen, and keeping fees under control, without turning your studio into a timesheet factory.</p>
</div></section>
<section><div class="wrap prose">
<h2>What resource planning means in a design studio</h2>
<p>Resource planning is matching the work you’ve promised to the people you’ve got. In a design studio that usually means three questions: who is working on what this week, who has time for the next job, and whether each job will be finished within its fee. A spreadsheet can answer one of those for a while. Answering all three, every week, is where it gets hard.</p>
<h2>1. Keep one list of people</h2>
<p>Everyone you plan work for belongs on one team list, with their usual working days, leave and an hourly rate, even if they never open the planning tool. Office closures and bank holidays belong there too. When every programme draws on the same list, a holiday booked once shows up in every job.</p>
<h2>2. Plan in half days</h2>
<p>Hours are too fine to plan with and weeks are too coarse. Half days (morning or afternoon) match how designers actually split their time between jobs, and they’re quick to adjust when something moves.</p>
<h2>3. Link the tasks that depend on each other</h2>
<p>If the survey slips, the drawings slip, and so does the submission. Linking dependent tasks means one change updates the rest of the programme, so the deadline you see is the real one.</p>
<h2>4. Look a few weeks ahead</h2>
<p>An over-booked week is easy to fix three weeks out and painful to fix on the Monday. Look across the whole team for the next six to eight weeks, find the red weeks, and move work to someone with time while there’s still room to do it.</p>
<h2>5. Compare fee spent with work done</h2>
<p>A job that has used 60% of its fee but is only 40% through is in trouble, however busy everyone feels. Compare the two for every live job, regularly, and act on the ones running fast.</p>
<h2>6. Don’t turn it into timesheets</h2>
<p>The point is planning, not policing. Plan the work, let the plan stand unless something was different, and confirm actual time only where it changes the picture.</p>
<h2>How Linework does it</h2>
<p>Linework was born in an architectural studio to do exactly this. <a href="/">Linework Studio</a> keeps one team with working days, rates, leave and closures; each job gets a programme in half days with linked tasks; the studio view shows every person across the coming weeks with over-booked weeks in red; and the Fees view compares fee spent with progress for every live job. It runs on your own computers and is a one-off licence.</p>
<h2>Also on this site</h2><ul class="related">{''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in related('/resource-planning/'))}</ul>
</div></section>
{cta()}'''
PAGES.append(('/resource-planning/', page('/resource-planning/', 'Resource planning for small design studios: a guide · Linework',
    'How small design studios can plan resources: one team list, half-day planning, looking weeks ahead and comparing fee spent with progress.',
    guide_main, [{"@type": "Article", "headline": "Resource planning for small design studios", "inLanguage": "en-GB",
                  "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "datePublished": "2026-12-02",
                  "mainEntityOfPage": SITE + "/resource-planning/", "image": SITE + "/img/og.png"}],
    crumbs=[('Home', '/'), ('Resource planning guide', '/resource-planning/')])))

# ---------------------------------------------------------------- No subscription
PAGES.append(('/no-subscription/', page('/no-subscription/', 'Project planning software with no subscription · Linework',
    'Project planning and resource scheduling software you buy once: a one-off licence with a year of updates and a 30-day free trial. For design studios.',
    landing('No subscription', 'Project planning software you buy once',
            'Most planning tools are rented by the month, for every person, for ever. Linework is a one-off licence: buy it once and keep it.',
            'fees.webp', 'The Linework Fees view: every live job’s fee burn side by side',
            [('How the licence works', [
                '<ul class="ticks"><li>A one-off licence for Linework Project and Linework Studio together, on Windows and Mac.</li><li>A year of updates included from the day you enter your key.</li><li>After that, Linework keeps working. Renew only if you want the newer versions.</li><li>The licence covers the people who sign in, not everyone you plan work for.</li><li>A free 30-day trial for every new studio.</li></ul>']),
             ('Your data stays with you', [
                'Linework runs on your own computers. There’s no cloud account to sign up to, and nothing is sent anywhere except a check for updates. To share one studio across the office, one computer hosts it on your own network.']),
             ('Simple on purpose', [
                'Linework does planning and resourcing for design studios, and stops there. No timesheets, no invoicing, no bookkeeping, and nothing that needs a manual to understand.'])],
            related('/no-subscription/')),
    crumbs=[('Home', '/'), ('No subscription', '/no-subscription/')])))


# ================================================================ Added 3 Dec 2026: comparisons, free template, guides, About
CHECKED = 'December 2026'
TEMPLATE_URL = '/downloads/Linework-Programme-Template.xlsx'


def hero(kicker, h1, lead, buttons=True):
    b = ('<div class="cta"><a class="btn primary" href="#contact">Notify me at launch</a>'
         '<a class="btn ghost" href="/#how">See how Linework works</a></div>') if buttons else ''
    return f'''<section class="hero sub"><div class="wrap">
 <div class="kicker">{kicker}</div>
 <h1>{h1}</h1>
 <p class="lead">{lead}</p>
 {b}
</div></section>'''


def links_list(items):
    return '<ul class="related">' + ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in items) + '</ul>'


def article_ld(path, headline, desc):
    return {"@type": "Article", "headline": headline, "description": desc, "inLanguage": "en-GB",
            "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"},
            "datePublished": "2026-12-03", "dateModified": TODAY, "mainEntityOfPage": SITE + path, "image": SITE + "/img/og.png"}


# ---------------------------------------------------------------- Comparisons
COMPARE = [  # (slug, short name, page link text)
    ('spreadsheets', 'a spreadsheet', 'Linework vs a spreadsheet'),
    ('resource-guru', 'Resource Guru', 'Linework vs Resource Guru'),
    ('float', 'Float', 'Linework vs Float'),
    ('monday', 'monday.com', 'Linework vs monday.com'),
    ('monograph', 'Monograph', 'Linework vs Monograph'),
]
GUIDES = [  # (path, title, one-line description)
    ('/guides/feast-or-famine/', 'How to stop feast or famine in a design studio', 'Why studios swing between too busy and too quiet, and eight habits that smooth the workload and the cash flow behind it.'),
    ('/guides/architecture-project-management-software/', 'Choosing project software for an architecture practice', 'A UK buyer’s guide: the four kinds of architectural project software, what to look for, costs and how to choose.'),
    ('/free-programme-template/', 'Free project programme template (Excel)', 'A ready-made programme for an architecture job (RIBA stages) or a general design job. Dates work themselves out.'),
    ('/guides/pricing-a-design-job/', 'How to price a design job from a programme', 'Build the fee from the work: tasks, people, cost rates, contingency and margin, with a worked example.'),
    ('/resource-planning/', 'Resource planning for small design studios', 'Six habits that keep a studio’s work, people and fees in step.'),
    ('/guides/architecture-project-programme/', 'How to write a programme for an architecture project', 'Fixed dates, RIBA stages, planning periods, links and slack.'),
    ('/guides/staff-capacity-planning/', 'How to plan staff capacity in a small design studio', 'Work out real capacity, compare it with booked work and fix busy weeks early.'),
    ('/guides/fee-burn/', 'How to tell when a fee is burning too fast', 'Compare fee used with work done, with a worked example.'),
    ('/guides/half-day-planning/', 'Planning in half days', 'Why mornings and afternoons suit design work better than hours or weeks.'),
]
COMPARE_RELATED = [(t, f'/compare/{s}/') for s, _, t in COMPARE]
DISCLAIMER = (f'<p class="small-print">Product names belong to their owners. Linework isn’t connected with, or endorsed by, any of them. '
              f'We took these details from each company’s own website in {CHECKED}. Prices and features change, so check their sites before you decide, '
              f'and <a href="mailto:{EMAIL}?subject=Comparison%20correction">tell us</a> if we’ve got something wrong.</p>')

LW = {
    'pay': 'A one-off licence with a year of updates. It keeps working after that; renew only if you want newer versions.',
    'runs': 'On your own Windows or Mac computers (and Android). One computer can share the studio across the office network. No cloud account.',
    'programme': 'A programme for every job: half-day tasks, milestones, linked tasks, fixed dates, and a PDF for the client with your logo.',
    'team': 'Every person across every job for the weeks ahead, with over-booked weeks in red. Move work to someone with time, with a preview first.',
    'fees': 'Quote from the programme: a fee built from the time and each person’s rate. Then fee used against progress for every live job, with a plain verdict, and fees split by stage.',
    'time': 'No timesheets. Where the plan turned out different, you can confirm the half days actually worked.',
    'for': 'Design studios: architects, interior designers, landscape architects, graphic and brand studios.',
    'trial': '30 days.',
}
ROWS = [('pay', 'How you pay'), ('runs', 'Where it runs'), ('programme', 'Job programmes'), ('team', 'The whole team'),
        ('fees', 'Quotes and fees'), ('time', 'Time tracking'), ('for', 'Made for'), ('trial', 'Free trial')]


def table(other_name, other):
    head = f'<thead><tr><th scope="col"></th><th scope="col">Linework</th><th scope="col">{other_name}</th></tr></thead>'
    body = ''.join(f'<tr><th scope="row">{label}</th><td class="lw" data-label="Linework">{LW[k]}</td>'
                   f'<td data-label="{html.escape(other_name)}">{other[k]}</td></tr>' for k, label in ROWS)
    return f'<div class="table-wrap"><table class="compare">{head}<tbody>{body}</tbody></table></div>'


def compare_page(slug, name, title, desc, h1, lead, short, other, them_better, us_better, source):
    path = f'/compare/{slug}/'
    others = [r for r in COMPARE_RELATED if r[1] != path]
    main = hero('Compare', h1, lead) + f'''
<section><div class="wrap prose">
<h2>The short version</h2>
{short}
<h2>Side by side</h2>
{table(name, other)}
<h2>When {name} is the better choice</h2>
<ul class="ticks">{''.join(f'<li>{x}</li>' for x in them_better)}</ul>
<h2>When Linework is the better choice</h2>
<ul class="ticks">{''.join(f'<li>{x}</li>' for x in us_better)}</ul>
<h2>Try both</h2>
<p>The best test is a real job. Put one of your current projects into each, with the people on it, and see which one you’d still be using in a month. Linework has a 30-day free trial; {source}</p>
{DISCLAIMER}
<h2>More comparisons</h2>
{links_list(others + [('How Linework compares (all)', '/compare/')])}
<h2>Guides</h2>
{links_list([(t, p) for p, t, _ in GUIDES[:3]])}
</div></section>
{cta()}'''
    PAGES.append((path, page(path, title, desc, main, [article_ld(path, h1, desc)],
                             crumbs=[('Home', '/'), ('Compare', '/compare/'), (h1, path)])))


compare_page('resource-guru', 'Resource Guru',
    'Resource Guru alternative for design studios · Linework',
    'Linework vs Resource Guru: how they differ on price model, job programmes, fees and timesheets, and when each is the better choice for a design studio.',
    'Linework vs Resource Guru',
    'Both show who’s working on what. Here’s how they differ, and when each is the better choice for a design studio.',
    '<p>Resource Guru is a well-established scheduling tool for booking people, and also meeting rooms and equipment, used by teams of all kinds. Linework is narrower on purpose: it’s made for design studios, and puts each job’s programme, the whole team’s workload and each job’s fee in one place.</p>'
    '<p>The biggest practical differences are how you pay (a subscription for each person, or a one-off licence) and where it runs (in a web browser, or on your own computers).</p>',
    {'pay': 'A monthly or yearly subscription for each person on the schedule. Plans start at $5 a person a month paid yearly (Grasshopper). Gantt charts, timesheets and budgets start on the Blackbelt plan ($8). Prices in US dollars, with VAT added for UK customers.',
     'runs': 'In your web browser.',
     'programme': 'Project dates, milestones and Gantt charts on Blackbelt and above.',
     'team': 'Its core: a shared schedule of people and resources, with clash alerts.',
     'fees': 'Rates, budgets and budget tracking on Blackbelt and above.',
     'time': 'Timesheets on Blackbelt and above, with approvals and forecast against actual.',
     'for': 'Teams of all kinds that schedule people, rooms and equipment.',
     'trial': 'Yes, no card needed.'},
    ['You need to book meeting rooms, vehicles or equipment as well as people.',
     'Your team works from many places and needs to log in from anywhere in a web browser.',
     'You want timesheets with approvals, and reports of forecast against actual time.',
     'You want calendar sync, or to connect other software through its API.'],
    ['You want a proper programme for every job (half-day tasks, linked dates, milestones and a PDF for the client) in the same tool as the team view.',
     'You want a plain answer, job by job, on whether each fee is holding up.',
     'You’d rather buy software once than pay for every person every month.',
     'You want your studio’s information on your own computers, and no timesheets.'],
    'Resource Guru offers a free trial too (see <a href="https://resourceguruapp.com/pricing" rel="nofollow noopener">their pricing page</a>).')

compare_page('float', 'Float',
    'Float alternative for design studios · Linework',
    'Linework vs Float for design studios: subscription or one-off licence, browser or your own computers, job programmes, fee tracking and time tracking compared.',
    'Linework vs Float',
    'Two ways to see your team’s workload. Here’s how they differ, and when each suits a design studio better.',
    '<p>Float is a popular resource scheduling tool for agencies and project teams. Its shared schedule shows who’s working on what, with time tracking and budgets on its Pro plan. Linework covers similar ground for design studios, adds a full programme for each job, and is bought once and run on your own computers rather than rented per person.</p>',
    {'pay': 'A subscription for each person on the schedule: $7 a person a month (Starter) or $12 (Pro), in US dollars. People who only view the schedule are free.',
     'runs': 'In your web browser, with a mobile app.',
     'programme': 'Projects on a shared schedule, with project scoping.',
     'team': 'Its core: a team schedule with capacity and time off.',
     'fees': 'Project budgets and cost estimates on Pro.',
     'time': 'Time tracking on Pro.',
     'for': 'Agencies, consultancies and other project teams.',
     'trial': '30 days, no card needed.'},
    ['Your team needs the schedule from anywhere, in a browser or on their phones.',
     'You want time tracking, and client rate cards in more than one currency.',
     'You want to connect other software through integrations or an API.',
     'Lots of people only need to look at the schedule (Float doesn’t charge for them).'],
    ['You want each job’s programme (half-day tasks, linked dates, milestones and a client PDF with your logo) in the same tool as the team view.',
     'You want every live job’s fee compared with its progress, worst first, without setting anything up.',
     'You’d rather pay once than every month for every person on the schedule.',
     'You want your data on your own computers, and no timesheets.'],
    'Float’s is 30 days too (see <a href="https://www.float.com/pricing" rel="nofollow noopener">their pricing page</a>).')

compare_page('monday', 'monday.com',
    'monday.com alternative for design studios · Linework',
    'Linework vs monday.com for planning design studio work: a ready-made planning tool you buy once, or a general work platform you set up yourself.',
    'Linework vs monday.com',
    'A general work platform, or a planning tool made for design studios? Here’s how they differ.',
    '<p>monday.com is a general work-management platform: boards you set up for almost any kind of work, from sales to marketing to projects. Many studios try it for planning. Linework does one job: plan design projects and the people on them, ready to use the day you install it.</p>',
    {'pay': 'A subscription for each seat, with a minimum of three seats, sold in groups (for example 5 or 10). A free plan covers up to two people.',
     'runs': 'In your web browser, with mobile apps.',
     'programme': 'Timeline and Gantt views from the Standard plan; you build the board yourself.',
     'team': 'A workload view on higher plans.',
     'fees': 'No built-in fee tracking for design jobs; you can build boards with budget and number columns.',
     'time': 'A time-tracking column on higher plans.',
     'for': 'Any kind of team and workflow.',
     'trial': 'A free plan for up to two people.'},
    ['You want one tool for many kinds of work: tasks, sales, approvals and projects.',
     'You enjoy building your own boards, automations and workflows.',
     'Your team needs everything in a browser or on their phones.'],
    ['You want to start planning straight away, from templates for architecture, interiors, landscape and brand jobs, with nothing to build.',
     'You want half-day programmes with linked tasks and fixed dates, and capacity and fee burn that work without setting up columns.',
     'You’d rather buy once than pay for seats in groups every month.',
     'You want your studio’s information on your own computers.'],
    'monday.com has a free plan (see <a href="https://monday.com/pricing" rel="nofollow noopener">their pricing page</a>).')

compare_page('monograph', 'Monograph',
    'Monograph alternative for architects · Linework',
    'Linework vs Monograph for architecture practices: full practice management with timesheets and invoicing, or simple planning you buy once.',
    'Linework vs Monograph',
    'Practice-management software, or a planning tool? Here’s how they differ for an architecture practice.',
    '<p>Monograph is practice-management software for architecture and engineering firms: phase budgets, staffing, timesheets, invoicing and project accounting in one system, priced by the size of the firm. Linework is deliberately smaller. It plans the work (programmes, people and fee burn) and leaves timesheets, invoicing and accounts to the tools you already use.</p>',
    {'pay': 'A subscription priced by firm size: $45 to $490 a month on its pricing page, in US dollars. Pipeline is an add-on.',
     'runs': 'In your web browser.',
     'programme': 'Phases with budgets over time (its “MoneyGantt”).',
     'team': 'Staffing and capacity planning.',
     'fees': 'Phase budgets, project accounting, invoicing and payments, and a QuickBooks integration.',
     'time': 'Yes: timesheets are part of it.',
     'for': 'Architecture and engineering firms of about 5 to 100 people.',
     'trial': 'Demo on request.'},
    ['You want timesheets, invoicing, payments and project accounting in the same system as your planning.',
     'You use QuickBooks and want your project figures to flow into it.',
     'You’re happy with a browser-based subscription.'],
    ['You want to plan the work without asking the team to fill in timesheets.',
     'You want a detailed programme for every job, in half days, with UK bank holidays and a client-ready PDF.',
     'You’d rather buy once than pay every month.',
     'You’re an interiors, landscape, graphic or brand studio as well as, or instead of, an architecture practice.'],
    'Monograph offers demos (see <a href="https://monograph.com/pricing" rel="nofollow noopener">their pricing page</a>).')

# Spreadsheet page (its own shape)
_sp_path = '/compare/spreadsheets/'
_sp_other = {'pay': 'Usually nothing extra: you already have Excel or Google Sheets.',
             'runs': 'Wherever your spreadsheet does.',
             'programme': 'Whatever you build: bars coloured by hand or by formula. Dates only move together if you write the formulas.',
             'team': 'Hard. One sheet per job means one person is spread across many sheets.',
             'fees': 'Possible, but you keep the figures up to date by hand.',
             'time': 'Whatever you set up.',
             'for': 'Anything.',
             'trial': 'Not needed.'}
_sp_main = hero('Compare', 'Linework vs a spreadsheet',
                'Most studios plan in Excel or Google Sheets to begin with. Here’s where a spreadsheet works well, where it starts to creak, and how to tell you’ve outgrown it.') + f'''
<section><div class="wrap prose">
<h2>The short version</h2>
<p>For one or two jobs, a spreadsheet is fine, and it costs nothing. It gets hard with ten jobs, a team of eight and a holiday calendar, because a spreadsheet doesn’t know that the same person appears on every sheet, or that a slipped survey should move everything after it.</p>
<h2>What spreadsheets do well</h2>
<ul class="ticks"><li>Everyone already has one, and knows how to use it.</li><li>You can make it look exactly how you like.</li><li>For a single job, a simple programme in a spreadsheet does the job.</li></ul>
<h2>Where they start to creak</h2>
<ul class="ticks">
<li><strong>One person, many sheets.</strong> To know whether Sarah is free in March, you open every job and add it up.</li>
<li><strong>Dates that should move together.</strong> When the pre-app response is late, every later date needs changing by hand, unless someone wrote (and still understands) the formulas.</li>
<li><strong>Leave and bank holidays.</strong> They have to be in every sheet, and kept up to date in every sheet.</li>
<li><strong>Fees.</strong> Comparing fee used with progress means keeping two sets of figures current, job by job.</li>
<li><strong>Versions.</strong> “Programme v7 FINAL (2).xlsx” on email, and nobody sure which one is right.</li>
</ul>
<h2>Signs you’ve outgrown it</h2>
<ul class="ticks"><li>The Monday meeting starts with “who’s actually free?”</li><li>Someone is double-booked and nobody noticed until the week arrived.</li><li>Only one person can update the planning spreadsheet.</li><li>You find out a job lost money after it’s finished.</li></ul>
<h2>Side by side</h2>
{table('A spreadsheet', _sp_other)}
<h2>Sticking with a spreadsheet for now?</h2>
<p>That’s fine. Our <a href="/free-programme-template/">free project programme template</a> does the date sums for you: tasks move when the one before them moves, weekends and bank holidays are skipped, and a table adds up each person’s days per week. When you have more jobs than it can comfortably handle, Linework does the same across the whole studio.</p>
{DISCLAIMER.replace("Product names belong", "Excel and Google Sheets belong")}
<h2>More comparisons</h2>
{links_list([r for r in COMPARE_RELATED if r[1] != _sp_path] + [('How Linework compares (all)', '/compare/')])}
</div></section>
{cta()}'''
PAGES.append((_sp_path, page(_sp_path, 'Excel resource planning vs Linework for design studios',
    'Still planning your studio in Excel or Google Sheets? Where spreadsheets work, where they creak, signs you’ve outgrown one, and a free template.',
    _sp_main, [article_ld(_sp_path, 'Linework vs a spreadsheet', 'Where spreadsheets work for studio planning and where they creak.')],
    crumbs=[('Home', '/'), ('Compare', '/compare/'), ('Linework vs a spreadsheet', _sp_path)])))

# Compare hub
_cards = ''.join(f'<a class="card link-card" href="/compare/{s}/"><h3>{t}</h3><p>{d}</p></a>' for (s, _, t), d in zip(COMPARE, [
    'Where a spreadsheet works, and the signs you’ve outgrown it.',
    'A scheduling tool for people, rooms and equipment.',
    'A resource scheduler for agencies and project teams.',
    'A general work platform you set up yourself.',
    'Practice management for architecture and engineering firms.']))
_hub = hero('Compare', 'How Linework compares',
            'Linework is one of several ways to plan a design studio’s work. Here’s how it differs from the tools and methods studios ask us about most, including when they’re the better choice.', False) + f'''
<section><div class="wrap">
 <div class="grid3">{_cards}</div>
</div></section>
<section class="alt"><div class="wrap prose">
<h2>What Linework does</h2>
<ul class="ticks"><li>Quote from the plan: a fee built from the time and each person’s charge-out rate, and a view of the studio as if you’d won the job.</li><li>A programme for every job, in half days, with milestones, linked tasks, fixed dates and a PDF for the client.</li><li>Every person across every job for the weeks ahead, with over-booked weeks in red, and work moved to someone with time in a few clicks.</li><li>Every live job’s fee compared with its progress, with a plain verdict.</li><li>UK bank holidays, each person’s working days, leave and office closures, in one place.</li><li>A one-off licence, on your own computers.</li></ul>
<h2>What Linework doesn’t do</h2>
<p>Better you hear it from us:</p>
<ul class="ticks"><li>No timesheets, invoicing or accounts. It plans the work and stops there.</li><li>No web version to log in to from anywhere. A shared studio works across your office network.</li><li>No iPhone or iPad app. It runs on Windows, Mac and Android.</li><li>No links to calendars or accounts software.</li></ul>
{DISCLAIMER}
</div></section>
{cta()}'''
PAGES.append(('/compare/', page('/compare/', 'Linework alternatives compared: Resource Guru, Float, monday.com & more',
    'How Linework compares with Resource Guru, Float, monday.com, Monograph and spreadsheets for planning a design studio, including when each is the better choice.',
    _hub, crumbs=[('Home', '/'), ('Compare', '/compare/')])))

# ---------------------------------------------------------------- Free template
_tpl_path = '/free-programme-template/'
_tpl = hero('Free download', 'Free project programme template (Excel)',
            'A ready-made programme for an architecture job, following the RIBA stages, and a shorter one for any design job. Type your start date and task lengths; the dates work themselves out.', False) + f'''
<section><div class="wrap">
 <div class="download">
  <div><h2>Project programme template</h2><p>Excel workbook (.xlsx, 55 KB). Works in Excel, Google Sheets, Numbers and LibreOffice. Free, no sign-up.</p></div>
  <a class="btn primary" href="/download-programme" download="Linework-Programme-Template.xlsx">Download the template</a>
 </div>
 <div class="shot"><img src="/img/programme-template.webp" width="1921" height="580" alt="The design studio programme in the template: tasks with start and finish dates, and a week-by-week bar chart with milestones as diamonds"></div>
</div></section>
<section><div class="wrap prose">
<h2>What’s in it</h2>
<ul class="ticks">
<li><strong>Architecture (RIBA stages).</strong> A typical job from first brief to post-occupancy review: survey, concept options, pre-application, planning submission and the 8-week determination period, Building Regulations drawings, tender, construction and handover.</li>
<li><strong>Design studio (general).</strong> Brief, concept, development and delivery, for interiors, graphic, brand or product jobs.</li>
<li><strong>Bank holidays.</strong> England and Wales bank holidays to the end of 2028, which both programmes skip. Add your office closures, or swap in Scotland or Northern Ireland dates.</li>
</ul>
<h2>How it works</h2>
<ol class="steps">
<li>Type your project name and start date.</li>
<li>Change the tasks, who does them and how many working days each takes. Use 0 days for a milestone, such as a planning submission, shown as a ◆.</li>
<li>Start and finish dates work themselves out. Each task starts the working day after everything above it finishes, skipping weekends and bank holidays.</li>
<li>To fix a date, such as a planning committee, type it over the start date. Everything below moves with it.</li>
<li>The week-by-week grid shows the working days each task takes in each week. The table underneath adds them up for each person, and turns red if someone has more days booked than the week has.</li>
</ol>
<p>The task lengths are examples. Planning periods are the usual targets in England: 8 weeks for most applications and 13 for major ones. Pre-application response times vary by council.</p>
<h2>When a spreadsheet isn’t enough</h2>
<p>A template like this works well for one job. With ten jobs and a whole team, the hard question is “who’s free?”, and that means adding up every person across every programme. <a href="/">Linework</a> does that for you: each job gets a programme in half days, the studio view shows every person across every job with over-booked weeks in red, and the Fees view tells you which jobs are burning through their fees. <a href="/compare/spreadsheets/">Linework vs a spreadsheet</a>.</p>
<h2>Guides to go with it</h2>
{links_list([(t, p) for p, t, _ in GUIDES[1:]])}
<p class="small-print">RIBA and the RIBA Plan of Work belong to the Royal Institute of British Architects. This template isn’t produced or endorsed by the RIBA.</p>
</div></section>
{cta()}'''
PAGES.append((_tpl_path, page(_tpl_path, 'Free project programme template for architects (Excel) · Linework',
    'Free Excel programme template for architects (RIBA stages) and design studios. Dates calculate themselves, skip UK bank holidays and add up each person’s days.',
    _tpl, [{"@type": "DigitalDocument", "name": "Project programme template", "url": SITE + TEMPLATE_URL,
            "encodingFormat": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", "isAccessibleForFree": True,
            "inLanguage": "en-GB", "publisher": {"@id": SITE + "/#org"}, "image": SITE + "/img/programme-template.webp"}],
    crumbs=[('Home', '/'), ('Guides', '/guides/'), ('Free programme template', _tpl_path)])))

# ---------------------------------------------------------------- Guides


def guide(path, h1, title, desc, lead, body):
    others = [(t, p) for p, t, _ in GUIDES if p != path]
    main = hero('Guide', h1, lead, False) + f'''
<section><div class="wrap prose">
{body}
<h2>More guides</h2>
{links_list(others)}
</div></section>
{cta()}'''
    PAGES.append((path, page(path, title, desc, main, [article_ld(path, h1, desc)],
                             crumbs=[('Home', '/'), ('Guides', '/guides/'), (h1, path)])))


guide('/guides/feast-or-famine/', 'How to stop feast or famine in a design studio',
      'How to stop feast or famine in an architecture or design studio · Linework',
      'Why design studios swing between too busy and too quiet, and eight practical habits that smooth the workload and the cash flow that follows it.',
      'Too busy to take on more, then suddenly too quiet to cover the bills. Most studios know the cycle. Here’s why it happens, and the habits that smooth it out.',
      '''<h2>Why it happens</h2>
<p>When everyone is busy delivering, nobody is winning the next work. Projects then finish around the same time, the pipeline is thin, and the scramble starts again. Underpriced jobs make the busy months feel broke, and slipped stages push payments back. None of it is bad luck: it’s what happens when nobody can see the next few months clearly.</p>
<h2>1. Look 8 to 12 weeks ahead, every week</h2>
<p>Compare each person’s available time with the work they’re booked on, week by week. A gap eight weeks out is an early warning with time to act. The same gap next Monday is a problem. Fifteen minutes at the weekly resource meeting is enough (<a href="/guides/staff-capacity-planning/">how to plan staff capacity</a>).</p>
<h2>2. Keep an honest pipeline</h2>
<p>Keep won work and possible work apart. If your won work runs out in six weeks and fee proposals usually take four to eight weeks to turn into instructions, the time to chase new work is now, not when the team runs out of drawings.</p>
<h2>3. Keep winning work while you’re busy</h2>
<p>Put a small, fixed slot in the diary for business development every week, and protect it when things get hectic. That’s exactly when it’s easiest to drop, and exactly what causes the quiet months later.</p>
<h2>4. Stagger start dates when work lands together</h2>
<p>When several jobs are won at once, agree start dates the team can actually meet. Before you promise one, check who would be over-booked if the quote is won. A job that starts a month later but runs smoothly is better for everyone than one that starts now and stalls.</p>
<h2>5. Price from the plan</h2>
<p>Underpriced work is how a studio ends up busy and broke at the same time. Price each fee proposal from the stages, the people and their rates, not from memory or the last similar job (<a href="/guides/pricing-a-design-job/">how to price a job from a programme</a>).</p>
<h2>6. Watch fees while jobs are live</h2>
<p>Compare fee used with work done on every live job, every week or two. A job using its fee too fast is lost income in slow motion. Caught at 40% done, it can be fixed or an additional fee agreed. At 100%, it can’t (<a href="/guides/fee-burn/">how to tell when a fee is burning too fast</a>).</p>
<h2>7. Bill as stages finish</h2>
<p>Agree stage payments in the appointment, and invoice as each stage completes. A programme tells you when each stage should finish, so you can see which invoices are coming and spot when a slipping stage will push one back.</p>
<h2>8. Keep a cushion</h2>
<p>Even with all of the above, work comes in waves. Many practices aim to keep a reserve to cover a few months of fixed costs. Your accountant can help you set the right figure for your studio.</p>
<h2>How Linework helps, and what it doesn’t do</h2>
<p>Linework is a planning tool, not accounting software. It doesn’t do invoices or know what’s been paid. What it does is make habits 1 to 7 easy:</p>
<ul class="ticks">
<li>The studio view shows every person across every job for the weeks ahead, so quiet weeks show up early.</li>
<li>Won work and quotes are kept apart in the fee pipeline, and “Include quotes” shows the studio as if you’d won.</li>
<li>Fee proposals are priced from the programme, using each person’s rate.</li>
<li>The Fees view lists every live job’s fee used against progress, worst first.</li>
<li>Every job has a programme by stage, so you know when each stage, and each invoice, is due.</li>
</ul>
<p>Steadier work, steadier cash flow. <a href="/">See how Linework works</a>.</p>''')

guide('/guides/pricing-a-design-job/', 'How to price a design job from a programme',
      'How to price a design job: work out a fee from the programme · Linework',
      'How architects and design studios can price a job from its programme: tasks, people, cost rates, contingency and margin, with a worked example and the margin-versus-mark-up trap.',
      'Percentage fees and gut feel are quick, but they don’t tell you whether the job pays. Pricing from a programme does: the fee comes from the work itself.',
      '''<h2>Why price from the programme?</h2>
<p>A fee worked out from the work answers the questions that matter before you commit: how long will it take, who will do it, what will it cost us, and can we fit it in? It also gives you something to point to when the client asks why the fee is what it is, and a plan to check progress against once the job is live.</p>
<h2>1. List the work, stage by stage</h2>
<p>Break the job into stages and tasks at the level you’d hand to one person. For an architecture job that usually means the RIBA stages; for a brand job, brief, concept, development and delivery. Don’t forget meetings, client reviews, revisions and coordination: they’re often where fees leak.</p>
<h2>2. Put a person and a time against each task</h2>
<p>Estimate the time for each task, in days or half days, and who is likely to do it. A director’s day and a junior designer’s day cost very different amounts, so “who” matters as much as “how long”.</p>
<h2>3. Use proper cost rates</h2>
<p>A cost rate is what an hour of that person really costs the studio: salary plus employer costs (National Insurance, pension) and a share of the overheads, divided by the hours they actually spend on project work, not the hours they’re at their desk. If you price with charge-out rates instead, that’s fine, but use the same kind of rate every time.</p>
<h2>4. Add contingency for the unknowns</h2>
<p>Every job has some: an awkward site, a client who changes their mind, a consultant who’s late. Add a visible contingency, often 5–15% depending on how well you know the client and the job type, rather than padding every task.</p>
<h2>5. Add your margin, and know which sum you’re doing</h2>
<p>There are two ways to add profit, and they give different answers:</p>
<ul class="ticks"><li><strong>Margin</strong> is profit as a share of the fee. For a 20% margin, divide the cost by 0.8.</li><li><strong>Mark-up</strong> is profit as a share of the cost. A 20% mark-up multiplies the cost by 1.2, which is only a 16.7% margin.</li></ul>
<h2>A worked example</h2>
<p>A small residential job, priced with cost rates of £55 an hour for the lead designer, £35 for a designer and £30 for a technician, on a 7.5-hour day:</p>
<ul class="ticks">
<li>Lead designer: 6 days, 45 hours × £55 = <strong>£2,475</strong></li>
<li>Designer: 18 days, 135 hours × £35 = <strong>£4,725</strong></li>
<li>Technician: 8 days, 60 hours × £30 = <strong>£1,800</strong></li>
</ul>
<p>Staff cost: <strong>£9,000</strong>. With 10% contingency: <strong>£9,900</strong>. For a 20% margin: £9,900 ÷ 0.8 = <strong>£12,375</strong>, leaving £2,475 profit, which is 20% of the fee. Adding 20% on top instead would give £11,880, a margin of about 16.7%.</p>
<h2>6. Sense-check it</h2>
<p>Compare the figure with what similar past jobs actually cost, with what the market will bear, and, for architecture, with the percentage-of-construction figure clients often have in mind. If they’re far apart, find out why before you send it: a missing stage, an optimistic estimate, or a job you don’t want at that price.</p>
<h2>7. Check you can do it, and when</h2>
<p>A good price is no use if the team can’t start for three months. Look at who’s free in the weeks the job would need them, and give a start date you can keep.</p>
<h2>8. Write the proposal with its assumptions</h2>
<p>Split the fee by stage, list what’s included and what isn’t, and write down the assumptions the price depends on: the number of design options, meetings, planning outcomes. When something outside them comes up, the conversation about an additional fee is much easier.</p>
<h2>After you win it</h2>
<p>Keep the programme you priced from as the plan, and compare the fee used with the work done as the job goes on. <a href="/guides/fee-burn/">Here’s how to tell when a fee is burning too fast</a>.</p>
<h2>How Linework does it</h2>
<p>In Linework you plan the job as a quote, in half days, with the people who’d do it. It works out the fee from the time planned and each person’s rate, so set rates at what you charge clients and the profit is already in the fee. Work nobody is costed for yet shows as hours still to cost, and a line underneath says which fee Studio will show. Start from a template or a copy of a similar past job, tick <strong>Include quotes</strong> in Studio to see whether the team could take it on, and switch the job to Live when you win it. <a href="/#quoting">See quoting in Linework</a>.</p>''')

guide('/guides/architecture-project-programme/', 'How to write a programme for an architecture project',
      'Architecture project programme: RIBA stages & planning periods · Linework',
      'A practical guide to programming an architecture job: start from the fixed dates, plan by RIBA stage, allow for planning periods, link tasks and share it with the client.',
      'A good programme tells the client when things will happen, tells the team what they’re doing, and tells you whether the job fits the fee. Here’s how to write one that stays true.',
      '''<h2>1. Start from the dates you can’t move</h2>
<p>Before listing tasks, write down the dates that are fixed: the client’s deadlines, funding or purchase dates, a planning committee, a contractor’s start on site. Mark these as fixed milestones. Everything else is planned around them, not the other way round.</p>
<h2>2. Break the job into stages</h2>
<p>Most UK architecture jobs follow the stages of the RIBA Plan of Work 2020:</p>
<ul class="ticks">
<li><strong>0 Strategic Definition:</strong> the client’s need, the site and the appointment.</li>
<li><strong>1 Preparation and Briefing:</strong> surveys, planning history, the brief and the programme itself.</li>
<li><strong>2 Concept Design:</strong> options, a preferred scheme and often a pre-application enquiry.</li>
<li><strong>3 Spatial Coordination:</strong> developed design, consultant input and the planning application.</li>
<li><strong>4 Technical Design:</strong> Building Regulations drawings, specification and the tender package.</li>
<li><strong>5 Manufacturing and Construction</strong>, <strong>6 Handover</strong> and <strong>7 Use</strong>.</li>
</ul>
<p>Within each stage, list tasks at the level you’d hand to one person: “planning drawings and Design and Access Statement”, not “stage 3”.</p>
<h2>3. Plan the time you don’t control</h2>
<p>The waiting is often longer than the drawing. Put it in the programme as tasks of its own, so nobody forgets it:</p>
<ul class="ticks">
<li><strong>Surveys and consultants.</strong> Ask for their lead times rather than guessing.</li>
<li><strong>Pre-application advice.</strong> Response times vary a lot between councils. Check the council’s website and allow for slippage.</li>
<li><strong>Validation.</strong> An application can take a week or more to be validated, and the clock doesn’t start until it is.</li>
<li><strong>Determination.</strong> In England the usual targets are 8 weeks for most applications, 13 weeks for major ones and 16 if an Environmental Impact Assessment is needed. Discharge of conditions has its own 8-week target.</li>
</ul>
<h2>4. Link the tasks that depend on each other</h2>
<p>The planning drawings can’t start until the survey is in. Link them, so that when the survey slips, the drawings and everything after them move too. A programme without links has to be redrawn by hand every time something moves, and it soon stops being right.</p>
<h2>5. Keep slack where you can see it</h2>
<p>Padding every task hides your contingency and makes everything take longer. Plan tasks at a realistic length instead, and put a visible buffer before the key dates (the submission or tender issue, say). Then you can see how much is left.</p>
<h2>6. Check the people, not just the dates</h2>
<p>A programme that works on paper fails if the same designer is also needed on two other jobs that month. Check who’s doing each task, their leave, bank holidays and part-time days, and what else they’re booked on.</p>
<h2>7. Share it, with its assumptions</h2>
<p>Send the client a clean PDF with your practice logo, and list the assumptions under it: “assumes planning is granted without going to committee”, “assumes the survey is received by 14 March”. When an assumption changes, the client already knows why the date moved.</p>
<h2>8. Keep it live</h2>
<p>Save a copy of the agreed programme as a baseline. As the job goes on, compare the real dates with it. Then you can show the client what changed and why, and price the next job better.</p>
<h2>A template to start from</h2>
<p>Our <a href="/free-programme-template/">free programme template</a> has a typical architecture job already laid out by RIBA stage, with dates that work themselves out. <a href="/architects/">Linework for architects</a> does all of the above across every job in the studio, in half days, with templates for planning applications and RIBA Stages 0–4.</p>''')

guide('/guides/staff-capacity-planning/', 'How to plan staff capacity in a small design studio',
      'Staff capacity planning for small design studios: a practical guide · Linework',
      'How a small design studio can work out real capacity, compare it with booked work week by week, spot over-booked weeks early and take on new work with confidence.',
      'Capacity planning answers two questions: can we do the work we’ve promised, and can we take on more? Here’s a simple way to answer both, every week.',
      '''<h2>1. Work out your real capacity</h2>
<p>Capacity isn’t headcount × five days. Start with each person’s working days, then take off:</p>
<ul class="ticks"><li>leave, bank holidays and office closures;</li><li>part-time days;</li><li>time that isn’t project work: admin, fee proposals, marketing, training, and looking after the studio.</li></ul>
<p>An example. A studio of six has four full-time designers, one part-timer on three days a week and a director. Allowing roughly a day a week of non-project time for each full-timer, a half day for the part-timer, and two project days for the director, that’s 16 + 2½ + 2 = <strong>20½ project days a week</strong>, not 30. In a week with two people on holiday, it’s nearer 12½.</p>
<h2>2. Compare it with the work you’ve booked</h2>
<p>For each person, for each of the next six to eight weeks, add up the days of work they’re booked on across every job. The answer for each person-week is one of three things: about right, too much, or room to spare.</p>
<h2>3. Read the pattern</h2>
<ul class="ticks">
<li><strong>Red weeks</strong>: someone has more work than time. Spotted three weeks out, it’s easy to fix. Spotted on the Monday, it isn’t.</li>
<li><strong>One person overloaded while others are free</strong>: often a sign that only one person can do a certain kind of work. Worth fixing for the long term too.</li>
<li><strong>Empty weeks ahead</strong>: time to chase the fee proposals you’re waiting on.</li>
</ul>
<h2>4. Fix busy weeks early</h2>
<p>Move a task to someone with time, start it earlier, move a task that isn’t fixed to a quieter week, or talk to the client about a date while there’s still room to change it. Bringing in a freelancer is easier when you know weeks ahead.</p>
<h2>5. Don’t plan everyone at 100%</h2>
<p>Things take longer than planned, clients ask for changes and new work arrives. A studio planned to the last half day has no room for any of that. Leave some slack, especially for the people everyone relies on.</p>
<h2>6. Make it a weekly habit</h2>
<p>Fifteen minutes on a Monday is enough: look at the next few weeks, fix the red ones, and print a sheet showing who’s doing what this week. The habit matters more than the tool.</p>
<h2>How Linework does it</h2>
<p>Linework Studio keeps each person’s working days, leave and closures in one place, shows everyone across every job for the weeks ahead with over-booked weeks in red, and lets you move a week’s work to someone with time, with a preview before anything changes. The weekly resource sheet prints the team’s week for the Monday meeting. <a href="/resource-planning/">Read the resource planning guide</a> for the bigger picture.</p>''')

guide('/guides/fee-burn/', 'How to tell when a fee is burning too fast',
      'Fee burn: how to tell when a design fee is burning too fast · Linework',
      'How design studios can track fee burn: compare fee used with work done, with a worked example, warning signs and what to do when a job runs fast.',
      'Most studios find out a job lost money after it’s finished. Comparing fee used with work done, while the job is live, tells you weeks earlier.',
      '''<h2>What “fee burn” means</h2>
<p>Fee burn is how quickly a job is using up its fee. On its own it tells you little: a job that has used half its fee might be fine, or in trouble. What matters is how it compares with how far through the work you are.</p>
<h2>1. Work out the fee used so far</h2>
<p>Multiply the time spent on the job by each person’s hourly rate, and add any costs you count against the fee. Use the same rates every time, whether that’s cost rates or charge-out rates, so the figures can be compared.</p>
<h2>2. Work out how far through the work you are</h2>
<p>Judge progress by what’s done, not by time passed. “Concept design signed off and planning drawings half done” is progress. “We’re in week 6 of 10” isn’t. An honest estimate stage by stage is good enough.</p>
<h2>3. Compare the two</h2>
<p>A worked example: a fee of <strong>£20,000</strong>. So far the job has used <strong>£12,000</strong> (60% of the fee), and the work is about <strong>40%</strong> done.</p>
<p>At that pace the whole job will cost £12,000 ÷ 0.4 = <strong>£30,000</strong>: £10,000 more than the fee. If fee used and work done were both around 40%, it would be on pace. A few points either way is normal; a gap of 20 points is a warning.</p>
<h2>4. Look stage by stage</h2>
<p>Split the fee across the stages of the job. If concept design used its share and more, you’ll see it there, rather than only finding out when the whole fee runs out at technical design.</p>
<h2>5. Act on the ones running fast</h2>
<ul class="ticks">
<li><strong>Check the scope.</strong> Extra options, extra meetings and redesigns are often additional work. Agree an additional fee or a variation before doing more of it.</li>
<li><strong>Check the team.</strong> Is senior time being spent on work that someone else could do?</li>
<li><strong>Talk to the client early.</strong> A conversation at 40% done is easier than one at 100%.</li>
<li><strong>Learn for the next quote.</strong> If this kind of job always runs fast, the fee was wrong, not the team.</li>
</ul>
<h2>How often to check</h2>
<p>Every week or two for live jobs, worst first. It only takes a few minutes if the figures are kept up to date for you.</p>
<h2>How Linework does it</h2>
<p>Linework’s Fees view lists every live job worst first, comparing fee used with programme progress, with a plain verdict: on pace, a little fast, or burning too fast. Fees can be split by section or stage, and you can look back to any day or print it for the studio meeting. They’re planning figures to help you steer and quote, not accounts.</p>''')

guide('/guides/half-day-planning/', 'Planning in half days',
      'Planning in half days: why it works for design studios · Linework',
      'Why design studios plan better in half days (mornings and afternoons) than in hours or weeks, and how to start.',
      'Hours are too fine to plan with and weeks are too coarse. Half days, a morning or an afternoon, match how design work is actually split.',
      '''<h2>Why not hours?</h2>
<p>Planning in hours looks precise, but nobody can say on Monday what they’ll be doing at 3pm on Thursday. Hours belong to timesheets, which record what happened, not to a plan of what will happen. A plan in hours takes ages to build and is wrong by Tuesday.</p>
<h2>Why not weeks?</h2>
<p>Planning in weeks hides the detail that matters. “Sarah is on the Harbour job this week” doesn’t say she’s also needed for half of Wednesday at a client meeting on another job. Most designers work on two or three jobs in a week, and weeks can’t show that.</p>
<h2>Why half days work</h2>
<ul class="ticks">
<li><strong>They match how people work.</strong> A morning on one job and an afternoon on another is how most studio days go.</li>
<li><strong>They’re easy to estimate.</strong> “About three days” or “a morning” is a judgement a designer can make with confidence.</li>
<li><strong>They fit part-time patterns.</strong> Someone who works Monday to Wednesday and Thursday mornings fits exactly.</li>
<li><strong>They’re quick to change.</strong> Moving a task by a half day is one step, not an afternoon of reworking.</li>
</ul>
<h2>Thinking in capacity</h2>
<p>A full-time week is ten half days. A three-day week is six. Leave and bank holidays come off in whole or half days. Once capacity is counted in half days, comparing it with booked work is simple arithmetic: <a href="/guides/staff-capacity-planning/">here’s how to plan staff capacity</a>.</p>
<h2>It isn’t a timesheet</h2>
<p>Planning in half days doesn’t mean recording every half day. Plan the work, let the plan stand, and only note where it turned out different. That’s enough to keep programmes and fee figures honest without turning the studio into a timesheet factory.</p>
<h2>How to start</h2>
<p>Estimate in days as you do now, then split into halves where it matters: meetings, short reviews and part-time days. You don’t need to plan the whole year to the half day; the next few weeks are where it counts.</p>
<h2>How Linework does it</h2>
<p>Every task in Linework is planned in mornings and afternoons, around each person’s working pattern, leave and UK bank holidays, and the studio view adds it up across every job. <a href="/">See how Linework works</a>.</p>''')

# ---------------------------------------------------------------- Pillar: choosing architecture project software (8 Dec 2026)
_ap_path = '/guides/architecture-project-management-software/'
_ap_faq = [
    ("What is the best project management software for architects?",
     "It depends on the job you need doing. Practice-management suites (such as Monograph, Synergy or Deltek) suit firms that want timesheets, invoicing and accounts in one system. General resource schedulers (such as Float or Resource Guru) suit teams that only need to see who is booked when. A programming and resource-planning tool like Linework suits small and mid-sized practices that want a proper programme for each job, the whole team in view and a clear answer on fees, without timesheets."),
    ("Is there project software for architects without a subscription?",
     "Yes. Linework is sold as a one-off licence with a year of updates, and keeps working after that. Most other tools are monthly or yearly subscriptions, priced per person or by the size of the firm."),
    ("Can project software follow the RIBA Plan of Work stages?",
     "Some can. Look for templates or sections for RIBA Stages 0–7, milestones for things like the planning submission and tender issue, and the ability to split the fee by stage. Linework has templates for a planning application and RIBA Stages 0–4."),
    ("Do architects need timesheets to manage projects?",
     "Not to plan them. Timesheets record what happened; a programme and a resource plan decide what will happen. Many small practices plan the work and check fees against progress without asking the team to log every hour."),
    ("Is architecture project software the same as CAD or BIM software?",
     "No. CAD and BIM tools (such as Revit, ArchiCAD or Vectorworks) are for drawing and modelling the building. Project software is for running the job: who does what, when, and whether the fee holds up."),
]
_ap_faq_ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in _ap_faq]}
_ap_body = '''<h2>Four kinds of “architectural project software”</h2>
<p>Search for architectural project software and you’ll find four quite different things under one name. Knowing which one you need saves a lot of demos.</p>
<ul class="ticks">
<li><strong>Design and drawing (CAD and BIM).</strong> Revit, ArchiCAD, Vectorworks and the like. They model the building. They don’t plan the people.</li>
<li><strong>Practice management.</strong> Timesheets, invoicing, project accounting and links to accounts software, often with resourcing included. Examples include Monograph, Synergy and Deltek. Thorough, but they ask the whole team to record their time, and they’re usually priced by the size of the firm.</li>
<li><strong>Programming and resource planning.</strong> A programme for each job, the whole team across every job, and whether each fee is on track. Linework is in this group, alongside general schedulers such as Float and Resource Guru, which aren’t made for architects but are widely used.</li>
<li><strong>Collaboration and document control.</strong> Sharing drawings with consultants and contractors, issue sheets and approvals. Usually a separate system, often chosen by the client or contractor.</li>
</ul>
<p>Most small and mid-sized practices feel the pain first in the third group: “who’s free?”, “when can we start?” and “is this job losing money?”. That’s what the rest of this guide focuses on.</p>
<h2>What a UK practice should look for</h2>
<ul class="ticks">
<li><strong>RIBA stages and UK planning.</strong> Templates or sections for the RIBA Plan of Work, and room for pre-application advice, validation and the 8-, 13- or 16-week determination periods.</li>
<li><strong>Real working time.</strong> UK bank holidays, office closures, leave and part-time patterns, so dates are dates the team can hit.</li>
<li><strong>The right level of detail.</strong> Hours are too fine to plan with and weeks too coarse. Half days match how designers split their time (<a href="/guides/half-day-planning/">why half days work</a>).</li>
<li><strong>Every person across every job.</strong> One view that shows who’s over-booked, when, and who has room, without opening ten files.</li>
<li><strong>Quoting from the plan.</strong> Price a fee proposal from the stages, people and rates, then check you could start it if you win (<a href="/guides/pricing-a-design-job/">pricing a job from a programme</a>).</li>
<li><strong>Fees against progress.</strong> Fee used compared with work done, job by job, while there’s still time to act (<a href="/guides/fee-burn/">spotting fee burn</a>).</li>
<li><strong>A programme the client can read.</strong> A clean PDF with your practice logo.</li>
<li><strong>Timesheets: required or optional?</strong> Decide whether you want them before you choose. Some tools don’t work without them.</li>
<li><strong>Where your data lives.</strong> In the cloud with the supplier, or on your own computers and network.</li>
<li><strong>How you pay.</strong> Per person per month, by firm size, or once.</li>
<li><strong>Time to set up.</strong> If it takes a consultant and a month, it may never be used.</li>
</ul>
<h2>What it costs</h2>
<p>As a guide, checked in December 2026: general resource schedulers are typically priced per person on the schedule, roughly $5–12 a person a month; practice-management suites are usually priced by firm size, from tens to hundreds of pounds or dollars a month, and some only quote after a demo. Linework is a one-off licence per person who signs in, and you can plan people who never open it at no extra cost. See <a href="/compare/">how Linework compares</a> for details from each supplier’s own website.</p>
<h2>A quick way to choose</h2>
<ol class="steps">
<li>Write down the three questions you can’t answer quickly today, for example “who’s free in March?”.</li>
<li>Take one real current job and one real fee proposal.</li>
<li>Put both into each tool you’re trialling, with the people on them.</li>
<li>Use it in one real Monday resource meeting.</li>
<li>Keep the one the team actually opens the following week.</li>
</ol>
<h2>Where Linework fits</h2>
<p><a href="/architects/">Linework</a> was born in an architectural studio. It gives every job a programme in half days (with templates for a planning application and RIBA Stages 0–4), shows every person across every job with over-booked weeks in red, prices fee proposals from the plan, and tells you which fees are burning too fast. It runs on your own Windows and Mac computers, with no timesheets and no subscription.</p>
<p>It isn’t practice-management software: there’s no invoicing, accounts link or timesheet system. If you need those in the same place, a practice-management suite is the better choice, and we say so on our <a href="/compare/monograph/">comparison with Monograph</a>.</p>
<h2>Questions architects ask</h2>
<div class="faq">''' + ''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in _ap_faq) + '''</div>
<h2>Free tools to start with</h2>
''' + links_list([("Free project programme template (Excel, RIBA stages)", "/free-programme-template/"), ("How to write a programme for an architecture project", "/guides/architecture-project-programme/"), ("How to plan staff capacity in a small design studio", "/guides/staff-capacity-planning/")])
_ap_desc = 'A UK buyer’s guide to architecture project management software: CAD vs practice management vs resource planning, what to look for (RIBA stages, capacity, fees), costs and how to choose.'
PAGES.append((_ap_path, page(_ap_path, 'Architecture project management software: a UK buyer’s guide · Linework', _ap_desc,
    hero('Buyer’s guide', 'Choosing project software for an architecture practice',
         'Architectural project software means different things to different people. Here’s how the kinds differ, what a UK practice should look for, what it costs, and a quick way to choose.', False)
    + f'''<section><div class="wrap prose">{_ap_body}</div></section>{cta()}''',
    [article_ld(_ap_path, 'Choosing project software for an architecture practice', _ap_desc), _ap_faq_ld],
    crumbs=[('Home', '/'), ('Guides', '/guides/'), ('Architecture project software', _ap_path)])))

# Guides hub
_gcards = ''.join(f'<a class="card link-card" href="{p}"><h3>{t}</h3><p>{d}</p></a>' for p, t, d in GUIDES)
PAGES.append(('/guides/', page('/guides/', 'Guides for planning a design studio · Linework',
    'Free guides and an Excel programme template for architects and design studios: pricing jobs, project programmes, staff capacity, fee burn and half-day planning.',
    hero('Guides', 'Guides for planning a design studio',
         'Practical, tool-free guides to programming jobs, planning your team’s time and keeping fees in check, plus a free programme template.', False) + f'''
<section><div class="wrap"><div class="grid3">{_gcards}</div></div></section>
<section class="alt"><div class="wrap prose"><h2>Comparing tools?</h2><p>See <a href="/compare/">how Linework compares</a> with spreadsheets, Resource Guru, Float, monday.com and Monograph, including when they’re the better choice.</p></div></section>
{cta()}''', crumbs=[('Home', '/'), ('Guides', '/guides/')])))

# ---------------------------------------------------------------- About
PAGES.append(('/about/', page('/about/', 'About Linework · Planning software born in an architectural studio',
    'About Linework: resource planning and programme software born in an architectural studio and made for design studios of every kind. Made in the UK by Ruby Software Systems.',
    hero('About', 'About Linework', 'Linework was born in an architectural studio, and it’s made for design studios of every kind.', False) + f'''
<section><div class="wrap prose">
<h2>Where it came from</h2>
<p>Linework started as the planning tool one practice needed and couldn’t find: something that could programme a job properly, show the whole team across every job, and say plainly whether each fee was holding up, without timesheets or a monthly bill for every person.</p>
<p>It was designed by a designer, around the way studios actually plan: in mornings and afternoons, around leave and bank holidays, with the Monday meeting in mind. What works for an architecture practice works just as well for interiors, landscape, graphic and brand studios, so that’s who it’s for.</p>
<h2>What we believe</h2>
<ul class="ticks">
<li><strong>Simple enough to use without a manual.</strong> If a feature needs explaining, it isn’t finished.</li>
<li><strong>Plan the work, don’t police it.</strong> No timesheets. A plan the team trusts is worth more than a record of every hour.</li>
<li><strong>Your studio, on your computers.</strong> No cloud account. One computer can share the studio across your office network.</li>
<li><strong>Buy it once.</strong> A one-off licence with a year of updates, not a subscription for every person, for ever. <a href="/no-subscription/">How the licence works</a>.</li>
<li><strong>Know what it isn’t.</strong> Linework isn’t accounting or practice-management software, and won’t become it.</li>
</ul>
<h2>The name</h2>
<p>The name comes from the lines designers draw, and the bars on a programme. Linework was called DATUM until version 1.5, in December 2026. Only the name changed.</p>
<h2>Who makes it</h2>
<p>Linework is made in the UK by Ruby Software Systems. Questions, ideas and “could it do this?” are all welcome at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>Read more</h2>
{links_list([('How Linework works', '/#how'), ('Guides and the free programme template', '/guides/'), ('How Linework compares', '/compare/')])}
</div></section>
{cta()}''', [{"@type": "AboutPage", "@id": SITE + "/about/#about", "url": SITE + "/about/", "name": "About Linework", "about": {"@id": SITE + "/#org"}}],
    crumbs=[('Home', '/'), ('About', '/about/')])))

# ---------------------------------------------------------------- Privacy
PAGES.append(('/privacy/', page('/privacy/', 'Privacy notice · Linework',
    'How Ruby Software Systems uses the personal information it collects through the Linework website.',
    hero('Privacy', 'Privacy notice', 'What we collect through this website, why, and what you can ask us to do with it.', False) + f'''
<section><div class="wrap prose">
<h2>Who we are</h2>
<p>This website is run by Ruby Software Systems, the maker of Linework. For anything about your information, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
<h2>The launch list</h2>
<p>If you join the launch list, we keep your email address, the page you signed up on and the date. We use it only to email you about Linework’s launch: when pricing and the free trial are available. We don’t sell it or share it for anyone else’s marketing.</p>
<p>We rely on your consent. You can withdraw it at any time by replying to any email from us or by emailing {EMAIL}, and we’ll remove your details. Otherwise, we delete the launch list within 12 months of launch.</p>
<h2>When you email us</h2>
<p>If you email us, we keep the conversation so we can reply and deal with your enquiry, and for as long as we need it for that.</p>
<h2>Who handles it for us</h2>
<ul>
<li><strong>Netlify</strong> hosts this website and stores launch list sign-ups. It may process information outside the UK, under the safeguards UK data protection law requires.</li>
<li><strong>Microsoft</strong> provides our email.</li>
<li><strong>Google Fonts</strong> supplies the typeface, so your browser contacts Google when a page loads.</li>
<li><strong>Cloudflare</strong> provides our website analytics.</li>
</ul>
<h2>Cookies and tracking</h2>
<p>This website doesn’t use cookies or advertising trackers. We use Cloudflare Web Analytics to see how many people visit, which pages they read and where they came from. It doesn’t use cookies, doesn’t follow you across other websites and doesn’t identify you. When someone downloads the free template, we count the download, without recording who it was.</p>
<h2>Your rights</h2>
<p>You can ask to see the information we hold about you, have it corrected or deleted, or object to how we use it. Email {EMAIL}. If you’re unhappy with how we’ve handled your information, you can complain to the <a href="https://ico.org.uk/make-a-complaint/">Information Commissioner’s Office</a>.</p>
<p class="small-print">Last updated 4 December 2026.</p>
</div></section>''', crumbs=[('Home', '/'), ('Privacy', '/privacy/')])))


def main():
    for path, doc in PAGES:
        out = 'index.html' if path == '/' else path.strip('/') + '/index.html'
        os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        open(out, 'w').write(doc)
    open('404.html', 'w').write(page('/404.html', 'Page not found · Linework', 'This page doesn’t exist.',
        '<section class="hero sub"><div class="wrap"><h1>Page not found</h1><p class="lead">That page doesn’t exist. <a href="/">Go to the Linework home page</a>.</p></div></section>')
        .replace('<meta name="robots" content="index,follow">', '<meta name="robots" content="noindex">'))
    confirmation = page('/launch-thanks/', 'You’re on the launch list · Linework', 'Launch registration confirmation.',
        '<section class="hero sub"><div class="wrap"><h1>You’re on the launch list.</h1><p class="lead">We’ll email you when the trial opens.</p><a href="/">Return to Linework</a></div></section>')
    os.makedirs('launch-thanks', exist_ok=True)
    open('launch-thanks/index.html', 'w').write(confirmation.replace('content="index,follow"', 'content="noindex"'))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path, _ in PAGES:
        sm.append(f' <url><loc>{SITE}{path}</loc><lastmod>{TODAY}</lastmod><priority>{"1.0" if path == "/" else "0.8"}</priority></url>')
    sm.append('</urlset>')
    open('sitemap.xml', 'w').write('\n'.join(sm) + '\n')
    open('robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
    print('Built', len(PAGES), 'pages')


if __name__ == '__main__':
    main()
