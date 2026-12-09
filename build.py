from pathlib import Path
from html import escape
import re
from content import services, sectors, faqs
out=Path('dist')
phone='7250 30 7422'
address='sanskarsharma0310@gmail.com'
mail=f'mailto:{address}?subject=Project%20enquiry'
def link(url,label,cls=''):return f'<a class="{cls}" href="{url}">{label}</a>'
def pageurl(slug):return '/'+slug+'.html'
def key(label):return re.sub('[^a-z0-9]+','-',label.lower()).strip('-')
def label(txt):return f'<span class="eyebrow">{txt}</span>'
def title(txt,sub=''):return f'<div class="heading"><h2>{txt}</h2>'+ (f'<p>{sub}</p>' if sub else '')+'</div>'
def wrap(txt,cls='',id=''):return '<section'+(f' id="{id}"' if id else '')+f' class="section {cls}"><div class="bound">{txt}</div></section>'
def btn(slug,txt):return link(pageurl(slug),txt,'btn')
def ic(i):
 paths=['<rect x="2" y="4" width="20" height="15" rx="2"/><path d="M2 9h20m-14 13h8"/>','<circle cx="10" cy="10" r="6"/><path d="m15 15 6 6M7 11l2-3 3 1"/>','<path d="m3 18 5-7 4 3 8-10M14 4h6v6"/>','<path d="M3 4h18v12H9l-6 5zM7 8h10M7 12h7"/>']
 return '<span class="icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+paths[i%4]+'</svg></span>'
glyphs = {
    'arrow': '<path d="M4 12h15m-6-6 6 6-6 6"/>',
    'phone': '<path d="m7 3 3 5-2.5 2a14 14 0 0 0 6.5 6.5l2-2.5 5 3c-.5 3-2 4.5-4.5 4C10 19.8 4.2 14 3 7.5 2.5 5 4 3.5 7 3Z"/>',
    'growth': '<path d="m3 16 6-6 4 4 8-9m-6 0h6v6"/>',
    'check': '<circle cx="12" cy="12" r="9" fill="currentColor" stroke="none"/><path d="m8 12 2.6 2.7 5.4-5.4" stroke="var(--yellow)"/>',
    'web': '<rect x="3" y="4" width="18" height="14" rx="2"/><path d="M3 8h18m-13 13h8m-4-3v3"/>',
    'target': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    'share': '<path d="m14 3 7 6-7 6v-4c-4.5 0-7 2-8 5 0-6 3-9 8-9V3Z"/><path d="M7 7H4v13h14v-4"/>',
    'eye': '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="2.5"/>',
    'real-estate': '<path d="m2 11 10-8 10 8M5 10v11h14V10m-10 11v-7h6v7"/>',
    'hospitals': '<path d="M5 21V5h14v16M2 21h20m-12 0v-4h4v4m-5-11h6m-3-3v6"/>',
    'restaurants': '<path d="M4 3v5c0 4 6 4 6 0V3M7 3v18m11 0V3c-4 2-5 8 0 9"/>',
    'schools': '<path d="m2 9 10-5 10 5-10 5L2 9Zm4 2v5c3 4 9 4 12 0v-5m4-2v7"/>',
    'search': '<circle cx="10" cy="10" r="6.5"/><path d="m15 15 6 6m-3-19 .9 2.3L21 5l-2.1.8L18 8l-.8-2.2L15 5l2.2-.7z"/>',
    'content': '<rect x="2.5" y="4" width="16" height="12" rx="2"/><path d="m8 8 4 2-4 2zM6 16v4l5-4m8-3h2v7l-3-2h-3"/>',
    'landing': '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 8h18m-14 4h5m-5 4h3m4-3 4 2-2 1-1 2z"/>',
    'star': '<path fill="currentColor" stroke="none" d="m12 2 2.9 6.2 6.8.9-5 4.8 1.3 6.8-6-3.3-6 3.3 1.3-6.8-5-4.8 6.8-.9z"/>',
    'bolt': '<path fill="currentColor" stroke="none" d="M13 1 4 14h6l-1 9 11-15h-7l2-7z"/>',
    'report': '<path d="M4 3v17h17m-13-4v-3m5 3V9m5 7V6"/>',
    'mail': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m3 6 9 7 9-7"/>',
    'up': '<path d="m6 14 6-6 6 6"/>',
}
def glyph(name):
    return f'<svg class="glyph" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{glyphs[name]}</svg>'

