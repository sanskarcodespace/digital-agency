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
brand=link('/','<b class="monogram" aria-hidden="true">S</b><span>Sanskar <b>Studio</b></span>','brand')
tel=link('tel:7250307422',phone)
email=link(mail,address)
proposal=btn('contact','Get a proposal')
call=link('tel:7250307422','Call the studio','btn mobilecall')
def group(name,links):return f'<div class="linkgroup"><strong>{name}</strong>'+''.join(links)+'</div>'
def menu(name,groups):return f'<details class="navgroup"><summary>{name}</summary><div class="drop">{groups}</div></details>'
def sublinks(s):return [link(pageurl(s[0])+'#'+key(t),t) for t,_ in s[5]]
def svlink(s):return link(pageurl(s[0]),s[1])
nav=menu('Digital marketing',''.join(group(svlink(s),sublinks(s)) for s in services[1:]))+menu('Web design',group(svlink(services[0]),sublinks(services[0])))+menu('Industries',group('Industry campaigns',[svlink(s) for s in sectors]))+menu('Agency',group('Explore the studio',[link('/about.html','About us'),link('/about.html#approach','Our approach'),link('/#examples','Campaign examples'),link('/contact.html#faq','FAQs')]))
header=f'<a href="#main" class="skip">Skip to content</a><div class="utility"><span aria-hidden="true">☎︎</span>{tel}<i></i><span aria-hidden="true">✉︎</span>{email}</div><header><div class="bound nav">{brand}<button class="menubtn" aria-expanded="false" aria-controls="navigation">Menu</button><nav id="navigation" aria-label="Main navigation">{nav}</nav>{proposal}</div></header>'
footer='<footer><div class="bound foot">'+group(brand,[tel,email])+group('Services',[svlink(s) for s in services])+group('Industries',[svlink(s) for s in sectors])+group('Studio',[link('/about.html','About us'),link('/contact.html#faq','FAQs'),link('/contact.html','Project enquiries')])+'</div></footer>'
def page(slug,name,desc,body):
 current_path = '/' if slug == 'index' else pageurl(slug)
 def mark_current(html):
    return html.replace(f'href="{current_path}"', f'aria-current="page" href="{current_path}"')
 service_names = {record[0] for record in services}
 if slug in service_names:
    proposal_path = '/contact.html?service=' + slug
    body = body.replace('href="/contact.html"', f'href="{proposal_path}"')
 page_header = mark_current(header)
 if slug in service_names:
    page_header = page_header.replace('class="btn" href="/contact.html"',f'class="btn" href="{proposal_path}"')
 if slug == 'contact':
    page_header = page_header.replace(mark_current(proposal), link('tel:7250307422','Call the studio','btn'))
 (out/(slug+'.html')).write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(name)} | Sanskar Studio</title><meta name="description" content="{escape(desc,quote=True)}"><link rel="stylesheet" href="/style.css"><script defer src="/site.js"></script><script defer src="/contact-events.js"></script></head><body class="page-{slug}">{page_header}<main id="main" tabindex="-1">{body}</main>{mark_current(footer)}</body></html>')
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

def homepage_services():
    cards = ''.join(f'<article>{ic(i)}<h3>{svlink(s)}</h3><div class="chips">'+''.join(sublinks(s))+'</div></article>' for i,s in enumerate(services))
    return wrap(title('Digital marketing services')+'<div class="catalogue">'+cards+'</div>','catalogue-section')

def service_strip():
    names = ['Website design', 'SEO', 'Google Ads', 'Social media']
    return '<div class="offering" id="services"><div class="bound">'+''.join(link(pageurl(s[0]),ic(i)+label(s[2])+f'<strong>{names[i]}</strong><small>{s[3]}</small>') for i,s in enumerate(services))+'</div></div>'

hero = ('<section class="hero"><img class="hand left" src="/human.webp" alt="">'
        '<img class="hand right" src="/tech.webp" alt="">'
        '<div class="float f1">'+ic(1)+'Local search</div><div class="float f2">'+ic(2)+'Campaign strategy</div>'
        '<div class="herocopy">'+label('Web design · Search · Social')+
        '<h1><span>Growth-focused</span><br>Digital Marketing Agency</h1>'
        '<p>Helping local businesses turn searches into enquiries.</p>'+
        link('/contact.html','Plan your marketing strategy','btn herobtn')+call+
        '<div class="heronote">'+link('/about.html','Meet Sanskar Studio')+'</div></div></section>')
intro=wrap('<div class="aboutgrid"><div>'+label('About us')+'<h2>Digital marketing for local businesses</h2><p>We build websites and campaigns around the next step your customers take: a site visit, appointment, reservation or admissions enquiry.</p>'+btn('about','About the studio')+'</div><img class="industryimg" src="/websites.webp" loading="lazy" alt="Website planning materials"></div>','studio-intro')
page('index','Digital marketing for local businesses','Websites, SEO, Google Ads and social media for local businesses.',hero+service_strip()+intro+homepage_services()+sector_feature()+wrap(title('Common questions')+faq(faqs[:3]),'pale')+enquiry())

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
