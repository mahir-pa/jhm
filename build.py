"""Build the static company website from the supplied company profile."""
from pathlib import Path
from html import escape
import json
import argparse
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--site-url", help="The final HTTPS domain for an approved public launch.")
args = parser.parse_args()
SITE_URL = (args.site_url or "").rstrip("/")
if SITE_URL and (urlparse(SITE_URL).scheme != "https" or not urlparse(SITE_URL).netloc):
    parser.error("--site-url must be a complete HTTPS URL.")
COMPANY = "Jay Harsiddhimata Infrastructure LLP"
EMAIL = "jayharsiddhimatainfra5556@gmail.com"
PHONE = "+919925238217"
ADDRESS = "42, Kalyannagar Society, near SMC Botanical Garden, Ugat Bhesan Road, Ugat Village, Surat, Gujarat 395005"

def link(url, text, classes=""):
    return f'<a class="{classes}" href="{url}">{text}</a>'

def heading(label, title, description=""):
    return f'<div class="section-heading"><div><p class="eyebrow">{label}</p><h2>{title}</h2></div>' + (f'<p>{description}</p>' if description else '') + '</div>'

def page_intro(label, title, description):
    return f'<section class="page-intro wrap"><p class="eyebrow">{label}</p><h1>{title}</h1><p class="intro-copy">{description}</p></section>'

def callout():
    return f'<section class="contact-band wrap"><div><p class="eyebrow">YOUR NEXT PROJECT</p><h2>Let’s build something<br>that lasts.</h2></div><div><p>Discuss a scope, share a tender, or request our company profile.</p>{link("#contact","Speak with our team","button white")}</div></section>'

NAV = [
    ("index.html", "Home"), ("about.html", "Company"),
    ("services.html", "Services"), ("projects.html", "Projects"),
    ("people.html", "People"),
]
def header(current):
    nav = ''.join(f'<a href="{url}"'+(' aria-current="page"' if current == url else '')+f'>{name}</a>' for url,name in NAV)
    extra = ''.join(f'<a href="{url}"'+(' aria-current="page"' if current == url else '')+f'><strong>{name}</strong><small>{detail}</small></a>' for url,name,detail in [
        ("capacity.html","Equipment & capacity","Machinery, vehicles and site resources"),
        ("safety.html","Safety & quality","How we plan and execute on site"),
        ("credentials.html","Company credentials","Company information and profile")])
    return f'''<a class="skip-link" href="#main">Skip to content</a>
<div class="topline"><div class="wrap"><span>Civil construction · Landscaping · Garden maintenance</span><span>Surat, Gujarat</span></div></div>
<header class="site-header"><div class="wrap header-inner"><span class="nav-accent" aria-hidden="true"></span>
<a class="brand" href="index.html" aria-label="{COMPANY} home"><img src="assets/company-logo.jpeg" width="110" height="80" alt="{COMPANY}"><span>JAY HARSIDDHIMATA<small>INFRASTRUCTURE LLP</small></span></a>
<button class="menu-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
<nav id="site-nav" aria-label="Main navigation">{nav}<details class="nav-more"><summary>Capabilities<span class="nav-chevron" aria-hidden="true"></span></summary><div class="capability-menu"><p>DELIVERY CAPABILITIES</p>{extra}</div></details><a class="nav-contact" href="#contact">Get in touch</a></nav></div></header>'''

def footer():
    return f'''<footer id="contact" class="footer"><div class="wrap footer-main">
<div class="footer-brand"><img src="assets/company-logo.jpeg" width="140" height="102" alt="{COMPANY}" loading="lazy"><p>Civil expertise.<br>Living landscapes.<br>Lasting relationships.</p></div>
<div><h2>Let’s talk</h2><a href="tel:{PHONE}">+91 99252 38217</a><a href="tel:+919723655554">+91 97236 55554</a><a class="footer-mail" href="mailto:{EMAIL}">{EMAIL}</a><a class="whatsapp-link" href="https://wa.me/919925238217" target="_blank" rel="noopener">Chat on WhatsApp</a></div>
<div><h2>Visit us</h2><address>{ADDRESS}</address><a href="https://www.google.com/maps/search/?api=1&query=42+Kalyannagar+Society+Ugat+Bhesan+Road+Surat+395005" target="_blank" rel="noopener">Open address in Maps</a></div>
<div><h2>Explore</h2><a href="horticulture.html">Horticulture & garden care</a><a href="landscaping.html">Landscape development</a><a href="civil.html">Civil construction</a><a href="electrical.html">Electrical & instrumentation</a><a href="assets/company-profile.pdf" download>Download company profile</a></div>
</div><div class="wrap footer-bottom"><span>© 2026 {COMPANY}</span><span>Surat, Gujarat</span><a href="credentials.html">Company information</a></div></footer>'''