brand_mark = '<svg class="studio-mark" viewBox="0 0 44 42" fill="none" aria-hidden="true"><path d="M4 30 17 13l-2 19L38 6m-9 1 10-2-2 10" stroke="currentColor" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/></svg>'
brand=link('/',brand_mark+'<span>Sanskar <b>Studio</b></span>','brand')
tel=link('tel:7250307422',phone)
email=link(mail,address)
proposal=btn('contact','Get a Free Proposal')
call=link('tel:7250307422','Call the studio','btn mobilecall')
def group(name,links):return f'<div class="linkgroup"><strong>{name}</strong>'+''.join(links)+'</div>'
def menu(name,groups):return f'<details class="navgroup"><summary>{name}</summary><div class="drop">{groups}</div></details>'
def sublinks(s):return [link(pageurl(s[0])+'#'+key(t),t) for t,_ in s[5]]
def svlink(s):return link(pageurl(s[0]),s[1])
nav = ''.join([
    menu('Digital Marketing', group(link('/#services','All services'), []) + ''.join(group(svlink(s), sublinks(s)) for s in services[1:])),
    menu('Web Design', group(svlink(services[0]), sublinks(services[0]))),
    menu('Google Ads', group(svlink(services[2]), sublinks(services[2]))),
    menu('Social Media', group(svlink(services[3]), sublinks(services[3]))),
    menu('Industries', group('Who we work with', [svlink(s) for s in sectors])),
    menu('About', group('Sanskar Studio', [link('/about.html','About us'), link('/about.html#approach','Our approach'), link('/#examples','Campaign examples'), link('/contact.html#faq','FAQs')]) + group('Contact', [tel, email])),
])
def site_header(slug, current_path):
    proposal_url = '/contact.html' + ('?service=' + slug if slug in {s[0] for s in services} else '')
    quote = link(proposal_url, glyph('arrow') + '<span><span class="quote-prefix">Get a </span>Free Proposal</span>', 'top-action quote-action')
    if slug == 'contact':
        quote = link(mail, glyph('arrow') + 'Email the Studio', 'top-action quote-action')
    quick_call = link('tel:7250307422', glyph('phone') + 'Call Studio', 'top-action call-action')
    return (
        '<a href="#main" class="skip">Skip to content</a><header class="studio-header"><div class="header-row">'
        +brand+'<button class="menubtn" aria-expanded="false" aria-controls="navigation">Menu</button>'
        +f'<nav id="navigation" aria-label="Main navigation">{nav}</nav>{quick_call}{quote}</div></header>'
    ).replace(f'href="{current_path}"',f'aria-current="page" href="{current_path}"')
footer='<footer><div class="bound foot">'+group(brand,[tel,email])+group('Services',[svlink(s) for s in services])+group('Industries',[svlink(s) for s in sectors])+group('Studio',[link('/about.html','About us'),link('/contact.html#faq','FAQs'),link('/contact.html','Project enquiries')])+'</div></footer>'
def page(slug,name,desc,body):
 current_path = '/' if slug == 'index' else pageurl(slug)
 def mark_current(html):
    return html.replace(f'href="{current_path}"', f'aria-current="page" href="{current_path}"')
 service_names = {record[0] for record in services}
 if slug in service_names:
    proposal_path = '/contact.html?service=' + slug
    body = body.replace('href="/contact.html"', f'href="{proposal_path}"')
 page_header = site_header(slug, current_path)
 (out/(slug+'.html')).write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(name)} | Sanskar Studio</title><meta name="description" content="{escape(desc,quote=True)}"><link rel="stylesheet" href="/style.css"><link rel="stylesheet" href="/studio.css"><script defer src="/site.js"></script><script defer src="/contact-events.js"></script></head><body class="page-{slug}">{page_header}<main id="main" tabindex="-1">{body}</main>{mark_current(footer)}</body></html>')
