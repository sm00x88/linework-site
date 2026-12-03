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
  <a href="/#how">How it works</a><a href="/#studios">Who it’s for</a><a href="/#pricing">Pricing</a><a href="/#faq">FAQ</a>
  <a class="btn primary" href="/#contact">Get in touch</a>
 </nav>
</div></header>'''

FOOTER = f'''<footer><div class="wrap">
 <div class="foot-links">
  <a href="/architects/">For architects</a><a href="/interior-designers/">For interior designers</a><a href="/landscape-architects/">For landscape architects</a><a href="/graphic-design-studios/">For graphic and brand studios</a><a href="/resource-planning/">Resource planning guide</a><a href="/no-subscription/">No subscription</a><a href="{GUIDE}">User guide (PDF)</a>
 </div>
 <div class="foot-legal"><span>© 2026 Ruby Software Systems. All rights reserved.</span><span>Linework was called DATUM until version 1.5.</span></div>
</div></footer>'''

ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": "Ruby Software Systems", "url": SITE + "/",
       "logo": SITE + "/img/icon-180.png", "email": EMAIL}
APP = {"@type": "SoftwareApplication", "@id": SITE + "/#app", "name": "Linework",
       "alternateName": "DATUM",
       "applicationCategory": "BusinessApplication", "applicationSubCategory": "Resource planning and project scheduling",
       "operatingSystem": "Windows, macOS, Android", "url": SITE + "/", "image": SITE + "/img/og.png",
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
<script type="application/ld+json">
{ld}
</script>
</head>
<body>

{HEADER}
{crumb_html}
<main>
{main}
</main>

{FOOTER}
</body>
</html>
'''


def cta(heading='See if Linework suits your studio.', text='Tell us a little about your studio and we’ll be in touch.'):
    return f'''<section class="alt contact" id="contact"><div class="wrap">
 <div class="kicker">Get in touch</div>
 <h2>{heading}</h2>
 <p class="intro">{text}</p>
 <a class="btn primary" href="mailto:{EMAIL}?subject=Linework">{EMAIL}</a>
</div></section>'''


def landing(kicker, h1, lead, image, alt, sections, related):
    body = [f'''<section class="hero sub"><div class="wrap">
 <div class="kicker">{kicker}</div>
 <h1>{h1}</h1>
 <p class="lead">{lead}</p>
 <div class="cta"><a class="btn primary" href="#contact">Register your interest</a><a class="btn ghost" href="/#how">See how it works</a></div>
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
     "Yes. A new studio gets a 30-day free trial. Get in touch and we’ll set you up."),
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
               ("Resource planning for small design studios: a guide", "/resource-planning/"), ("Project planning software with no subscription", "/no-subscription/")]


def related(skip):
    return [r for r in RELATED_ALL if r[1] != skip]


PAGES = []

# ---------------------------------------------------------------- Home
home = open('src/home.html').read().replace('@@FAQ@@', faq_section())
VIDEO_LD = {"@type": "VideoObject", "name": "A quick look at Linework",
            "description": "One minute with Linework: start a plan from a template, move and stretch tasks, see every project and person, spot a busy week, move work to someone with room, track fees and print the weekly resource sheet.",
            "thumbnailUrl": SITE + "/img/linework-demo-poster.webp", "uploadDate": "2026-12-03", "duration": "PT1M6S",
            "contentUrl": SITE + "/img/linework-demo.mp4", "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-GB"}
PAGES.append(('/', page('/', 'Linework · Resource planning software for design studios',
                        'Resource planning and project programme software for design studios. Plan jobs in half days, see who’s free and track fee burn. Windows and Mac, no subscription.',
                        home, [FAQ_LD, VIDEO_LD])))

# ---------------------------------------------------------------- Architects
PAGES.append(('/architects/', page('/architects/', 'Resource planning & programme software for architects · Linework',
    'Programme and resource planning software for architects. Plan RIBA stages and planning applications, see who’s free and track fees. No subscription.',
    landing('For architects', 'Resource planning and programme software for architects',
            'Linework was born in an architectural studio. Programme each job from appointment to planning submission and tender, see your whole team across every job, and know whether each fee is holding up.',
            'programme-chart.webp', 'A Linework programme for an architectural project, with tasks, milestones and who is doing what',
            [('Programmes that follow the way architects work', [
                'Start from a template for a <strong>planning application</strong> or <strong>RIBA Stages 0–4</strong>, or copy a past job and move it to a new start date. Plan tasks to the half day (AM / PM), set milestones such as the pre-app meeting, planning submission and tender issue, and link tasks so a slipped survey moves everything after it.',
                'Linework knows UK bank holidays, your office closures and everyone’s leave, so the dates it gives you are dates your team can actually hit. When it’s time to show the client, export a clean PDF programme with your practice logo at the top.']),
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


def main():
    for path, doc in PAGES:
        out = 'index.html' if path == '/' else path.strip('/') + '/index.html'
        os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
        open(out, 'w').write(doc)
    open('404.html', 'w').write(page('/404.html', 'Page not found · Linework', 'This page doesn’t exist.',
        '<section class="hero sub"><div class="wrap"><h1>Page not found</h1><p class="lead">That page doesn’t exist. <a href="/">Go to the Linework home page</a>.</p></div></section>')
        .replace('<meta name="robots" content="index,follow">', '<meta name="robots" content="noindex">'))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path, _ in PAGES:
        sm.append(f' <url><loc>{SITE}{path}</loc><lastmod>{TODAY}</lastmod><priority>{"1.0" if path == "/" else "0.8"}</priority></url>')
    sm.append('</urlset>')
    open('sitemap.xml', 'w').write('\n'.join(sm) + '\n')
    open('robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
    print('Built', len(PAGES), 'pages')


if __name__ == '__main__':
    main()
