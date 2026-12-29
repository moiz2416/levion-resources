from pathlib import Path
from html import escape as e
D=Path(__file__).resolve().parent.parent
S=[]
def add(slug,title,summary,intro,fit,benefit,work,tools,offers):
 S.append((slug,title,summary,intro,fit,benefit,work,tools,offers))
add('business-development','Business Development & Sales','Find the right accounts, start conversations and build a qualified B2B pipeline.',
'Give your sales team a dedicated business development professional. We research markets, reach decision-makers and manage follow-up in your CRM, all the way to a qualified handoff.',
'B2B companies entering a market, sales leaders with an underdeveloped territory and account managers who need more time with buyers.',
'Your reps can start each conversation knowing why the account fits, who is involved and what the buyer has already asked for.',
'We review your best customers and agree on what makes an opportunity worth pursuing.|We test a segment with a short account list and messaging you approve. Your team decides when to join the conversation.|We review replies, meeting quality and pipeline movement together, then refine the audience, message and follow-up timing.',
'HubSpot, Salesforce, LinkedIn Sales Navigator, Pipedrive, Close',[
('Strategy & market entry','We build and execute a go-to-market plan for expansion. We define your ideal customer profile, segment the market and prioritize target accounts by fit, timing and buying process.'),
('Research & competitive intelligence','We investigate industries, companies, projects and competitors. A new facility, contract award or change in supplier can give your team a specific reason to reach out.'),
('B2B prospecting & outreach','We identify decision-makers, research contact details and combine personalized cold emails, LinkedIn relationship building and phone calls to generate leads.'),
('Qualification & appointment setting','We ask about need, timing and the purchasing process. We book meetings, share notes and agree on a next step for prospects who need more time.'),
('Account planning & growth','For account-based marketing, we map stakeholders and plan relevant content by role. Account business plans track existing relationships, follow-ups and opportunities to expand.'),
('Tenders & proposals','We monitor procurement portals for tenders and RFPs, flag deadlines and eligibility criteria, and help prepare proposal documents and sales presentations.'),
('Pipeline management & reporting','We maintain CRM records, assign next actions and report on campaign performance. We use conversion by segment and feedback from sales to improve the next round.')])
add('technology-crm-ai','CRM & AI Automation','Connect your systems and automate recurring tasks, from lead routing to reporting.',
'When a new inquiry arrives, your team should know who owns it and what happens next. We configure your CRM and connect the tools around it so routine work moves forward.',
'Sales, marketing and service teams copying information between systems or working around a CRM that no longer fits.',
'Fewer duplicate updates, clearer ownership and reports your managers can use without assembling spreadsheets by hand.',
'We trace one real workflow and identify repeated steps, exceptions and decisions that need approval.|We configure and test the changes with sample records, including missing fields and duplicate entries.|We document the workflow, walk users through it and review failures and changes with your team.',
'CRM systems: Salesforce, HubSpot, GoHighLevel, Zoho CRM, Pipedrive, Close, Microsoft Dynamics 365|Automation: n8n, Make, Zapier, Power Automate|AI and integrations: OpenAI, Claude, Google Gemini, Composio, custom APIs',[
('CRM setup & administration','We implement and customize pipelines, permissions, fields and views. We map and clean records for migration, check totals and maintain data quality after launch.'),
('Lead & customer workflows','We route leads, automate email sequences and trigger sales tasks or marketing follow-ups. Customer support requests can be categorized and assigned by topic.'),
('AI agents & assistants','Custom assistants can research target accounts, summarize documents, extract information and draft replies. We agree on where a person must review the output.'),
('Integrations & reporting','We connect business applications through APIs, automate recurring reports and build dashboards that show activity, conversion and unresolved work.')])
add('administrative-support','Virtual Assistance & Administrative Support','Keep inboxes, schedules, documents and deadlines organized with a dedicated assistant.',
'A dedicated virtual assistant takes responsibility for the small commitments that fill your day, from sorting messages to checking that meeting decisions turn into action.',
'Executives, business owners and teams whose calendars and administrative workload leave too little time for clients and decisions.',
'You get protected time for priority work and a clear record of what has been handled, what is due and what needs your input.',
'We review your calendar, recurring tasks and communication preferences.|We agree on what your assistant can handle directly and what needs sign-off.|A regular summary highlights upcoming deadlines, pending approvals and tasks the assistant has closed.',
'Microsoft 365, Google Workspace, Teams, Asana',[
('Executive assistance','We organize inboxes, draft replies, book appointments and coordinate travel and events around your availability and preferences.'),
('Meetings & projects','We prepare agendas, coordinate attendees and take minutes. We track project tasks, deadlines and owners and follow up on open items.'),
('Documents & research','We organize shared files, enter data, maintain databases and turn online research into concise reports and presentations.'),
('Back-office support','We prepare quotations and proposal materials, process orders, check required documents and keep internal teams updated on outstanding items.')])
add('customer-support','Customer Support & Customer Care','Give customers a consistent response across phone, email and live chat.',
'We handle everyday customer conversations in your voice. Your team can focus on the business while we answer questions, track open tickets and bring specialists in when needed.',
'Service businesses, product teams and e-commerce stores that need extra capacity or support across time zones.',
'Customers have a clear point of contact and your specialists receive a record of the issue and the steps already tried.',
'We agree on weekday hours, time zones and any extended, after-hours or weekend coverage.|We learn your products, practice common scenarios and confirm escalation and refund limits.|We review ticket quality and recurring issues with you, then update reply guidance and help articles.',
'Zendesk, Freshdesk, Intercom, Gorgias, HubSpot Service Hub, Help Scout',[
('Multichannel help desk','We handle inbound inquiries and outbound calls, manage email and live chat, prioritize tickets and follow each case through resolution.'),
('Onboarding & product help','We guide customers through setup, explain products and services and work through basic technical issues using approved troubleshooting steps.'),
('E-commerce & order care','We check order status, track shipments, coordinate changes and guide customers through your returns and exchange policies.'),
('Complaints & retention','We document complaints, escalate sensitive decisions and follow up on satisfaction. We flag customers at risk of leaving so your team can act.')])
add('creative-marketing','Digital Marketing & Creative Services','Support outreach with useful content, focused campaigns and clear sales materials.',
'We turn questions from your prospects into marketing your sales team can use, from a LinkedIn post that opens a conversation to a presentation for the next meeting.',
'B2B teams with sales expertise but limited time to write, design and run campaigns consistently.',
'Your sales team has relevant material to share at each stage and a clearer view of which campaigns lead to qualified inquiries.',
'We choose a buyer segment and collect common questions from your team.|We prepare a content calendar and submit copy and visuals for approval before publication.|We compare engagement with actual inquiries and sales feedback, then adjust the next campaign.',
'LinkedIn, Canva, HubSpot, Google Analytics, Google Ads',[
('B2B content & social media','We write posts, articles and website copy, manage LinkedIn company pages and coordinate publishing across your selected social channels.'),
('Creative & sales materials','We design campaign graphics, capability sheets, marketing collateral and presentations tailored to the audience and the sales conversation.'),
('Campaigns & landing pages','We support email marketing and paid advertising campaigns, help design websites and landing pages, and improve page structure and copy for search engines.'),
('Performance reporting','We review marketing analytics, track lead sources and report on clicks, inquiries and opportunities so you can decide what to repeat.')])
add('finance-accounting','Finance, Accounting & Bookkeeping','Keep invoices, reconciliations and month-end records ready for review.',
'We support day-to-day finance operations, keeping records current and preparing the schedules your finance lead or accountant needs to close the month.',
'Owners and finance teams who need regular bookkeeping capacity or extra help preparing for a reporting deadline.',
'Your reviewers can focus on exceptions and decisions, with the supporting records organized and outstanding items identified.',
'We agree on your chart of accounts, access limits, approval thresholds and close calendar.|We process routine items and raise discrepancies with the designated reviewer.|We deliver reconciliations, supporting documents and an open-items list for sign-off. Regulated work and tax advice remain with appropriately qualified professionals.',
'QuickBooks, Xero, Sage, Zoho Books, Microsoft Excel',[
('Bookkeeping & reconciliation','We record daily transactions, organize receipts, track expenses and reconcile bank statements against the ledger, flagging unmatched items.'),
('Payables & receivables','We organize supplier bills, prepare customer invoices, update payment records and maintain aging reports for collection and payment decisions.'),
('Payroll & month-end support','We compile approved payroll inputs, check for missing records and prepare month-end schedules and draft financial reports for review.'),
('Budgets & tax documentation','We help maintain budgets, compare actual expenses with planned costs and compile records and supporting schedules for your tax preparer.')])
icons=['M4 36V24h6v12z M17 36V18h6v18z M30 36V13h6v23z|M3 17L14 9l6 3L34 2m-8 0h8v7','M3 4h12v10H3z M25 26h12v10H25z M15 9h15v10M25 31H9V21|M25 14l5 5 5-5M4 26l5-5 5 5','M9 7H4v30h28V7h-5 M12 4h12v7H12z M11 28h7|M11 19l4 4L26 15 M26 28h10m-5-5v10','M4 25v-6a16 16 0 0 1 32 0v7M4 19h6v11H6q-2 0-2-2z M36 19h-6v11h4q2 0 2-2z|M34 31q0 6-12 6h-4','M3 15h11L32 5v25L14 21H3z M14 15v6 M7 21l4 14h7l-4-14|M36 13q4 5 0 9','M5 3h29v34H5zM11 9h17v6H11z M11 22h2m5 0h2m-9 7h2m5 0h2|M27 22v7m-3-3.5h6']
def icon(i):
 a,b=icons[i].split('|')
 return f'<svg viewBox="0 0 40 40" aria-hidden="true"><path d="{a}"/><path stroke="#0caf89" d="{b}"/></svg>'