def faq(items):return '<div class="accordion">'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in items)+'</div>'
def form():
 options=''.join(f'<option value="{s[0]}">{s[1]}</option>' for s in services)
 return f'<form class="brief"><label>Business name<input required name="business" autocomplete="organization" maxlength="160"></label><label>Service of interest<select name="service" required><option value="">Choose a service</option>{options}<option>Help me choose</option></select></label><label>What result do you want?<textarea name="goal" required maxlength="1500" placeholder="For example, more campus visits from local families"></textarea></label><button class="btn">Open email draft</button><small>Review and send the draft in your email app.</small><div class="draft-fallback" hidden><label>Draft text<textarea readonly></textarea></label><small>If your email app did not open, copy this text into an email to {email}.</small></div></form>'
def enquiry():
    return wrap('<div class="invite"><h2>Have a project in mind?</h2><div>'+tel+'<br>'+email+'</div>'+proposal+'</div>','enquiry','enquire')

def sector_feature():
    controls = []
    panels = []
    for index, sector in enumerate(sectors):
        slug, name, heading = sector[:3]
        selected = index == 0
        controls.append(f'<button aria-pressed="{str(selected).lower()}" data-case="{slug}" aria-controls="case-{slug}">{name}</button>')
        visibility = '' if selected else ' hidden'
        panels.append(f'<article class="feature" id="case-{slug}"{visibility}><img src="/{slug}.webp" alt="{name} setting" loading="lazy"><div>{label("Illustrative campaign")}<h3>{heading}.</h3>{link(pageurl(slug),"Explore campaign")}</div></article>')
    return wrap('<span id="industries"></span><div class="featurehead"><h2>Industry campaigns</h2><div class="switch">' + ''.join(controls) + '</div></div>'+''.join(panels),'gallery','examples')

def crumb(name):
    return '<div class="crumb">'+link('/','Home')+' <span aria-hidden="true">›</span> '+name+'</div>'

def service_strip():
    offers = [
        ('websites', 'web', 'Website design', 'Business websites', 'Built for enquiries'),
        ('seo', 'target', 'Organic search', 'Local SEO', 'Reach nearby customers'),
        ('google-ads', 'share', 'Paid advertising', 'Google Ads', 'Reach people ready to buy'),
        ('social-media', 'eye', 'Brand visibility', 'Social media', 'Start more conversations'),
    ]
    cards = []
    for slug, icon, label_text, name, detail in offers:
        content = f'<span class="tile-icon">{glyph(icon)}</span><small>{label_text}</small><strong>{name}</strong><span class="tile-detail">{detail}</span>'
        cards.append(link(pageurl(slug), content, 'outcome-card'))
    return '<section class="outcome-grid" aria-label="Our services">' + ''.join(cards) + '</section>'