def write_page(filename, title, description, body, scene=False):
    structured = {
        "@context": "https://schema.org", "@type": "Organization",
        "name": COMPANY, "email": EMAIL, "telephone": PHONE,
        "foundingDate": "2025-07", "address": {
            "@type":"PostalAddress","streetAddress":"42, Kalyannagar Society, Ugat Bhesan Road, Ugat Village",
            "addressLocality":"Surat","addressRegion":"Gujarat","postalCode":"395005","addressCountry":"IN"
        },
        "areaServed":{"@type":"State","name":"Gujarat"},
    }
    if SITE_URL:
        structured["url"] = SITE_URL + "/"
        structured["logo"] = SITE_URL + "/assets/company-logo.jpeg"
    indexing = '<meta name="robots" content="index, follow"><link rel="canonical" href="' + SITE_URL + "/" + filename + '">' if SITE_URL else '<meta name="robots" content="noindex, nofollow">'
    social_image = (SITE_URL + "/" if SITE_URL else "") + "assets/company-logo.jpeg"
    html = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} | {COMPANY}</title><meta name="description" content="{escape(description,quote=True)}">
{indexing}<meta name="theme-color" content="#242044">
<meta property="og:type" content="website"><meta property="og:title" content="{escape(title,quote=True)} | {COMPANY}">
<meta property="og:description" content="{escape(description,quote=True)}"><meta property="og:image" content="{social_image}">
<link rel="icon" href="assets/company-logo.jpeg"><link rel="stylesheet" href="assets/style.css"><script type="application/ld+json">{json.dumps(structured)}</script></head>
<body>{header(filename)}<main id="main">{body}</main>{footer()}<script src="assets/site.js" defer></script>{'<script type="module" src="assets/landscape.js"></script>' if scene else ''}</body></html>'''
    (ROOT / filename).write_text(html)

def service_cards():
    data = [
        ("horticulture.html","green","Horticulture & garden care","Lawn and greenbelt maintenance, pruning, grass cutting and nursery care.","Growing spaces, cared for."),
        ("civil.html","purple","Civil construction","Industrial structures, roads, drainage, foundations and renovation.","Built on sound foundations."),
        ("electrical.html","amber","Electrical & instrumentation","Installation, cable works, earthing, lighting and commissioning.","The connections that matter."),
    ]
    return '<div class="service-grid">'+''.join(f'''<a class="service-card {color}" href="{url}"><div class="service-art"><img src="assets/service-{color}.webp" width="600" height="360" alt="" loading="lazy"><span>{small}</span></div><div class="service-card-copy"><h3>{name}</h3><p>{description}</p><span class="text-link">Explore the service</span></div></a>''' for url,color,name,description,small in data)+'</div>'

scene = '''<figure class="hero-visual"><div class="scene-top"><span>FROM GROUNDWORK TO GREEN SPACES</span><span>CONCEPT MODEL</span></div>
<div class="landscape-stage" data-landscape><img class="scene-fallback" src="assets/landscape-preview.webp" width="1100" height="900" alt="Illustrative landscaped site with trees, a pavilion, paths, a courtyard and electrical lighting"></div>
<div class="scene-tools"><span>Drag to explore</span><div role="group" aria-label="Rotate concept model"><button data-turn="left" aria-label="Rotate model left">↶</button><button data-turn="right" aria-label="Rotate model right">↷</button><button data-turn="reset">Reset</button></div></div>
<div class="scene-tabs" role="group" aria-label="Explore a capability"><button data-scene-mode="overview" aria-pressed="true">Full site</button><button data-scene-mode="landscape" aria-pressed="false">Landscaping</button><button data-scene-mode="civil" aria-pressed="false">Civil works</button><button data-scene-mode="electrical" aria-pressed="false">Electrical</button></div>
<figcaption id="scene-description" aria-live="polite">Explore the site by discipline. This model illustrates our service capabilities.</figcaption></figure>'''

home = f'''<section class="home-hero wrap"><div class="hero-copy"><p class="eyebrow"><span class="eyebrow-rule"></span> ROOTED IN EXPERIENCE. BUILT FOR TOMORROW.</p>
<h1>Spaces built<br>to <em>last.</em><br>Landscapes made<br>to <em>thrive.</em></h1>
<p>Horticulture, civil construction and maintenance, brought together by an experienced team in Surat.</p>
<div class="hero-actions">{link('services.html','Explore our expertise','button primary')}{link('assets/company-profile.pdf','Company profile','button secondary')}</div>
<div class="hero-assurance"><span>Gujarat-based</span><span>Technical leadership</span><span>End-to-end execution</span></div></div>{scene}</section>
<section class="facts wrap" aria-label="Company overview"><div><strong>12+</strong><span>Years of combined<br>industry experience</span></div><div><strong>2025</strong><span>LLP incorporated<br>in July</span></div><div><strong>3</strong><span>Connected disciplines<br>under one team</span></div><div><strong>Surat</strong><span>Local roots.<br>Wider project ambition.</span></div></section>
<section class="client-strip wrap"><p>CLIENT EXPERIENCE ACROSS THE LLP & LEGACY FIRMS</p><div><span>ONGC</span><span>GAIL</span><span>NPCIL / KAPS</span><span>GIPCL</span><span>Gujarat JHM Hotels</span></div></section>
<section class="section wrap">{heading("WHAT WE DO","One partner.<br>Connected capabilities.","From the greenbelt around an industrial site to the infrastructure within it, our disciplines work together.")}{service_cards()}</section>
<section class="story-section"><div class="wrap story-grid"><div><p class="eyebrow">A NEW ENTITY. AN ESTABLISHED FOUNDATION.</p><h2>Built on work.<br>Built on trust.</h2><p class="large-copy">Jay Harsiddhimata Infrastructure LLP brings together the experience of Jay Ambey Enterprise and Tirupati Narayanay.</p><p>Formed in July 2025, the LLP combines the firms’ technical knowledge, people and client relationships into one organization for construction, horticulture and allied works.</p>{link('about.html','Meet the company','text-link')}</div><div class="legacy-timeline"><article><span>2014</span><h3>Jay Ambey Enterprise</h3><p>Civil and maintenance experience, with government and institutional work.</p></article><article><span>2015</span><h3>Tirupati Narayanay</h3><p>Construction, horticulture, landscaping and allied civil expertise.</p></article><article><span>JULY 2025</span><h3>One LLP. A shared direction.</h3><p>A professional entity bringing the two operating legacies together.</p></article></div></div></section>
<section class="section wrap">{heading("THE WORK BEHIND THE CAPABILITY","Experience that<br>stands on its own.","A selection from the contracts listed in the supplied company profile.")}<div class="featured-projects">
<a href="projects.html#project-ongc-hazira"><span class="project-tag">LLP · CIVIL MAINTENANCE</span><h3>Residential building renewal</h3><p>Door and window replacement and exterior painting at ONGC Hazira Phase-II Colony, Surat.</p><div class="project-meta"><span>ONGC Hazira</span><strong>₹6.30 crore</strong></div></a>
<a href="projects.html#project-gail"><span class="project-tag">LEGACY FIRM · HORTICULTURE</span><h3>Greenbelt maintenance</h3><p>A three-year annual maintenance contract at GAIL’s Hazira Compressor Station.</p><div class="project-meta"><span>Jay Ambey Enterprise</span><strong>₹42.42 lakh</strong></div></a>
<a href="projects.html#project-earthspace"><span class="project-tag">LLP · LANDSCAPING</span><h3>Landscape maintenance support</h3><p>Supply of manpower for landscape maintenance at Earthspace, Ichhapore, Surat.</p><div class="project-meta"><span>Gujarat JHM Hotels</span><strong>₹36.39 lakh</strong></div></a>
</div><p class="source-note">Contract values and status are reproduced from the company profile. Earlier work is attributed to its executing firm.</p>{link('projects.html','Explore the project record','text-link')}</section>
<section class="capacity-preview"><div class="wrap"><div>{heading("READY FOR THE FIELD","People, equipment<br>and a plan.","Experienced supervision and an equipment base that supports both living landscapes and civil works.")}</div><div class="capacity-numbers"><div><strong>25</strong><span>Brush cutters</span></div><div><strong>10</strong><span>Lawn mowers</span></div><div><strong>50</strong><span>Sprinklers with stands</span></div><div><strong>3</strong><span>Tractors with trolley & tanker</span></div></div><p class="source-note">Equipment quantities as listed in the company profile.</p>{link('capacity.html','See our execution capacity','text-link')}</div></section>
<section class="section wrap assurance-grid"><div><p class="eyebrow">THE WAY WE WORK</p><h2>Care for the site.<br>Respect for the work.</h2><p>Our delivery approach brings quality, safe working methods and long-term client relationships into everyday execution.</p>{link('safety.html','Safety & quality approach','text-link')}</div><div class="assurance-list"><article><h3>Plan before mobilizing</h3><p>Define the scope, site conditions, resources and work methods before execution.</p></article><article><h3>Make safety part of the routine</h3><p>Safe Work Method Statements, Job Safety Analysis and toolbox meetings support site awareness.</p></article><article><h3>Keep the relationship going</h3><p>A partnership approach grounded in transparency, quality and timely delivery.</p></article></div></section>
<section class="profile-section wrap"><div><p class="eyebrow">FOR PROCUREMENT & PROJECT TEAMS</p><h2>The company,<br>in one document.</h2><p>Review the business background, service capabilities, contract record, team and equipment in the 12-page company profile.</p>{link('assets/company-profile.pdf','Download company profile','button primary')}</div><div class="profile-cover"><img src="assets/company-logo.jpeg" alt="" loading="lazy"><span>COMPANY PROFILE</span><strong>Capability.<br>Experience.<br>Execution.</strong><small>Jay Harsiddhimata Infrastructure LLP</small></div></section>{callout()}'''
write_page("index.html","Civil Construction, Landscaping & Horticulture in Surat","Jay Harsiddhimata Infrastructure LLP in Surat provides horticulture, garden maintenance, landscaping, civil construction and electrical services in Gujarat.",home,scene=True)

about = page_intro("THE COMPANY","Established experience.<br>A shared next chapter.","A Surat-based LLP bringing two operating legacies and complementary technical capabilities together.")
about += f'''<section class="section wrap two-column"><div><h2>One team for<br>connected work.</h2><p class="large-copy">{COMPANY} was incorporated in July 2025 under the Limited Liability Partnership Act, 2008.</p><p>The company profile describes the LLP as the consolidation of Jay Ambey Enterprise, established in 2014, and Tirupati Narayanay, established in 2015. Their work spans civil construction, horticulture, landscaping, maintenance and allied disciplines.</p><p>The LLP’s approach combines technical leadership, project management, quality control and the aim of building lasting client relationships.</p></div><aside class="fact-panel"><h3>Company at a glance</h3><dl><dt>Legal form</dt><dd>Limited Liability Partnership</dd><dt>Incorporated</dt><dd>July 2025</dd><dt>Registered location</dt><dd>Surat, Gujarat, India</dd><dt>Designated partners</dt><dd>Nimisha Pratik Patel<br>Pratik Ishwarbhai Patel</dd></dl></aside></section>
<section class="story-section"><div class="wrap two-column"><div><p class="eyebrow">OUR DIRECTION</p><h2>Grow with the<br>work we deliver.</h2></div><div><p class="large-copy">Deliver high-quality infrastructure and landscaping projects across Gujarat and India.</p><ul class="check-list"><li>Expand into larger government and institutional tenders.</li><li>Build long-term relationships through professional execution.</li><li>Integrate modern project management and technology-driven efficiency.</li><li>Strengthen the connection between civil works, green spaces and maintenance.</li></ul></div></div></section>
<section class="section wrap">{heading("TECHNICAL LEADERSHIP","Experience starts<br>with our people.")}<div class="two-column"><article class="simple-card"><h3>Nimisha Pratik Patel</h3><p class="role">Designated Partner</p><p>Former proprietor of Jay Ambey Enterprise. The company profile records experience in project management, quality control, operations, and government and institutional work.</p></article><article class="simple-card"><h3>Pratik Ishwarbhai Patel</h3><p class="role">Designated Partner</p><p>B.E. Electrical; previously a Construction Manager at Essar Projects India Ltd. His background covers major industrial projects alongside construction, horticulture and allied civil works.</p></article></div>{link('people.html','Meet the wider team','text-link')}</section>{callout()}'''
write_page("about.html","About the Company","Learn about the Surat-based LLP, its two legacy firms, designated partners and integrated construction and horticulture capabilities.",about)

services = page_intro("OUR EXPERTISE","Built, planted<br>and maintained.","An integrated scope for industrial, institutional, municipal and commercial spaces.")
services += f'<section class="section wrap">{service_cards()}<div class="service-extra"><h2>Landscape development</h2><p>Planting, green-space development and the civil and electrical works that bring outdoor spaces together.</p>{link("landscaping.html","Explore landscaping","button secondary")}</div></section>'
services += '<section class="story-section"><div class="wrap">'+heading("HOW THE DISCIPLINES CONNECT","A site works better<br>when the pieces do.")+'<div class="three-column"><article><h3>Develop the site</h3><p>Foundations, buildings, access roads, paths, drainage and utility infrastructure.</p></article><article><h3>Bring it to life</h3><p>Landscaping, lawns, trees, planting and the electrical systems that support the setting.</p></article><article><h3>Keep it performing</h3><p>Garden maintenance, vegetation management and civil repair or renovation over time.</p></article></div></div></section>'+callout()
write_page("services.html","Services","Explore horticulture, landscaping, civil construction, electrical and instrumentation services from Jay Harsiddhimata Infrastructure LLP.",services)

SERVICE_DETAILS = [
    ("horticulture.html","HORTICULTURE & GARDEN CARE","Healthy green spaces.<br>Consistent attention.","Routine care for lawns, gardens, trees, nurseries and industrial greenbelts.",
     ["Lawn and garden maintenance","Tree trimming and hedge maintenance","Grass cutting and vegetation clearance","Horticulture nursery care","Greenbelt maintenance","Garden maintenance manpower"],
     "Long-term care, organized around the site.","The profile records horticulture and greenbelt work across industrial plants, townships, public gardens and institutional settings. We bring site supervision and maintenance resources to recurring contracts.",
     ["Industrial greenbelts and plant premises","Townships and public gardens","Hospitality and institutional landscapes"],
     "Maintenance of lawns, hedges, trees and a horticulture nursery at KAPS 1 & 2 is listed under Jay Ambey Enterprise. The profile also records its GAIL Hazira greenbelt maintenance contract."),
    ("landscaping.html","LANDSCAPE DEVELOPMENT","Outdoor spaces<br>with a lasting purpose.","Horticulture, civil detailing and landscape lighting brought together into a practical outdoor environment.",
     ["Landscape development and improvement","Lawn and planting works","Tree and nursery-related works","Paved garden paths and outdoor civil works","Landscape lighting installation","Follow-on garden maintenance"],
     "Design intent meets site execution.","Our capability combines the horticulture team with civil and electrical experience. This supports outdoor works that need planting, access, drainage and lighting to function together.",
     ["Hospitality and institutional grounds","Public gardens and recreation spaces","Industrial and commercial landscapes"],
     "The profile lists landscape maintenance at Earthspace, Surat, and legacy landscape lighting work for Ekta Nursery, Butterfly Garden and Cactus Garden at Kevadia through VIN LED System."),
    ("civil.html","CIVIL CONSTRUCTION & MAINTENANCE","Solid foundations.<br>Dependable execution.","Construction, repairs and site infrastructure for industrial, institutional and public-sector environments.",
     ["Industrial buildings and ETP construction","RCC and bitumen roads; paver blocks","Storm-water drains and box culverts","Foundations, retaining and compound walls","HDPE, RCC and CI underground pipelines","Renovation, plumbing and finishing","Fencing and road markings"],
     "From new works to existing assets.","The company profile covers both construction and maintenance. The recorded scope ranges from industrial foundations and roads to building renovation and multi-year civil repair contracts.",
     ["Industrial premises and utilities","Institutional and municipal infrastructure","Residential colonies and existing buildings"],
     "LLP contracts listed in the profile include ONGC Hazira residential building renewal, ONGC Mehsana repair and maintenance, and ONGC Ahmedabad civil repair and renovation."),
    ("electrical.html","ELECTRICAL & INSTRUMENTATION","The systems behind<br>a working site.","Installation, testing and commissioning capabilities supported by electrical engineering leadership.",
     ["Transformer installation","HT/LT, control and instrumentation cabling","Cable laying and termination","Control desk and panel installation","Instrumentation piping","Earthing and lightning arrestors","Lighting, wiring, testing and commissioning"],
     "Technical knowledge, applied on site.","The company’s electrical and instrumentation capability sits alongside its civil work. The supplied equipment list includes electrical tool kits, crimping tools, an earth tester and HT/LT insulation testing equipment.",
     ["Industrial installations","Site and landscape lighting","Civil and electrical packages"],
     "Legacy work in the company profile includes civil and electrical works at Zeal Aqua and landscape lighting supply, installation and commissioning at Kevadia through VIN LED System."),
]
for filename,label,title,description,scope,subheading,copy,sectors,example in SERVICE_DETAILS:
    body = page_intro(label,title,description)
    body += '<section class="section wrap two-column"><div><h2>'+subheading+'</h2><p class="large-copy">'+copy+'</p><h3>Where this capability fits</h3><ul class="check-list">'+''.join('<li>'+x+'</li>' for x in sectors)+'</ul></div><aside class="fact-panel"><h3>Our scope</h3><ul class="check-list">'+''.join('<li>'+x+'</li>' for x in scope)+'</ul></aside></section>'
    body += '<section class="story-section"><div class="wrap two-column"><div><p class="eyebrow">EXPERIENCE IN THE PROFILE</p><h2>The work<br>behind the service.</h2></div><div><p class="large-copy">'+example+'</p>'+link('projects.html','Review project experience','text-link')+'</div></div></section>'
    body += '<section class="section wrap">'+heading("DELIVERY SUPPORT","People and resources<br>behind the scope.")+'<div class="three-column"><a class="simple-card" href="people.html"><h3>Experienced supervision</h3><p>Meet the people responsible for planning, site execution and horticulture.</p></a><a class="simple-card" href="capacity.html"><h3>Equipment capacity</h3><p>See the machinery, vehicles, tools and maintenance equipment listed in our profile.</p></a><a class="simple-card" href="safety.html"><h3>Site safety</h3><p>Our work-method planning and site-awareness approach.</p></a></div></section>'+callout()
    write_page(filename,label.title(),description+' Based in Surat, Gujarat.',body)

PROJECTS = [
    ("ongc-hazira","civil","LLP","ONGC Hazira","Residential building renewal","Replacement of old doors and windows and exterior painting at Hazira Phase-II Colony, Surat.","₹6.30 crore","6 February 2026","1 year","Ongoing in profile"),
    ("ongc-mehsana","civil","LLP","ONGC Mehsana","Building repair & maintenance","Residential and non-residential establishments of the ONGC, SRPF and CISF Mehsana asset.","₹2.77 crore","29 April 2026","3 years","Ongoing in profile"),
    ("ongc-ahmedabad","civil","LLP","ONGC Ahmedabad","Civil repair & renovation","Rate contract for major civil repair and renovation at offices and colonies.","₹1.93 crore","11 July 2026","3 years","Ongoing in profile"),
    ("earthspace","green","LLP","Gujarat JHM Hotels, Surat","Landscape maintenance support","Supply of manpower for landscape maintenance at Earthspace, Ichhapore.","₹36.39 lakh","1 October 2026","6 months","Ongoing in profile"),
    ("ongc-dahej","civil","LLP","ONGC Dahej C2-C3","Scrap yard hardening","Hardening of the scrap yard at the C2/C3 plant, Dahej.","₹73.61 lakh","28 November 2026","4 months","Ongoing in profile"),
    ("gail","green","Jay Ambey Enterprise","GAIL India, Hazira","Greenbelt maintenance","Annual maintenance contract for the greenbelt at the Hazira Compressor Station.","₹42.42 lakh","11 June 2024","3 years","Ongoing in profile"),
    ("kaps","green","Jay Ambey Enterprise","KAPS Plant Units 1 & 2","Lawns, hedges, trees & nursery","Maintenance of existing lawns, hedges, trees and horticulture nursery at the plant site.","₹1.98 crore","25 May 2026","2 years","Ongoing in profile"),
    ("ongc-vegetation","green","Tirupati Narayanay","ONGC Ahmedabad","Vegetation management","Grass and bush cutting at installations, well sites and approach roads.","₹6.40 crore","28 March 2025","3 years","Ongoing in profile"),
    ("vyara","green","Jay Ambey Enterprise","Vyara Nagarpalika","Public garden maintenance","Maintenance of Ram Talav and Jal Vatika gardens.","₹72 lakh","2016","3 years","Completed in profile"),
    ("zeal","civil","Jay Ambey Enterprise","Zeal Aqua Ltd.","RCC road & ETP construction","Civil execution for RCC road and effluent treatment plant construction.","₹2.71 crore","8 February 2017","6 months","Completed in profile"),
    ("ekta","electrical","Tirupati Enterprise (as listed)","VIN LED System","Ekta Nursery landscape lighting","Supply, installation and commissioning of landscape lighting at Kevadia.","₹14.26 lakh","2 July 2019","6 months","Completed in profile"),
    ("butterfly","electrical","Tirupati Enterprise (as listed)","VIN LED System","Butterfly Garden lighting","Supply, installation and commissioning of landscape lighting at Kevadia.","₹11.42 lakh","18 July 2022","6 months","Completed in profile"),
]
projects = page_intro("PROJECT EXPERIENCE","A record built<br>one site at a time.","Selected contracts across the LLP and its legacy firms, as recorded in the company profile.")
projects += '<section class="section wrap"><div class="filters" role="group" aria-label="Filter projects">'+''.join(f'<button data-filter="{key}" aria-pressed="{str(key=="all").lower()}">{name}</button>' for key,name in [('all','All work'),('green','Horticulture & landscaping'),('civil','Civil works'),('electrical','Electrical')])+'</div><p class="source-note">Status reflects the supplied profile, rather than a live project update. Values are rounded for presentation. The executing firm is shown for each record.</p><p id="filter-status" class="sr-only" role="status"></p><div class="project-grid">'
for id,category,entity,client,title,description,value,date,duration,status in PROJECTS:
    projects += f'''<article id="project-{id}" data-category="{category}" class="project-card"><div class="project-card-top"><span class="project-tag">{escape(entity)}</span><span>{status}</span></div><h2>{title}</h2><p>{description}</p><h3>{client}</h3><dl><div><dt>Contract value</dt><dd>{value}</dd></div><div><dt>Contract date</dt><dd>{date}</dd></div><div><dt>Stipulated term</dt><dd>{duration}</dd></div></dl></article>'''
projects += '</div><div class="media-note"><h2>See the work behind the record.</h2><p>Site photography, before-and-after comparisons and project videos will be added to this gallery as they become available.</p></div></section>'+callout()
write_page("projects.html","Projects & Contract Experience","Explore selected horticulture, landscaping, civil and electrical contracts across the LLP and its legacy firms.",projects)

PEOPLE = [
    ("NP","Nimisha Pratik Patel","Designated Partner","B.E. Electrical","22 years","Former proprietor of Jay Ambey Enterprise. Experience in project management, quality control, operations and government and institutional projects."),
    ("PP","Pratik Ishwarbhai Patel","Designated Partner","B.E. Electrical","23 years","Former proprietor of Tirupati Narayanay and previously a Construction Manager at Essar Projects India Ltd., with major industrial project experience."),
    ("KT","Kamal Tiwari","Horticulture Incharge","Diploma Electrical","22 years",""),
    ("BP","Bhautik Patel","Planner","HSC","10 years",""),
    ("HP","Hiren Patel","Supervisor","HSC","7 years",""),
    ("RP","Ravi Patil","Site Incharge","Diploma Civil","23 years",""),
    ("NM","Nitin Mandavi","Site Engineer","Diploma IT","10 years",""),
    ("VA","Vishal V Amin","Site Engineer","Diploma Civil","16 years",""),
    ("BP","Bhumin Patel","Horticulture Supervisor","B.Sc. Agriculture","4 years",""),
    ("IM","Ishwar Meda","Supervisor","HSC","10 years",""),
]
people = page_intro("OUR PEOPLE","Experience in the office.<br>Expertise on the ground.","Meet the partners and the people supporting planning, supervision and execution.")
people += '<section class="section wrap"><p class="source-note">Roles, qualifications and experience are drawn from the supplied company profile. Team portraits will be added in the next content update.</p><div class="people-grid">'
for i,(initials,name,role,qualification,experience,bio) in enumerate(PEOPLE):
    people += f'''<article class="person {'partner' if i<2 else ''}"><div class="portrait" aria-label="Portrait of {name} to be added"><span>{initials}</span><small>PORTRAIT TO FOLLOW</small></div><div class="person-copy"><p class="role">{role}</p><h2>{name}</h2><p>{qualification}</p><p class="experience">{experience} of experience listed</p>{f'<p>{bio}</p>' if bio else ''}</div></article>'''
people += '</div></section>'+callout()
write_page("people.html","People & Leadership","Meet the designated partners, horticulture team, planners, supervisors and site engineers listed in the company profile.",people)

EQUIPMENT = {
    "Horticulture & garden maintenance":[("Brush cutter machines","25"),("Lawn mowers, petrol / electric","10"),("Sprinklers with stands","50"),("Petrol-operated wood cutters","3"),("Garden tools, cutters and trimmers","Various")],
    "Vehicles & site support":[("Tractors with trolley and 4,000 L tanker","3"),("Water tankers","3"),("JCB","1"),("Pickup","1"),("Wheelbarrows","5")],
    "Civil execution":[("Concrete mixers with hopper","3"),("Shuttering ply plates","1,000"),("Steel adjustable props","500"),("Chavi & beam bottoms","800"),("Concrete vibrators","7"),("Trimix machine & channel vibrator","1"),("Breaker / drill / grinding / cutting tools","6")],
    "Electrical & allied tools":[("Welding machines","2"),("Crimping tools","2"),("Earth tester, HT/LT megger and clamp meter","1 listed set"),("Electrical tool kits","Various")],
}
capacity = page_intro("EXECUTION CAPACITY","Equipped for<br>the work ahead.","An equipment base spanning garden care, civil execution, site logistics and electrical installation.")
capacity += '<section class="section wrap equipment-grid">'
for group,items in EQUIPMENT.items():
    capacity += '<article class="equipment-panel"><h2>'+group+'</h2><dl>'+''.join('<div><dt>'+name+'</dt><dd>'+count+'</dd></div>' for name,count in items)+'</dl></article>'
capacity += '</section><section class="story-section"><div class="wrap two-column"><div><p class="eyebrow">CAPACITY WITH CONTEXT</p><h2>Tools need<br>the right team.</h2></div><div><p class="large-copy">Planning, supervision and site experience connect equipment to execution.</p><p>Quantities above reproduce the company profile’s equipment list. Project-specific deployment and availability can be discussed directly with the team.</p>'+link('people.html','Meet our people','text-link')+'</div></div></section>'+callout()
write_page("capacity.html","Equipment & Execution Capacity","Review horticulture equipment, vehicles, civil machinery and electrical tools listed by Jay Harsiddhimata Infrastructure LLP.",capacity)

safety = page_intro("SAFETY & QUALITY","Responsible work<br>starts before work does.","A site-conscious approach to methods, hazards, resources and project delivery.")
safety += '<section class="section wrap two-column"><div><h2>Plan the work.<br>Understand the site.</h2><p class="large-copy">The company profile places safety at the centre of contract execution.</p><p>Before each contract, the firm describes preparing Safe Work Method Statements and Job Safety Analysis, with regular toolbox meetings to build awareness of site conditions and hazards.</p></div><div class="assurance-list"><article><h3>Safe Work Method Statements</h3><p>Set out work methods and the measures required for safe execution.</p></article><article><h3>Job Safety Analysis</h3><p>Identify task-related hazards and the controls to address them.</p></article><article><h3>Toolbox meetings</h3><p>Keep site conditions, work methods and hazards part of the daily conversation.</p></article></div></section>'
safety += '<section class="story-section"><div class="wrap">'+heading("QUALITY IN DELIVERY","Clear scope.<br>Consistent follow-through.")+'<div class="three-column"><article><h3>Technical oversight</h3><p>Leadership with engineering and industrial construction experience.</p></article><article><h3>Project coordination</h3><p>An emphasis on quality, budget control and timely completion.</p></article><article><h3>Long-term relationships</h3><p>Transparency, mutual trust and a partnership approach to repeat work.</p></article></div></div></section>'+callout()
write_page("safety.html","Safety & Quality","Read the company’s approach to safe work methods, job safety analysis, toolbox meetings and quality-focused project delivery.",safety)

credentials = page_intro("COMPANY INFORMATION","The details<br>behind the name.","A clear view of the entity, the legacy registration record and the available company profile.")
credentials += f'''<section class="section wrap two-column"><article class="fact-panel"><h2>LLP particulars</h2><dl><dt>Legal name</dt><dd>{COMPANY}</dd><dt>Incorporation</dt><dd>July 2025</dd><dt>GSTIN</dt><dd>24AAVFJ8750D1Z1</dd><dt>Registered office</dt><dd>{ADDRESS}</dd></dl></article><article><p class="eyebrow">LEGACY REGISTRATION RECORD</p><h2>Experience carried<br>with clear attribution.</h2><p>The supplied profile lists “B” Class registrations for <strong>Jay Ambey Enterprise</strong> with the Government of Gujarat, KRIBHCO, NTPC and ESSAR.</p><p>These records belong to the named legacy firm. Current certificates and eligibility for a specific procurement should be confirmed directly with the company.</p><h3>Documents for review</h3><p>The company profile includes the business background, service scope, selected contracts, staff details and an equipment inventory.</p>{link('assets/company-profile.pdf','Download company profile','button primary')}</article></section>'''
credentials += '<section class="story-section"><div class="wrap two-column"><div><p class="eyebrow">PROCUREMENT ENQUIRIES</p><h2>Need supporting<br>documents?</h2></div><div><p class="large-copy">Contact the team with the tender or vendor-registration requirements.</p><p>The team can confirm the applicable entity, current records and supporting documents needed for your review.</p>'+link('mailto:'+EMAIL,'Email your requirements','text-link')+'</div></div></section>'+callout()
write_page("credentials.html","Company Credentials & Profile","Review company particulars, the legacy registration record and the downloadable profile of Jay Harsiddhimata Infrastructure LLP.",credentials)


if SITE_URL:
    urls = [SITE_URL + "/" + p.name for p in sorted(ROOT.glob("*.html"))]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join("  <url><loc>" + escape(url) + "</loc></url>\n" for url in urls)
        + "</urlset>\n"
    )
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: " + SITE_URL + "/sitemap.xml\n")
else:
    (ROOT / "sitemap.xml").unlink(missing_ok=True)
    (ROOT / "robots.txt").write_text("User-agent: *\nDisallow: /\n")
print("Built", len(list(ROOT.glob("*.html"))), "pages.")