def label(t):return f'<div class="tag">{t}</div>'
def button(t,url='contact.html'):return f'<a class="btn" href="{url}">{t}</a>'
def blocks(items):return ''.join(f'<article><h3>{e(a)}</h3><p>{e(b)}</p></article>' for a,b in items)
def pic(n):return f'<div class="photo"><img src="assets/{n}.webp" alt=""></div>'
def page(path,title,desc,body,cta='Talk to us',link='contact.html'):
 root='../' if '/' in path else ''
 def nav(url,t):return '<a href="'+url+'.html"'+(' aria-current="page"' if path==url else '')+'>'+t+'</a>'
 def brand(mode):return f'<a class="brand" href="index.html"><img src="assets/Levion_Logo_{mode}.webp" alt="Levion Resources home"></a>'
 links=''.join(nav('services/'+s[0],e(s[1])) for s in S)
 foot=f'''<aside><div class="wrap row"><h2>Where could your team use support?</h2>{button(cta,link)}</div></aside>''' if path!='contact' else ''
 html=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | Levion Resources</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)} | Levion Resources"><meta property="og:description" content="{e(desc)}">
<link rel="icon" href="favicon.png"><link rel="preload" as="font" href="assets/archivo-latin.woff2" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css"><script defer src="assets/site.js"></script></head>
<body><a class="skip" href="#main">Skip to content</a>
<header><div class="wrap row">{brand('Light')}
<nav id="nav" aria-label="Main">{nav('index','Home')}{nav('about','About Us')}
<div class="drop"><button id="toggle" aria-expanded="false" aria-controls="choices" class="{'active' if path.startswith('services') else ''}">Services <i></i></button>
<div id="choices" hidden>{links}{nav('services','View all services')}</div></div>
{nav('why-levion','Why Levion')}</nav>
{button('Contact Us')}<button id="menu" aria-label="Toggle navigation" aria-expanded="false" aria-controls="nav"><b></b><b></b><b></b></button></div></header>
<main id="main">{body}</main>{foot}
<footer><div class="wrap"><div class="columns"><div>{brand('Dark')}<p>Based in Pakistan.<br>Serving businesses worldwide.</p></div>
<div><h3>Company</h3>{nav('about','About Us')}{nav('why-levion','Why Levion')}{nav('contact','Contact Us')}</div>
<div><h3>Services</h3>{links}</div><div><h3>Get in touch</h3>{contact}</div></div>
<div class="copyright">© 2026 Levion Resources</div></div></footer></body></html>'''
 if root:
  for tag in ['href="','src="']:
   import re
   html=re.sub(tag+'(?!#|tel:|mailto:)',tag+root,html)
 out=D/(path+'.html');out.parent.mkdir(exist_ok=True,parents=True);out.write_text(html)
contact='<a href="mailto:info@levionresources.com">info@levionresources.com</a><a href="tel:+923365655066">+92 336 5655066</a>'
def grid(home=False):
 return '<section id="services" class="wrap section">'+('<h2>Our services</h2>' if home else '')+'<div class="grid">'+''.join(f'<a href="services/{s[0]}.html">{icon(i)}<h3>{e(s[1])}</h3><p>{s[2]}</p><span>Learn more</span></a>' for i,s in enumerate(S))+'</div></section>'
process='<section class="wrap section process">'+label('Getting started')+'<h2>How we work together</h2><div class="steps">'+blocks([('Understand your needs','We look at the work taking up your time and agree on what a good result looks like.'),('Define the role','We set responsibilities, hours and deliverables, then select a professional with the right experience.'),('Join your workflow','We learn your systems, review examples and confirm who approves work and handles exceptions.'),('Review and improve','We share progress, discuss what needs attention and adapt the work as your priorities change.')])+'</div></section>'
def split(tag,title,copy,img,url,action):
 return f'<section class="wrap split">{pic(img)}<div>{label(tag)}<h2>{title}</h2><p>{copy}</p>{button(action,url)}</div></section>'
sales=split('Business development &amp; sales','From a target account to a first meeting','Entering a new market? We map potential customers, identify the people who influence purchases and reach out with a reason to talk. When a prospect is ready, your sales rep gets the meeting, conversation history and next step in your CRM.','sales','services/business-development.html','Explore Business Development')
hero=f'''<section class="wrap hero"><div>{label('Levion Resources')}<h1>Extend your team.<br><em>Grow your business.</em></h1>
<p>Dedicated remote professionals who work alongside your team to build your B2B sales pipeline and manage day-to-day operations.</p>
<div class="actions">{button('Book a Consultation')}<a class="btn outline" href="#services">Explore Services</a></div></div>
<div class="visual">{pic('team')}<svg viewBox="0 0 250 140" aria-hidden="true"><path fill="#10bc91" d="M250 0L209 89L78 136C40 149 5 135 10 113Q13 95 53 81Z"/></svg></div></section>'''
page('index','B2B Business Development & Outsourcing','Extend your sales team with dedicated remote professionals in Pakistan. Get B2B prospecting, CRM automation and operational support from Levion Resources.',hero+grid(True)+sales+process)
def intro(tag,title,desc):return f'<section class="wrap intro">{label(tag)}<h1>{title}</h1><p>{desc}</p></section>'
page('services','Outsourcing Services','Explore dedicated business development, automation, administration, customer care, marketing and bookkeeping support.',intro('Services','Where we can help','Start with a dedicated sales professional or choose support for a specific part of your operations.')+grid()+process)
for i,(slug,title,summary,lead,fit,benefit,work,tools,offers) in enumerate(S):
 url='contact.html?service='+slug
 body=f'''<div class="wrap servicehead"><div>{label('<a href="services.html">Services</a>')}<h1>{e(title)}</h1><p>{lead}</p>{button('Discuss your requirements',url)}</div>{pic(['sales','team','meeting','sales','meeting','team'][i])}</div>