def service_catalogue():
    # Each chip leads to the relevant subsection of an existing service or industry page.
    listings = [
        ('SEO & Search Visibility', '/seo.html', 'search',
         'Help nearby customers find the right service in search, from your Google listing to the page that answers their question.',
         [('Local SEO', 'seo#local-seo'), ('Technical SEO', 'seo#technical-seo'), ('On-page SEO', 'seo#on-page-seo'), ('Location pages', 'seo#local-seo')]),
        ('Performance & Paid Search', '/google-ads.html', 'target',
         'Reach people looking for your services. Connect each ad to a relevant offer and track the enquiries it brings.',
         [('Search campaigns', 'google-ads#search-campaigns'), ('Keyword targeting', 'google-ads#keyword-targeting'), ('Landing pages', 'websites#landing-pages'), ('Ad reporting', 'google-ads#campaign-reporting')]),
        ('Web Design & Development', '/websites.html', 'web',
         'Give visitors a fast, mobile-friendly place to explore your services, book a visit or get in touch.',
         [('Business websites', 'websites#business-websites'), ('Website redesign', 'websites#website-redesign'), ('Landing pages', 'websites#landing-pages')]),
        ('Social Media & Content', '/social-media.html', 'content',
         'Turn customer questions and upcoming offers into posts, short videos and a publishing schedule your team can follow.',
         [('Content planning', 'social-media#content-planning'), ('Creative production', 'social-media#creative-production'), ('Channel management', 'social-media#channel-management')]),
        ('Campaign Landing Pages', '/websites.html#landing-pages', 'landing',
         'Give each campaign one clear next step, whether a visitor wants a property walkthrough, a table or a school tour.',
         [('Project enquiries', 'real-estate#customer-journey'), ('Reservations', 'restaurants#customer-journey'), ('School tours', 'schools#customer-journey')]),
        ('Campaign Measurement', '/google-ads.html#campaign-reporting', 'report',
         'See what happens after a click. Review spend and contact attempts alongside the bookings and enquiries your team confirms.',
         [('Ad reporting', 'google-ads#campaign-reporting'), ('Site visits', 'real-estate#what-to-measure'), ('Appointments', 'hospitals#what-to-measure')]),
    ]
    badges = [('star', 'Organic reach'), ('growth', 'Paid media'), ('bolt', 'Web design')]
    cards = []
    for i, (heading, url, icon, description, topics) in enumerate(listings):
        badge = ''
        if i < len(badges):
            symbol, caption = badges[i]
            badge = f'<span class="service-ribbon">{glyph(symbol)}{caption}</span>'
        chips = []
        for name, destination in topics:
            slug, anchor = destination.split('#')
            chips.append(link(pageurl(slug) + '#' + anchor, name))
        cards.append(
            '<div class="service-slot"><article class="catalogue-card">' + badge
            + f'<div class="service-tools"><span class="service-number" aria-hidden="true">{i+1:02}</span>'
            + f'<span class="service-symbol">{glyph(icon)}</span></div>'
            + f'<h3>{link(url, heading)}</h3><p>{description}</p>'
            + '<div class="service-chips">' + ''.join(chips) + '</div></article></div>'
        )
    return (
        '<section class="service-catalogue" id="services" aria-labelledby="services-heading">'
        '<div class="catalogue-bound"><h2 id="services-heading">Digital marketing services</h2>'
        '<div class="catalogue-grid">' + ''.join(cards) + '</div></div>'
        '<a class="catalogue-contact" href="/contact.html">' + glyph('mail') + 'Contact studio</a></section>'
    )

def home_hero():
    industry_icons = ''.join(
        f'<a href="{pageurl(s[0])}" aria-label="Marketing for {s[1].lower()}" title="{s[1]}">{glyph(s[0])}</a>'
        for s in sectors
    )
    return (
        '<section class="masthead" aria-labelledby="home-heading">'
        '<img class="reach reach-human" src="/human.webp" alt="" width="900" height="537" fetchpriority="high">'
        '<img class="reach reach-robot" src="/tech.webp" alt="" width="900" height="377">'
        '<div class="hero-tag tag-growth"><span>'+glyph('growth')+'</span>Local Growth</div>'
        '<div class="hero-tag tag-results"><span>'+glyph('check')+'</span>Campaign Tracking</div>'
        '<div class="mast-copy"><span class="mast-kicker">Web Design | Search | Social</span>'
        '<h1 id="home-heading"><span class="gradient-title">Digital-First</span><span>Digital Marketing Agency</span></h1>'
        '<p class="mast-subtitle">Websites and campaigns for local business growth.</p>'
        '<a class="strategy-link strategy-desktop" href="/contact.html"><span>'+glyph('arrow')+'</span>Get Your Growth Strategy</a>'
        '<a class="strategy-link strategy-mobile" href="tel:7250307422"><span>'+glyph('phone')+'</span>Call the Studio</a>'
        '<div class="industry-line"><span>Built for local businesses</span><div>'+industry_icons+'</div></div>'
        '</div></section>'
    )

intro=wrap('<div class="aboutgrid"><div>'+label('About Sanskar Studio')+'<h2>From a local search to a real enquiry.</h2><p>We design websites and run campaigns for the moments people choose where to visit, book or buy.</p>'+btn('about','Meet the studio')+'</div><img class="industryimg" src="/websites.webp" loading="lazy" alt="Website planning materials"></div>','studio-intro')
home_tools = '<div class="home-tools"><a href="#main" class="return-top" aria-label="Back to top" hidden>'+glyph('up')+'</a><a href="tel:7250307422" class="quick-phone" aria-label="Call Sanskar Studio">'+glyph('phone')+'</a></div>'
page('index','Digital marketing for local businesses','Websites, SEO, Google Ads and social media for local businesses.',home_hero()+service_strip()+intro+service_catalogue()+sector_feature()+wrap(title('Common questions')+faq(faqs[:3]),'pale')+enquiry()+home_tools)

def inner(heading,desc):
    return wrap(f'<h1>{heading}</h1><p class="lead">{desc}</p>'+proposal+call,'subhero')

def rows(items):
    return '<div class="editorialrows">'+''.join(f'<article id="{key(t)}"><h3>{t}</h3><p>{d}</p></article>' for t,d in items)+'</div>'

def service_intro(service):
    slug,name,category,_,description = service[:5]
    return wrap(crumb(name)+f'<div class="aboutgrid"><div>{label(category)}<h1>{name}</h1><p class="lead">{description}</p>{proposal}{call}</div><img class="industryimg" src="/{slug}.webp" alt=""></div>','industryhero')

for s in services:
    included = s[5]
    plan = faq([('What will I receive?',s[7]),('What should I prepare?',s[6]),('How will we measure it?',s[8])])
    page(s[0],s[1],s[4],service_intro(s)+wrap(title('What’s included')+rows(included))+wrap(title('Project details')+plan,'pale')+enquiry())

for s in sectors:
    related = '<span class="related">'+''.join(svlink(a) for a in services if a[0] in s[-2:])+'</span>'
    hero = wrap(crumb(s[1])+f'<div class="aboutgrid"><div>{label("Industry marketing")}<h1>Digital marketing for {s[1].lower()}</h1><p class="lead">{s[2]}.</p>{proposal}{call}</div><img class="industryimg" src="/{s[0]}.webp" alt="{s[1]} setting"></div>','industryhero')
    steps=rows([('Campaign approach',s[4]),('Customer journey','<span class="steps">'+''.join(f'<span>{step}</span>' for step in s[7:10])+'</span>'),('What to measure',s[6]+' and '+s[5].lower()+'.'),('Related services',related)])
    page(s[0],'Digital marketing for '+s[1].lower(),s[2]+'.',hero+wrap(title('An illustrative campaign')+steps)+enquiry())

approach=wrap('<span id="process"></span>'+title('Our approach')+rows([('Plan','We agree on your audience, budget and the action you want a customer to take.'),('Launch','You review the work. We test the pages and contact links before launch.'),('Refine','Compare contact attempts with confirmed enquiries to guide the next change.')]),'','approach')
page('about','About the studio','How Sanskar Studio works with local businesses.',wrap(crumb('About us')+'<div class="aboutgrid"><div>'+label('About Sanskar Studio')+'<h1>Local businesses.<br><em>Digital growth.</em></h1><p>Websites, search and social campaigns built around the enquiries your business needs.</p>'+proposal+call+'</div><img class="industryimg" src="/social-media.webp" alt="Creative planning materials"></div>','about-banner')+approach+enquiry())
contact_banner=wrap(crumb('Contact us')+'<h1>Let’s plan your next<br><em>digital campaign.</em></h1><p>Share your business, service and goal.</p>','contact-banner')
contact_band='<div class="contact-band">Prefer to call? '+tel+'</div>'
contact_form=wrap('<div class="contactgrid"><div><h2>Project enquiry</h2><p>Tell Sanskar what you’d like to achieve, or email directly.</p>'+email+'</div>'+form()+'</div>','contactpage')
page('contact','Project enquiries','Tell Sanskar about your project or call the studio directly.',contact_banner+contact_band+contact_form+wrap(title('Common questions')+faq(faqs[:4]),'pale','faq'))