<section class="wrap columns2"><div><h2>What we offer</h2></div><div>{blocks(offers)}</div></section>
<section class="wrap pair">{blocks([('Who it suits',fit),('What changes for your team',benefit)])}</section>
<section class="wrap columns2"><h2>How we work</h2><div>{blocks(list(zip(['Plan','Put it into practice','Review'],work.split('|'))))}<article><h3>Tools we can work with</h3>{''.join('<p>'+t+'</p>' for t in tools.split('|'))}</article></div></section>'''
 page('services/'+slug,title,summary,body,'Discuss this service',url)
page('about','About Us','Meet Levion Resources, a Pakistan-based outsourcing company supporting international B2B sales and operations.',intro('About us','Levion Resources','We are a Pakistan-based outsourcing company supporting businesses in North America, the UK, Europe and the Middle East. Our primary focus is B2B business development and sales.')+split('Our approach','A dedicated colleague for the work that needs continuity','A prospect might ask you to call back in three months. A quote might need input from several departments. We keep track of those commitments inside your systems, so the person picking up the next conversation has the full picture.','meeting','why-levion.html','Why Levion')+process)
page('why-levion','Why Levion','See how Levion integrates dedicated remote professionals into your existing team, from working hours to approvals and progress reports.',intro('Why Levion','More capacity, with clear ownership','Extend your team without managing a new in-house position. You set priorities and keep control of decisions. We take responsibility for the agreed work.')+'''<section class="wrap pair">'''+blocks([('A consistent point of contact','A dedicated professional learns your customers, terminology and preferences. You can give feedback directly to the person doing the work.'),('Work you can see','Call notes, tasks and files stay in the systems your team already checks. Reports highlight decisions and next steps alongside activity.'),('Hours that fit your customers','We agree on overlap with your business day, including when to make sales calls or hand off an unresolved customer issue.'),('Room to change the scope','Start with one territory or a recurring task. As demand changes, we review hours, responsibilities and approval limits together.')])+'</section>'+sales)
page('contact','Contact Us','Tell Levion Resources what your team needs. Discuss dedicated remote support, hours and scope with us.',f'''<section class="wrap inquiry"><div>{label('Contact us')}<h1>Let’s talk about your team.</h1><p>Tell us what you’d like to hand over, the hours you need covered and the tools you use.</p>{contact}<p>Pakistan · Serving businesses internationally</p></div>
<form name="consultation" method="post" action="thanks.html" data-netlify="true" netlify-honeypot="website">
<input type="hidden" name="form-name" value="consultation"><label hidden>Leave empty<input name="website"></label>
<label>Name<input name="name" autocomplete="name" required maxlength="90" pattern=".*\\S.*"></label>
<label>Business email<input name="email" autocomplete="email" type="email" required maxlength="160"></label>
<label>Company<input name="company" autocomplete="organization" required maxlength="100" pattern=".*\\S.*"></label>
<label>Service of interest<select name="service" required><option value="">Select a service</option>{''.join(f'<option id="{s[0]}">{e(s[1])}</option>' for s in S)}<option>Help me choose</option></select></label>
<label>Requirements<textarea rows="5" name="requirements" required maxlength="1000"></textarea></label>
<p id="notice">Send your inquiry to info@levionresources.com. Please leave out confidential details.</p>
<button class="btn" id="submit" disabled>Send inquiry</button><noscript>Please email us directly using the address on this page.</noscript>
<div id="draft" hidden role="status">Your draft is ready. Finish sending in your email app, or copy the details below and email info@levionresources.com.<textarea readonly aria-label="Email draft" rows="7"></textarea></div></form></section>''')
page('thanks','Inquiry Received','Thank you for contacting Levion Resources.',intro('Contact us','Thank you for getting in touch.','We’ve received your inquiry. We’ll follow up at the email address you provided.')+'<div class="wrap section">'+button('Back to home','index.html')+'</div>')
