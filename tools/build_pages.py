#!/usr/bin/env python3
"""Builds the service and location landing pages for marketstudio.ca.

Run from the repo root:  python3 tools/build_pages.py
Each page is written to /<slug>/index.html so it gets a clean URL on GitHub Pages.
Edit the PAGES list below, then re-run. sitemap.xml is rebuilt too.
"""
import html, json, os, datetime

SITE = "https://www.marketstudio.ca"
TODAY = datetime.date.today().isoformat()

# Demo visuals for the virtual product photography page (assets/samples/).
# These are Market Studio sample images, not client work. To show a before/after
# pair, add the plain phone photo as assets/samples/<key>-before-{480,880}.webp and
# set before=True: the card becomes a drag-to-compare slider automatically.
SAMPLES = [
  dict(key="necklace", cat="Jewellery", name="Gold pendant necklace on travertine",
       alt="Fine gold chain necklace with a small heart pendant on a sunlit travertine surface", clip=True),
  dict(key="serum", cat="Skincare", name="Facial serum on green stone",
       alt="Frosted glass serum bottle with a dropper on a green stone counter in soft window light", clip=True),
  dict(key="jam", cat="Food", name="Strawberry jam, breakfast scene",
       alt="Jar of homemade strawberry jam on a linen cloth with fresh strawberries and toast", clip=True),
  dict(key="armchair", cat="Furniture", name="Lounge chair, styled living room",
       alt="Oak frame lounge chair with cream boucle cushions in a bright, minimal living room", clip=True),
  dict(key="ice-cream", cat="Frozen dessert", name="Pistachio ice cream on mint",
       alt="Kraft tub of pistachio ice cream with a scoop in a bowl and pistachios on a mint backdrop", clip=False),
]

# Demo work for the AI creative production page (assets/creative/).
# Made by Market Studio to show the kind of work on a plan; not client work.
CREATIVE_REELS = [
  dict(key="brand-reel", cat="Brand reel · 15 s", name="Nine scenes, one short reel",
       desc="Lifestyle and product clips cut to music, with short labels and a Market Studio end card. Made for Reels and Stories. Turn the sound on for the music."),
  dict(key="motion-graphics", cat="Motion graphics · 10 s", name="Animated explainer",
       desc="Kinetic type and simple shapes in brand colours, for intros, explainers and end cards."),
]
CREATIVE_LIFESTYLE = [
  dict(key="coffee", cat="Café", name="Morning coffee by the window",
       label="Demo ad video for a fictional café brand: a woman sips coffee at a sunny window table with a croissant"),
  dict(key="runner", cat="Activewear", name="Sunrise run on the waterfront",
       label="Demo ad video for a fictional activewear brand: a man runs along a waterfront boardwalk at sunrise"),
  dict(key="burger", cat="Restaurant", name="Signature burger, served hot",
       label="Demo ad video for a fictional burger restaurant: a burger, fries and a cola on a wooden board in a busy dining room"),
  dict(key="salon", cat="Hair salon", name="The reveal at the mirror",
       label="Demo ad video for a fictional hair salon: a client smiles at her new waves in a round mirror"),
]
CREATIVE_VARIANTS = [
  dict(key="serum-ad-1x1", size="1:1 · Feed", w=720, h=720, hook="Your evening ritual, simplified.",
       alt="Square ad for a fictional facial serum called nourish: the bottle on green stone with the line Your evening ritual, simplified."),
  dict(key="serum-ad-4x5", size="4:5 · Feed", w=720, h=900, hook="One drop is all it takes.",
       alt="Portrait ad for the same serum with a sage green header reading One drop is all it takes."),
  dict(key="serum-ad-4x5-b", size="4:5 · Feed, new look", w=720, h=900, hook="Meet nourish.",
       alt="Portrait ad for the same serum on a deep green background with the bottle in an arched frame and the line Meet nourish."),
  dict(key="serum-ad-9x16", size="9:16 · Stories and Reels", w=720, h=1280, hook="Light as water.",
       alt="Full-screen story ad for the same serum with the line Light as water and a Shop nourish button."),
]

def INCLUDED_PROV(where):
    return [
      ("AI integration and automation", "We find where AI saves your team the most time and build it into the software and workflows you already use."),
      ("AI strategy and training", "A practical AI roadmap for your business, hands-on training for your team and ongoing support."),
      ("End-to-end marketing", f"Strategy, brand, content, ads, SEO, AI search, social and email, aimed at the {where} you serve."),
      ("AI creative and product photography", "Videos, reels, ad variations and product images produced with AI and art-directed by people."),
      ("AI agents and chatbots", "Receptionists, voice agents and chatbots that answer customers, book appointments and follow up on every lead."),
      ("Process automation", "Invoices, documents, data entry and reporting handled automatically, with your team checking what matters."),
    ]

FOCUS_FAQ = ("What does Market Studio do?", "Three things, with equal focus: we integrate AI and automation into businesses in any industry, we run marketing end to end, and we build AI agents, bots and automations for any task. People set the strategy and review everything.")
PRICING_FAQ = ("How is pricing set?", "Each engagement starts with a free consultation. We then send a written plan with the scope and fees before anything starts.")


PAGES = [
  dict(
    slug="calgary-digital-marketing-agency",
    parent="end-to-end-marketing",
    nav="Marketing in Calgary",
    title="Marketing Agency in Calgary, AB | Market Studio",
    desc="Looking for marketing in Calgary? Market Studio is a local Calgary marketing agency on 16 Ave NW: Google and Meta ads, local SEO, social media, websites and AI automation.",
    eyebrow="Calgary, Alberta",
    h1="Marketing agency in Calgary",
    lede="Market Studio is a Calgary marketing agency on 16 Ave NW. We plan and run digital marketing for local businesses: ads, SEO, social media, websites and automation, with one team and one monthly report.",
    local_h2="Local marketing for Calgary businesses",
    local_paras=[
      "Calgary customers search, scroll and ask AI tools before they call. We make sure your business shows up in each of those places: in the Google Maps results, in search, on Instagram and Facebook, and in the answers AI tools give.",
      "Because we are based in Calgary, we know the city's neighbourhoods and the towns around it. We can target ads by community or postal code, write pages for the areas you serve, and meet you in person when it helps.",
    ],
    areas=["Calgary NW", "Calgary NE", "Calgary SW", "Calgary SE", "Downtown and the Beltline", "Airdrie", "Cochrane", "Chestermere", "Okotoks", "Strathmore", "High River", "Canmore"],
    service_type="Digital marketing",
    area="Calgary",
    form="Not sure yet",
    included=[
      ("Google Ads and Meta Ads", "Search, Facebook and Instagram campaigns aimed at people in Calgary and the areas you serve."),
      ("Local SEO", "Pages, Google Business Profile and listings set up to show for Calgary searches and on Google Maps."),
      ("Social media", "A steady posting plan, Reels and community replies for your Instagram and Facebook."),
      ("Websites and landing pages", "Fast pages that explain what you do and make it easy to call, book or request a quote."),
      ("AI search", "Making your business easy for ChatGPT, Gemini and Google's AI Overviews to describe and recommend."),
      ("Tracking and reporting", "Calls, forms and bookings tracked by channel, with a plain monthly report."),
    ],
    h2_fit="Who we work with in Calgary",
    fit=["Trades and home services across the city and nearby towns such as Airdrie, Cochrane, Chestermere and Okotoks",
         "Clinics, studios, salons and wellness businesses",
         "Restaurants, cafes and local retailers",
         "Professional services such as accountants, realtors and consultants",
         "New businesses getting ready to launch"],
    faqs=[
      ("Is Market Studio a local marketing agency in Calgary?", "Yes. Our office is in Calgary and we work with Calgary businesses every day, in person or online."),
      ("Where is your Calgary office?", "Our office is at Suite 207 - 918 16 Ave NW, Calgary, AB T2M 0K3. We meet in person in Calgary or online, whichever suits you."),
      ("Do you only work with Calgary businesses?", "No. Calgary is our home base, and we work with businesses across Alberta and the rest of Canada."),
      ("How much does a Calgary marketing agency cost?", "It depends on the channels and ad budget. After a free audit we send a written plan with the scope and monthly fee before anything starts."),
      ("Can you work with our existing website or ad accounts?", "Yes. We review what you already have first and keep whatever is working."),
    ],
    related=["meta-ads-agency", "google-ads-agency", "seo-calgary", "web-design-calgary"],
  ),
  dict(
    slug="meta-ads-agency",
    parent="end-to-end-marketing",
    nav="Meta Ads",
    title="Meta Ads Agency Calgary & Canada | Facebook & Instagram Ads",
    desc="Facebook and Instagram ads management for Canadian businesses. Market Studio plans, builds, tracks and tunes Meta Ads campaigns from our Calgary office.",
    eyebrow="Paid advertising",
    h1="Meta Ads agency for Facebook and Instagram",
    lede="We run Facebook and Instagram ads for businesses in Calgary and across Canada. Clear targeting, creative made for each placement, and tracking that shows what each lead cost.",
    service_type="Meta Ads management",
    area="Canada",
    form="Paid Advertising",
    included=[
      ("Account and pixel setup", "Business Manager, Meta Pixel and Conversions API set up so results are measured properly."),
      ("Audience planning", "Local radius, interest and lookalike audiences built around your best customers."),
      ("Ad creative", "Static ads, carousels and short Reels made for Feed, Stories and Reels placements."),
      ("Lead forms and landing pages", "Instant forms or landing pages, connected to your inbox or CRM."),
      ("Testing and optimization", "Ongoing tests of offers, creative and audiences, with budget moved to what works."),
      ("Monthly reporting", "Spend, leads, cost per lead and what we are changing next."),
    ],
    h2_fit="A good fit if you",
    fit=["Want more leads, bookings or sales from Facebook and Instagram",
         "Have tried boosting posts and want a proper campaign structure",
         "Need ads and organic social to share one plan",
         "Want to know exactly what each lead costs"],
    faqs=[
      ("What is the difference between boosting a post and running Meta Ads?", "Boosting promotes one post with limited options. Ads Manager campaigns give you full control over the goal, audience, placements, creative tests and tracking."),
      ("How much should we spend on Meta Ads?", "It depends on your market and goal. We suggest a starting budget in your plan and adjust it once we see real cost per lead."),
      ("Do you make the ad creative?", "Yes. Our team designs the images and edits the short videos, or works with footage and photos you already have."),
      ("Can you run Meta Ads outside Alberta?", "Yes. We run campaigns for businesses anywhere in Canada, targeted to the cities and regions you serve."),
    ],
    related=["google-ads-agency", "social-media-marketing", "calgary-digital-marketing-agency", "ai-automation-agency"],
  ),
  dict(
    slug="google-ads-agency",
    parent="end-to-end-marketing",
    nav="Google Ads",
    title="Google Ads Agency in Calgary & Canada | PPC Management",
    desc="Google Ads and YouTube Ads management for Canadian businesses. Search, Performance Max and local campaigns with call and form tracking, run from Calgary.",
    eyebrow="Paid advertising",
    h1="Google Ads management in Calgary and across Canada",
    lede="We set up and run Google Ads for businesses that want calls and quote requests from people already searching for them. Every campaign is tracked from click to lead.",
    service_type="Google Ads management",
    area="Canada",
    form="Paid Advertising",
    included=[
      ("Keyword research", "The searches your customers type, plus the ones to exclude so budget is not wasted."),
      ("Search and local campaigns", "Search, call and Performance Max campaigns aimed at the areas you serve."),
      ("YouTube Ads", "Short video ads to reach people in your area before they start searching."),
      ("Ad copy and extensions", "Clear ads with call, location and sitelink assets."),
      ("Conversion tracking", "Calls, forms and bookings tracked in Google Ads and Google Analytics 4."),
      ("Ongoing management", "Search term reviews, bid and budget changes, and a monthly report."),
    ],
    h2_fit="A good fit if you",
    fit=["Sell a service people search for, such as repairs, clinics or legal help",
         "Want calls and quote requests rather than likes",
         "Have run Google Ads before without clear tracking",
         "Want ads and SEO planned together"],
    faqs=[
      ("How fast do Google Ads bring leads?", "Ads can start showing within a day or two of approval. The first weeks are used to learn which searches turn into leads, then we cut what does not."),
      ("Do you need access to our existing Google Ads account?", "If you have one, yes. We review its history first and keep what works. You always own the account."),
      ("Should we use Google Ads or SEO?", "Ads bring traffic quickly while SEO builds over months. Many businesses use both, and we plan them so they support each other."),
    ],
    related=["meta-ads-agency", "seo-calgary", "web-design-calgary", "calgary-digital-marketing-agency"],
  ),
  dict(
    slug="seo-calgary",
    parent="end-to-end-marketing",
    nav="SEO",
    title="SEO Company in Calgary | Local SEO & Google Business Profile",
    desc="Local SEO in Calgary and SEO for businesses across Canada: Google Business Profile, on-page and technical SEO, local listings and reviews, with monthly reporting.",
    eyebrow="Search engine optimization",
    h1="SEO and local SEO in Calgary",
    lede="We help Calgary and Canadian businesses show up when customers search on Google and Google Maps. The work covers your website, your Google Business Profile and your listings across the web.",
    service_type="Search engine optimization",
    area="Calgary",
    form="SEO",
    included=[
      ("SEO audit", "A review of your site, rankings and competitors, with a short list of what to fix first."),
      ("Google Business Profile", "Categories, services, photos, posts and Q&A set up for local searches and Maps."),
      ("On-page SEO", "Titles, headings, page copy and internal links written around real searches."),
      ("Technical SEO", "Speed, mobile, indexing, sitemaps and schema markup."),
      ("Local listings and reviews", "Consistent name, address and phone across directories, and a simple review process."),
      ("Reporting", "Rankings, search traffic and calls from search, reported each month."),
    ],
    h2_fit="A good fit if you",
    fit=["Serve customers in Calgary or a set of nearby towns",
         "Do not appear in the Google Maps results for your main service",
         "Have a website that gets few calls or forms from search",
         "Want steady leads without paying for every click"],
    faqs=[
      ("How long does SEO take in Calgary?", "Most businesses see early movement within three to six months. It depends on your competition, your website and how established your business is online."),
      ("Can you guarantee first page rankings?", "No. No one can honestly guarantee a ranking. We focus on what Google rewards and show you the progress every month."),
      ("What is local SEO?", "Local SEO is the work of showing up for searches with local intent, such as \"plumber near me\" or \"physio in Calgary\", including the Google Maps results."),
      ("Do you do SEO outside Calgary?", "Yes. We work on SEO for businesses across Canada, for both local and national searches."),
    ],
    related=["ai-search-optimization", "google-ads-agency", "web-design-calgary", "calgary-digital-marketing-agency"],
  ),
  dict(
    slug="ai-search-optimization",
    parent="end-to-end-marketing",
    nav="AI search (GEO & AEO)",
    title="GEO & AEO Agency in Canada | AI Search Optimization",
    desc="Generative engine optimization (GEO) and answer engine optimization (AEO) for Canadian businesses. Get found and recommended by ChatGPT, Gemini, Perplexity and AI Overviews.",
    eyebrow="AI search optimization",
    h1="GEO and AEO agency for Canadian businesses",
    lede="More people now ask ChatGPT, Gemini, Perplexity and Google's AI Overviews who to hire. We make your business easy for these tools to find, understand and recommend.",
    service_type="Generative engine optimization",
    area="Canada",
    form="AI Search (GEO & AEO)",
    included=[
      ("AI visibility audit", "How ChatGPT, Gemini, Perplexity and AI Overviews describe you today, and which competitors they suggest."),
      ("Generative engine optimization (GEO)", "Clear, well-structured pages and consistent business details that AI tools can cite."),
      ("Answer engine optimization (AEO)", "Direct answers to your customers' real questions, written to be quoted."),
      ("Schema markup", "Organization, local business, service and FAQ structured data on your site."),
      ("Mentions and listings", "Accurate profiles on the directories, review sites and sources AI tools read."),
      ("Monthly AI visibility check", "We re-run a set of prompts each month and show you what changed."),
    ],
    h2_fit="A good fit if you",
    fit=["Want to be the business AI tools suggest in your category",
         "Already invest in SEO and want it to carry over to AI answers",
         "Find that AI tools describe your business wrongly or not at all",
         "Sell to people who research before they buy"],
    faqs=[
      ("What is GEO?", "Generative engine optimization (GEO) is the work of making your business easy for AI tools like ChatGPT, Gemini and Perplexity to find, trust and mention when people ask for recommendations."),
      ("What is AEO?", "Answer engine optimization (AEO) focuses on giving clear, direct answers that search engines, AI Overviews and voice assistants can show on their own."),
      ("Is GEO different from SEO?", "They overlap. SEO helps your pages rank in search results. GEO helps AI tools understand and cite your business. Good SEO is the base for both."),
      ("Can you guarantee we will appear in ChatGPT?", "No. AI answers change often and no one can guarantee a placement. We work on the signals these tools rely on and track the results every month."),
    ],
    related=["seo-calgary", "ai-automation-agency", "web-design-calgary", "calgary-digital-marketing-agency"],
  ),
  dict(
    slug="social-media-marketing",
    parent="end-to-end-marketing",
    nav="Social media",
    title="Social Media Marketing Agency in Calgary | Market Studio",
    desc="Social media management for Calgary and Canadian businesses: content calendars, Reels, graphics and community management for Instagram, Facebook and more.",
    eyebrow="Social media",
    h1="Social media marketing agency in Calgary",
    lede="We plan, create and post content for your Instagram, Facebook and other channels, so your business shows up consistently without taking over your week.",
    service_type="Social media management",
    area="Canada",
    form="Social Media",
    included=[
      ("Content calendar", "A monthly plan of posts, Reels and Stories, approved by you before anything goes live."),
      ("Reels and short video", "Filming guidance, editing, captions and on-brand graphics."),
      ("Graphics and carousels", "Posts designed to match your brand and stop the scroll."),
      ("Community management", "Replies to comments and messages, so no lead is left waiting."),
      ("Profile setup", "Bios, highlights, links and contact details set up to convert visitors."),
      ("Reporting", "Reach, engagement, followers and leads from social, each month."),
    ],
    h2_fit="A good fit if you",
    fit=["Post when you can, but not on a regular schedule",
         "Want your social channels to bring in enquiries, not just likes",
         "Plan to run ads and need organic content to support them",
         "Would rather approve content than make it"],
    faqs=[
      ("Which platforms do you manage?", "Mostly Instagram and Facebook, plus YouTube, LinkedIn, TikTok and Google Business Profile posts where they suit your customers."),
      ("Do we have to film content ourselves?", "Not always. We can work with photos and clips you send, guide you on quick filming, or create graphic and motion content."),
      ("How many posts do we get each month?", "It depends on the plan. We agree the number of posts, Reels and Stories in your proposal."),
    ],
    related=["meta-ads-agency", "calgary-digital-marketing-agency", "ai-automation-agency", "web-design-calgary"],
  ),
  dict(
    slug="web-design-calgary",
    parent="end-to-end-marketing",
    nav="Web design",
    title="Web Design in Calgary | Small Business Websites | Market Studio",
    desc="Website design and landing pages for Calgary and Canadian small businesses. Fast, mobile-friendly sites built for SEO and conversions, with tracking set up.",
    eyebrow="Web development",
    h1="Web design and landing pages in Calgary",
    lede="We design and build fast, mobile-friendly websites and landing pages for small businesses. Each one is built for search and for turning visitors into calls, bookings and quote requests.",
    service_type="Web design",
    area="Calgary",
    form="Web Development",
    included=[
      ("Website design and build", "A clean site that explains what you do, who it is for and how to get in touch."),
      ("Landing pages", "Focused pages for ads and offers, built and tested to convert."),
      ("SEO-ready structure", "Page titles, headings, schema, sitemap and fast load times from day one."),
      ("Copywriting", "Short, clear copy written around your services and your customers' questions."),
      ("Forms, booking and tracking", "Contact forms, booking tools and conversion tracking connected."),
      ("Care after launch", "Updates, new pages and conversion improvements as you grow."),
    ],
    h2_fit="A good fit if you",
    fit=["Have no website, or one that looks out of date",
         "Get traffic but few enquiries",
         "Need landing pages for Google or Meta ad campaigns",
         "Want a site that is easy to keep updated"],
    faqs=[
      ("How long does a small business website take?", "Most small business sites take a few weeks, depending on the number of pages and how quickly content is approved."),
      ("Will my website be built for SEO?", "Yes. Every site includes SEO-ready structure, fast load times, schema markup and a sitemap."),
      ("Do you work with businesses outside Calgary?", "Yes. We build websites for businesses across Canada, and the whole process can happen online."),
    ],
    related=["seo-calgary", "google-ads-agency", "ai-search-optimization", "calgary-digital-marketing-agency"],
  ),
  dict(
    slug="ai-automation-agency",
    nav="Marketing automation",
    parent="end-to-end-marketing",
    title="AI Marketing Automation Agency in Canada | Market Studio",
    desc="AI marketing automation for Canadian small businesses: lead replies, CRM workflows, email and SMS follow-up and review requests, plus practical AI training for your marketing team.",
    eyebrow="Marketing automation",
    h1="AI marketing automation for Canadian businesses",
    lede="We set up AI chatbots, follow-up automation and CRM workflows so leads get a fast reply and your team spends less time on busywork. We also train your team to use AI in their marketing.",
    service_type="Marketing automation",
    area="Canada",
    form="End-to-End Marketing",
    included=[
      ("AI chat and lead replies", "Website and social chat that answers common questions and books calls."),
      ("CRM automation", "New leads routed, tagged and followed up automatically."),
      ("Email and SMS follow-up", "Sequences that bring leads back and remind customers to book again."),
      ("Review requests", "Automatic review requests after each job or visit."),
      ("AI strategy", "A practical plan for where AI helps your marketing and where it does not."),
      ("Team training", "Hands-on sessions so your team can use AI tools safely and well."),
    ],
    h2_fit="A good fit if you",
    fit=["Miss leads because replies take hours or days",
         "Copy and paste leads between tools by hand",
         "Want to use AI in your marketing but are not sure where to start",
         "Need follow-up that runs even when the team is busy"],
    faqs=[
      ("What can an AI chatbot do for a small business?", "It can answer common questions, collect contact details and book calls at any hour, then pass the conversation to your team."),
      ("Which CRM do you work with?", "We work with the CRM you already use where possible, or recommend a simple one that fits your size."),
      ("Is our customer data safe?", "We set up tools with access limited to your team and follow Canadian privacy rules. See our privacy policy for details."),
    ],
    related=["ai-agents-automation", "end-to-end-marketing", "ai-business-automation", "meta-ads-agency"],
  ),
  dict(
    slug="ai-business-automation",
    nav="AI integration & automation",
    title="AI Integration & Automation for Any Business | Market Studio",
    desc="Market Studio integrates AI and automation into businesses in any industry across Canada and the US: AI audits and roadmaps, integration with your existing software, automated workflows, knowledge assistants, reporting, training and ongoing support.",
    eyebrow="AI integration and automation",
    h1="AI and automation, built into your business",
    lede="Whatever your industry, AI can take hours out of your team's week. We find where it helps most, build it into the software and workflows you already use, train your team and keep it running, as your outsourced AI department.",
    cta="Get a free AI audit",
    service_type="AI integration and business automation",
    area="North America",
    form="AI Integration & Automation",
    integration_demo=True,
    contact_h2="Not sure where AI fits? Get a free AI audit.",
    included_h2="How we bring AI into your business",
    included=[
      ("AI audit and roadmap", "We map how work gets done today and show where AI and automation save the most time, in order of impact."),
      ("Integration with your existing software", "AI connected to your CRM, accounting, scheduling, Google Workspace or Microsoft 365, and to older systems through APIs, exports or email."),
      ("Automated workflows", "Data entry, approvals, follow-ups and handoffs between tools handled automatically, with people checking what matters."),
      ("Internal knowledge assistants", "A private assistant that knows your policies, manuals and files, so staff get answers in seconds."),
      ("Automated business reporting", "Sales, operations and marketing numbers pulled together into scheduled reports and plain summaries."),
      ("Training and ongoing support", "Hands-on training and simple usage guidelines for your team, plus monthly support to maintain and improve what we build."),
    ],
    h2_fit="A good fit if you",
    fit=["Run a business in any industry, from clinics, trades and professional firms to retail, e-commerce, logistics and manufacturing",
         "Spend hours each week on data entry, inbox triage or copy and paste",
         "Run older software that does not talk to your newer tools",
         "Want to use AI but cannot justify a full-time AI engineer",
         "Need someone to keep your AI systems running and improving after launch"],
    steps_h2="From first conversation to AI that runs",
    steps=[
      ("Discover", "We map the work your team repeats and find where AI saves the most time."),
      ("Design", "A written plan with the workflows, tools, data access and scope, agreed before any build."),
      ("Integrate", "We build, connect and test with real examples, and train your team before anything goes live."),
      ("Support", "Ongoing monitoring, maintenance and improvements as your business changes."),
    ],
    faqs=[
      ("Which industries do you work with?", "Any business where people repeat the same work every week, from clinics, trades and professional firms to retailers, e-commerce brands, logistics and manufacturing. The tools change by industry; the approach stays the same."),
      ("What does an outsourced AI department do?", "We act as your in-house AI team without the hiring. We find the processes worth automating, integrate AI into your tools, train your staff and keep everything maintained."),
      ("Do we need technical staff to work with you?", "No. We handle the design, build and upkeep. Your team only needs to tell us how the work is done today and test what we build."),
      ("Can AI connect to our older software?", "Often, yes. We connect through the software's API, its exports and imports, a database or email. Where none of those exist, we look at other options and tell you plainly what is possible."),
      ("How is this different from your AI agents and bots service?", "AI integration looks at your whole business and builds AI into how it already runs. Our agents and bots service builds a specific agent or automation for a specific task. Many clients use both."),
      ("How is pricing set?", "Each project starts with a free consultation. We then send a written quote for the build and, if you want it, a monthly plan for support and maintenance."),
      ("Is our business data kept private?", "We limit access to what each system needs, prefer tools that do not train on your data, and follow Canadian privacy law. See our privacy policy for details."),
    ],
    related=["ai-agents-automation", "end-to-end-marketing", "ai-automation-agency", "ai-search-optimization"],
  ),
  dict(
    slug="end-to-end-marketing",
    nav="End-to-end marketing",
    title="End-to-End Marketing Agency for Canada & the US | Market Studio",
    desc="Full-service, end-to-end marketing for businesses in Canada and the US: strategy, branding, content and AI creative, product photography, paid ads, SEO, AI search, social media, email, websites and reporting, from one team.",
    eyebrow="End-to-end marketing",
    h1="Marketing, handled end to end",
    lede="From the plan to the monthly report, we run all of your marketing: strategy and brand, content and creative, ads, search, social, email and the website it all points to. One team owns the whole picture, so nothing falls between vendors.",
    cta="Book a free marketing consultation",
    service_type="Full-service digital marketing",
    area="North America",
    form="End-to-End Marketing",
    included_h2="Everything your marketing needs",
    included=[
      ("Strategy and branding", "A clear plan for who you sell to, what you say and where you spend, and a brand identity that holds it together."),
      ("Content and AI creative", "Videos, reels, product commercials, ad variations and social content, art-directed by people and produced with AI."),
      ("Virtual product photography", "Studio and lifestyle product images made from basic photos, for your store, marketplaces and ads."),
      ("Paid advertising", "Google, Meta, Instagram and YouTube campaigns, built, tracked and tuned every week."),
      ("SEO and AI search", "Rank on Google and get recommended by ChatGPT, Gemini and AI Overviews, with local SEO and Google Business Profile."),
      ("Social media", "Content calendars, posting and community management that keep your brand active."),
      ("Email, SMS and reviews", "Campaigns, nurture sequences and review requests that bring customers back."),
      ("Websites and landing pages", "Fast, mobile-friendly websites and landing pages built for search and conversions."),
      ("Analytics and reporting", "Conversion tracking on every channel and a monthly report on what is working and what changes next."),
    ],
    work=True,
    hub_h2="Explore each part",
    hub=["ai-creative-production", "ai-product-photography", "meta-ads-agency", "google-ads-agency", "seo-calgary",
         "ai-search-optimization", "social-media-marketing", "web-design-calgary"],
    h2_fit="A good fit if you",
    fit=["Want one team to own your marketing instead of juggling freelancers and agencies",
         "Do not have a marketing lead, or your team is stretched",
         "Need content, ads and search working from the same plan",
         "Want clear monthly reporting on leads, sales and spend",
         "Sell in Canada, the US, or both"],
    faqs=[
      ("What does end-to-end marketing include?", "Everything from strategy and branding to content, ads, SEO, AI search, social media, email, your website and reporting. You can hand us all of it, or start with one channel and add more later."),
      ("Do you make the content too?", "Yes. Our team writes, designs and produces videos, ads, social posts and product images, using AI tools with human art direction and review."),
      ("Do we have to use every service?", "No. We recommend what fits your goals and budget, and many clients start with one or two channels."),
      ("How do you report results?", "A monthly report on leads, sales, spend and what we are changing next, with a call to walk through it."),
      PRICING_FAQ,
      ("Do you work with businesses in the US?", "Yes. Our office is in Calgary and we work with businesses across Canada and the United States."),
    ],
    related=["ai-creative-production", "ai-product-photography", "ai-business-automation", "ai-agents-automation"],
  ),
  dict(
    slug="ai-agents-automation",
    nav="AI agents, bots & automation",
    title="AI Agents, Chatbots & Process Automation | Market Studio",
    desc="Custom AI agents, chatbots, voice agents and process automation for any task, built for businesses in Canada and the US. We design, build, test and maintain them for you.",
    eyebrow="Agents, bots and automation",
    h1="AI agents, bots and automation for any task",
    lede="If a task is repetitive, rule-based or buried in an inbox, an agent can probably do it. We build custom AI agents, chatbots and automated workflows that answer customers, move data, process documents and run routine work, then keep them running.",
    cta="Book a free automation consultation",
    service_type="AI agent, chatbot and process automation development",
    area="North America",
    form="AI Agents, Bots & Automation",
    agent_demo=True,
    contact_h2="Have a task in mind? Book a call.",
    included_h2="What we build",
    included=[
      ("AI receptionists and voice agents", "Agents that answer calls, book appointments, take messages and pass anything complex to your team."),
      ("Chatbots and customer service agents", "Website, social and messaging bots that answer questions, capture leads and resolve common requests."),
      ("Sales and lead agents", "Leads qualified, followed up and booked automatically, with your CRM kept up to date."),
      ("Document and invoice processing", "Invoices, receipts, forms and contracts read, checked and entered where they belong."),
      ("Workflow and process automation", "Multi-step processes across email, spreadsheets, CRMs and apps, run automatically with approvals where needed."),
      ("Internal agents and assistants", "Custom assistants that draft, summarize, research, schedule and report for your team."),
    ],
    h2_fit="A good fit if you",
    fit=["Have a task your team repeats every day or every week",
         "Miss calls, chats or leads after hours or when the team is busy",
         "Copy data between tools by hand",
         "Want a custom agent or bot but do not have developers",
         "Need it maintained and improved after launch"],
    steps_h2="From a task to an agent that runs it",
    steps=[
      ("Map the task", "We walk through how the work is done today and where an agent saves the most time."),
      ("Design", "A written scope with the workflow, tools, data access and where a person stays in the loop."),
      ("Build and test", "We build the agent, test it on real examples and train your team before launch."),
      ("Run and improve", "Monitoring, maintenance and improvements as your business and tools change."),
    ],
    faqs=[
      ("What kinds of tasks can an AI agent handle?", "Most repetitive work with clear steps: answering common questions, booking, data entry, document processing, follow-ups, scheduling and reporting. We tell you plainly when a task still needs a person."),
      ("What is the difference between a chatbot and an AI agent?", "A chatbot answers questions in a conversation. An agent can also take actions, like updating your CRM, sending a follow-up or filing a document, within limits you set."),
      ("Which tools do you connect to?", "The tools you already use where possible, such as Google Workspace, Microsoft 365, CRMs, accounting software, phone systems, messaging apps and your website."),
      ("Will an agent replace our staff?", "It takes the repetitive calls, messages and admin so your team can focus on work that needs a person. Anything complex or sensitive goes to your staff."),
      ("Who looks after the agent after launch?", "We do, on a monthly support plan if you want one: monitoring, fixes, updates and improvements."),
      ("Is our data kept private?", "We limit access to what each agent needs, prefer tools that do not train on your data, and follow Canadian privacy law. See our privacy policy for details."),
      PRICING_FAQ,
    ],
    related=["ai-business-automation", "ai-automation-agency", "end-to-end-marketing", "web-design-calgary"],
  ),
  dict(
    slug="ai-creative-production",
    parent="end-to-end-marketing",
    nav="AI creative production",
    title="AI Video & Ad Creative Production | Market Studio",
    desc="AI creative production for businesses and marketing agencies in Canada and the US: promotional videos, reels, product commercials, motion graphics, ad variations and branded social content, on a monthly plan.",
    eyebrow="AI creative production",
    h1="AI creative production for brands and agencies",
    lede="A steady supply of advertising content without a production crew. We use AI tools, guided by human art direction, to make promotional videos, reels, product commercials, motion graphics and ad variations for businesses and marketing agencies across Canada and the US.",
    cta="Book a free creative consultation",
    demos=True,
    service_type="Video and advertising creative production",
    area="North America",
    form="AI Creative Production",
    included_h2="What we produce",
    included=[
      ("Promotional videos and reels", "Short videos for Instagram, TikTok, YouTube and Facebook, scripted, edited and captioned."),
      ("Product commercials", "Polished product spots for ads, websites and launches, without a studio shoot."),
      ("Motion graphics", "Animated logos, explainers, text animations and on-brand graphic sequences."),
      ("Ad creative variations", "Several versions of each ad, with different hooks, formats and sizes, ready to test."),
      ("Branded social content", "A regular flow of posts, carousels and stories in your brand's look and voice."),
      ("Monthly creative plans", "A set amount of creative each month, with a simple request and review process."),
    ],
    h2_fit="A good fit if you",
    fit=["Need more ad creative than your team can make",
         "Want video content without booking a film crew for every idea",
         "Run paid ads and need fresh variations to test each month",
         "Are a marketing agency that needs extra production capacity",
         "Want everything to look and sound like your brand"],
    steps_h2="How it works",
    steps=[
      ("Brief", "Tell us about your brand, products, audience and goals, and share your logos, fonts, product photos and any footage."),
      ("First drafts", "Our team writes, generates, edits and art-directs the first version of each piece."),
      ("Revisions", "You review every draft and tell us what to change. We make the changes before anything is final."),
      ("Final files", "You get the finished files in every size you need, and we plan the next batch together."),
    ],
    monthly_h2="What's included each month",
    monthly_sub="Every plan is sized to how much content you need. Each month includes:",
    monthly=[
      "A set amount of new creative, agreed in your written proposal",
      "A mix of videos, reels, motion graphics and static ads to suit your channels",
      "Every piece sized for the placements you run: 1:1, 4:5, 9:16 and 16:9",
      "Scripts, captions, on-screen text and royalty-free music",
      "Ad variations with different hooks and layouts, ready to test",
      "Revisions on every piece before it is final",
      "Final files you own, ready to post or hand to your ad team",
      "A monthly check-in to plan the next batch",
    ],
    faqs=[
      ("Is the content made entirely by AI?", "No. We use AI tools to speed up production, and our team writes the scripts, directs the look, edits the results and checks every piece before you see it."),
      ("Do you work with marketing agencies?", "Yes. Agencies use us for extra production capacity on their clients' campaigns, from ad variations to full videos."),
      ("Can you use our existing footage and brand assets?", "Yes. We work with your logos, fonts, colours, product photos and footage so everything stays on brand."),
      ("How does pricing work?", "Creative is offered as a monthly plan sized to how much content you need. After a free consultation we send a written proposal."),
      ("Who owns the finished content?", "You do. Once delivered, the final files are yours to use in your ads, social media and website."),
      ("Is the work on this page from real clients?", "No. The videos and ads on this page are demo pieces made by our team to show the kind of work we deliver. The people, products and brands are fictional."),
      ("Do you work with businesses in the US?", "Yes. Our office is in Calgary and we work with businesses and agencies across Canada and the United States."),
    ],
    related=["ai-product-photography", "meta-ads-agency", "social-media-marketing", "ai-business-automation"],
  ),
  dict(
    slug="ai-product-photography",
    parent="end-to-end-marketing",
    nav="Virtual product photography",
    title="Virtual Product Photography & AI Product Images | Market Studio",
    desc="Send basic photos of your products and get professional commercial images: studio shots, lifestyle scenes and marketplace-ready photos for Shopify, Amazon, ads and social. Canada and the US.",
    eyebrow="Virtual product photography",
    h1="Virtual product photography studio",
    lede="Send us basic photos of your products, even ones taken on a phone. We turn them into professional commercial images: clean studio shots, lifestyle scenes and ad-ready visuals, without booking a photographer, a set or models.",
    cta="Book a free product photo consultation",
    hero_clip="ice-cream",
    samples=SAMPLES,
    service_type="Product photography",
    area="North America",
    form="Virtual Product Photography",
    included_h2="What you get",
    included=[
      ("Studio and white-background shots", "Clean, consistent product photos that meet Shopify, Amazon and marketplace image guidelines."),
      ("Lifestyle scenes", "Your product placed in realistic settings that suit your brand and your customers."),
      ("Colour and variant images", "Every colour, finish or flavour shown consistently, from one set of source photos."),
      ("Seasonal and campaign visuals", "Fresh scenes for holidays, launches and sales without a new photo shoot."),
      ("Ad and social formats", "Images cropped and laid out for ads, Instagram, Pinterest and email."),
      ("Product video clips", "Short moving shots of your product for reels, ads and product pages."),
    ],
    h2_fit="Built for",
    fit=["Jewellery and fashion brands",
         "Cosmetics and skincare brands",
         "Furniture and home decor businesses",
         "Food and beverage brands",
         "Amazon and Shopify sellers with large or growing catalogues"],
    steps_h2="How it works",
    steps=[
      ("Upload", "Send a few clear photos of each product from different angles."),
      ("Direct", "Tell us the look you want, or we suggest scenes that fit your brand."),
      ("Create", "We produce and retouch the images, keeping your product's shape, colour and details accurate."),
      ("Approve", "You review every image and ask for changes before you receive the final files."),
    ],
    faqs=[
      ("What is virtual product photography?", "It is product photography made from photos you already have. Instead of a studio shoot, we use AI tools and retouching to place your product in clean studio shots or realistic scenes."),
      ("Will the product look exactly like ours?", "That is our first priority. We keep the shape, colour, materials and details true to your source photos, and you approve every image before it is final."),
      ("What photos do we need to send?", "A few clear, well-lit photos of each product from different angles. A phone camera is usually fine, and we tell you if anything needs a retake."),
      ("Can we use the images on Amazon and Shopify?", "Yes. We deliver sizes and backgrounds that suit each marketplace's image guidelines, along with lifestyle images for your store, ads and social media."),
      ("How is pricing set?", "Per product or as a monthly plan for brands that add products often. We send a written quote after a free consultation."),
      ("Do you work with sellers in the US?", "Yes. We work with brands and sellers across Canada and the United States, entirely online."),
    ],
    related=["ai-creative-production", "meta-ads-agency", "web-design-calgary", "ai-business-automation"],
  ),  dict(
    slug="ai-agency-ontario",
    nav="AI agency in Ontario",
    title="AI Agency in Ontario | AI Integration, Marketing & AI Agents | Market Studio",
    desc="Market Studio is an AI and marketing agency working with businesses across Ontario, from Toronto and Ottawa to Hamilton and London: AI integration and automation, end-to-end marketing, and custom AI agents and bots.",
    eyebrow="Ontario",
    h1="AI, marketing and automation for Ontario businesses",
    lede="We help Ontario businesses grow in three ways: we integrate AI and automation into how you already work, run your marketing end to end, and build agents and bots that take repetitive tasks off your team. One team, one plan and one monthly report.",
    cta="Book a free consultation",
    local_eyebrow="Working across Ontario",
    local_h2="AI and marketing for Ontario businesses",
    local_paras=[
      "Ontario businesses compete in some of the busiest markets in Canada. AI helps a lean team keep up: leads answered in minutes instead of hours, invoices and forms handled without manual data entry, and fresh ad creative every month without a new shoot.",
      "We work with Ontario clients online. Discovery calls, approvals and monthly reporting all happen over video and email, and ads, local SEO and AI search are set up for the cities and regions you actually serve.",
    ],
    areas_k="Cities we work with",
    areas=["Toronto", "Ottawa", "Mississauga", "Brampton", "Hamilton", "London", "Markham", "Vaughan", "Kitchener-Waterloo", "Windsor", "Oakville", "Burlington"],
    local_visit="We work with Ontario businesses online from our Calgary office",
    service_type="AI integration, digital marketing and AI agent development",
    area="Province",
    province="Ontario",
    form="Not sure yet",
    included_h2="What we do for Ontario businesses",
    included=INCLUDED_PROV("Ontario cities"),
    h2_fit="A good fit if you",
    fit=["Run a growing business in the Greater Toronto Area, Ottawa or anywhere else in Ontario",
         "Lose leads or calls when the team is busy or after hours",
         "Spend hours each week on data entry, inbox triage or reports",
         "Need more video and ad creative than your team can produce",
         "Want one partner for AI, marketing and automation instead of several vendors"],
    fit_note="Office in Calgary at Suite 207 - 918 16 Ave NW. We work with Ontario businesses online, and with clients across Canada and the US.",
    faqs=[
      ("Do you work with businesses in Ontario?", "Yes. We work with businesses across Ontario, including Toronto, Ottawa, Mississauga, Hamilton and London. Calls, approvals and reporting all happen online."),
      ("Do you have an office in Ontario?", "No. Our office is in Calgary, and we work with Ontario clients online. Most of our work, from planning to monthly reports, is done remotely anyway."),
      FOCUS_FAQ,
      ("Can you target ads and SEO to specific Ontario cities?", "Yes. We set up ads, local pages and your Google Business Profile for the cities, regions and postal codes you serve."),
      PRICING_FAQ,
    ],
    related=["ai-business-automation", "ai-creative-production", "ai-search-optimization", "google-ads-agency"],
  ),
  dict(
    slug="ai-agency-british-columbia",
    nav="AI agency in British Columbia",
    title="AI Agency in British Columbia | AI Integration, Marketing & AI Agents | Market Studio",
    desc="Market Studio is an AI and marketing agency working with businesses across British Columbia, from Vancouver and Surrey to Victoria and Kelowna: AI integration and automation, end-to-end marketing, and custom AI agents and bots.",
    eyebrow="British Columbia",
    h1="AI, marketing and automation for British Columbia businesses",
    lede="We help BC businesses grow in three ways: we integrate AI and automation into how you already work, run your marketing end to end, and build agents and bots that take repetitive tasks off your team. One team, one plan and one monthly report.",
    cta="Book a free consultation",
    local_eyebrow="Working across BC",
    local_h2="AI and marketing for British Columbia businesses",
    local_paras=[
      "From Metro Vancouver to Vancouver Island and the Okanagan, BC businesses often serve customers spread across very different markets. AI makes that easier to manage: faster replies, automatic follow-up, and creative you can adapt for each audience.",
      "We work with BC clients online. Discovery calls, approvals and monthly reporting all happen over video and email, and ads, local SEO and AI search are set up for the communities you actually serve.",
    ],
    areas_k="Cities we work with",
    areas=["Vancouver", "Surrey", "Burnaby", "Richmond", "Coquitlam", "North Vancouver", "Langley", "Abbotsford", "Victoria", "Nanaimo", "Kelowna", "Kamloops"],
    local_visit="We work with BC businesses online from our Calgary office",
    service_type="AI integration, digital marketing and AI agent development",
    area="Province",
    province="British Columbia",
    form="Not sure yet",
    included_h2="What we do for BC businesses",
    included=INCLUDED_PROV("BC communities"),
    h2_fit="A good fit if you",
    fit=["Run a growing business in Metro Vancouver, on Vancouver Island, in the Okanagan or elsewhere in BC",
         "Lose leads or calls when the team is busy or after hours",
         "Sell products online and need better product images and ad creative",
         "Spend hours each week on data entry, inbox triage or reports",
         "Want one partner for AI, marketing and automation instead of several vendors"],
    fit_note="Office in Calgary at Suite 207 - 918 16 Ave NW. We work with BC businesses online, and with clients across Canada and the US.",
    faqs=[
      ("Do you work with businesses in British Columbia?", "Yes. We work with businesses across BC, including Vancouver, Surrey, Burnaby, Victoria and Kelowna. Calls, approvals and reporting all happen online."),
      ("Do you have an office in BC?", "No. Our office is in Calgary, and we work with BC clients online. Most of our work, from planning to monthly reports, is done remotely anyway."),
      FOCUS_FAQ,
      ("Can you target ads and SEO to specific BC cities?", "Yes. We set up ads, local pages and your Google Business Profile for the cities, regions and postal codes you serve."),
      PRICING_FAQ,
    ],
    related=["ai-business-automation", "ai-product-photography", "ai-search-optimization", "meta-ads-agency"],
  ),
  dict(
    slug="ai-agency-alberta",
    nav="AI agency in Alberta",
    title="AI Agency in Alberta | AI Integration, Marketing & AI Agents | Market Studio",
    desc="Market Studio is an AI and marketing agency with an office in Calgary, working with businesses across Alberta, from Edmonton to Red Deer and Lethbridge: AI integration and automation, end-to-end marketing, and custom AI agents and bots.",
    eyebrow="Alberta",
    h1="AI, marketing and automation for Alberta businesses",
    lede="We help Alberta businesses grow in three ways: we integrate AI and automation into how you already work, run your marketing end to end, and build agents and bots that take repetitive tasks off your team. Our office is in Calgary, and we work with clients across the province.",
    cta="Book a free consultation",
    local_eyebrow="Working across Alberta",
    local_h2="AI and marketing for Alberta businesses",
    local_paras=[
      "Alberta businesses, from trades and energy services to clinics, retailers and product brands, are often run by small teams doing a lot. AI takes on the repetitive work: answering common questions, following up on quotes, processing paperwork and pulling reports together.",
      "Our office is in Calgary, so we can meet in person when it helps. Clients in Edmonton and the rest of the province work with us online, and ads, local SEO and AI search are set up for the communities you serve.",
    ],
    areas_k="Cities we work with",
    areas=["Calgary", "Edmonton", "Red Deer", "Lethbridge", "St. Albert", "Airdrie", "Medicine Hat", "Grande Prairie", "Spruce Grove", "Okotoks", "Cochrane", "Canmore"],
    service_type="AI integration, digital marketing and AI agent development",
    area="Province",
    province="Alberta",
    form="Not sure yet",
    included_h2="What we do for Alberta businesses",
    included=INCLUDED_PROV("Alberta communities"),
    h2_fit="A good fit if you",
    fit=["Run a growing business in Calgary, Edmonton or anywhere else in Alberta",
         "Lose leads or calls when the team is busy, on site or after hours",
         "Spend hours each week on quotes, invoices, data entry or reports",
         "Need more video and ad creative than your team can produce",
         "Want one partner for AI, marketing and automation instead of several vendors"],
    fit_note="Office in Calgary at Suite 207 - 918 16 Ave NW. We meet Alberta clients in person or online, and work with clients across Canada and the US.",
    faqs=[
      ("Do you work with businesses across Alberta?", "Yes. Our office is in Calgary, and we work with businesses across the province, including Edmonton, Red Deer, Lethbridge and Grande Prairie."),
      ("Can we meet in person?", "Yes, at our Calgary office or at your business in the Calgary area. Clients elsewhere in Alberta usually meet with us online."),
      FOCUS_FAQ,
      ("Can you target ads and SEO to specific Alberta cities?", "Yes. We set up ads, local pages and your Google Business Profile for the cities, regions and postal codes you serve."),
      PRICING_FAQ,
    ],
    related=["ai-business-automation", "ai-creative-production", "calgary-digital-marketing-agency", "seo-calgary"],
  ),

]

BY_SLUG = {p["slug"]: p for p in PAGES}

# Short hero lines shown on each page (the long "lede" text above is kept for reference only).
SHORT_LEDE = {
  "calgary-digital-marketing-agency": "Ads, SEO, social and websites for Calgary businesses, from our office on 16 Ave NW.",
  "meta-ads-agency": "Facebook and Instagram ads that bring in leads, tracked and tuned every week.",
  "google-ads-agency": "Calls and quote requests from people already searching for you.",
  "seo-calgary": "Show up on Google and Google Maps when customers search for what you offer.",
  "ai-search-optimization": "Get recommended when people ask ChatGPT, Gemini or Google's AI Overviews who to hire.",
  "social-media-marketing": "Consistent content on Instagram, Facebook and more, without taking over your week.",
  "web-design-calgary": "Fast, mobile-friendly websites and landing pages built to convert.",
  "ai-automation-agency": "Fast replies to every lead, and follow-up that runs on its own.",
  "ai-business-automation": "We find where AI saves your team time, build it into your tools and keep it running.",
  "end-to-end-marketing": "Strategy, content, ads, search, social, email and web. One team, one plan.",
  "ai-agents-automation": "Custom agents, chatbots and workflows that take repetitive work off your team.",
  "ai-creative-production": "Videos, reels and ads every month, without a production crew.",
  "ai-product-photography": "Send basic product photos. Get studio and lifestyle images back.",
  "ai-agency-ontario": "AI integration, marketing and custom agents for Ontario businesses.",
  "ai-agency-british-columbia": "AI integration, marketing and custom agents for BC businesses.",
  "ai-agency-alberta": "AI integration, marketing and custom agents for Alberta businesses, from our Calgary office.",
}
MAX_FAQS = 4
FORM_OPTIONS = ["Not sure yet", "AI Integration & Automation", "End-to-End Marketing", "AI Agents, Bots & Automation",
                "AI Strategy & Training", "AI Creative Production", "Virtual Product Photography", "Paid Advertising", "SEO",
                "AI Search (GEO & AEO)", "Social Media", "Branding", "Web Development", "Email & SMS Marketing", "Analytics"]

FOOTER_ORDER = ["ai-business-automation", "end-to-end-marketing", "ai-agents-automation", "ai-creative-production", "ai-product-photography", "ai-automation-agency", "ai-search-optimization", "meta-ads-agency", "google-ads-agency",
                "seo-calgary", "social-media-marketing", "web-design-calgary", "ai-agency-ontario", "ai-agency-british-columbia", "ai-agency-alberta", "calgary-digital-marketing-agency"]

DEFAULT_STEPS = [
  ("Audit", "We review what you have today and find the quickest wins."),
  ("Plan", "A written plan with scope, budget and what success looks like."),
  ("Launch", "We build everything and set up tracking before spend starts."),
  ("Optimize", "Monthly reports and steady changes toward what works."),
]

e = lambda s: html.escape(s, quote=True)

HEAD_COMMON = """<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#FAFBFB">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/assets/favicon/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/favicon/apple-touch-icon-180.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/style.css">"""


def header():
    return """<header class="site-header">
  <div class="wrap header-inner">
    <a href="/" class="brand" aria-label="Market Studio home"><img src="/assets/brand/market-studio-logo-color.svg" alt="market studio." width="230" height="28"></a>
    <nav class="nav" id="nav" aria-label="Main">
      <a href="/ai-business-automation/">AI integration</a>
      <a href="/end-to-end-marketing/">Marketing</a>
      <a href="/ai-agents-automation/">Agents &amp; bots</a>
      <a href="/#process">How we work</a>
      <a href="#contact" class="btn btn-small">Free consultation</a>
    </nav>
    <button class="nav-toggle" id="navToggle" aria-expanded="false" aria-controls="nav" aria-label="Open menu"><span></span><span></span></button>
  </div>
</header>"""


def footer_services(current=None):
    links = []
    for p in sorted(PAGES, key=lambda p: FOOTER_ORDER.index(p["slug"])):
        cur = ' aria-current="page"' if p["slug"] == current else ""
        links.append(f'<a href="/{p["slug"]}/"{cur}>{e(p["nav"])}</a>')
    return '<nav class="footer-services" aria-label="Services">\n      ' + "".join(links) + "\n    </nav>"


def footer(current=None):
    return f"""<footer class="footer">
  <div class="wrap footer-inner">
    <img src="/assets/brand/market-studio-logo-white.svg" alt="market studio." class="footer-logo" width="214" height="26" loading="lazy">
    <nav class="footer-nav" aria-label="Footer">
      <a href="/#focus">What we do</a><a href="/#who">Who we help</a><a href="/#regions">Where we work</a><a href="/#process">How we work</a><a href="/#faq">FAQ</a><a href="#contact">Contact</a><a href="/privacy.html">Privacy</a>
    </nav>
    <a class="social" href="https://www.instagram.com/marketstudiogroup/" target="_blank" rel="noopener" aria-label="Market Studio on Instagram"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>@marketstudiogroup</a>
    {footer_services(current)}
    <address class="footer-address">Market Studio · Suite 207 - 918 16 Ave NW, Calgary, AB T2M 0K3 · <a href="tel:+16473131074">(647) 313-1074</a></address>
    <p class="copy">© <span id="year">2026</span> Market Studio. All rights reserved.</p>
  </div>
</footer>"""


def contact(selected, heading, blurb="Tell us about your business and goals. We'll reply with where you're losing leads and what we'd do first."):
    opts = "".join(f'<option{" selected" if o == selected else ""}>{e(o)}</option>' for o in FORM_OPTIONS)
    return f"""<section class="section contact on-navy" id="contact">
    <div class="wrap contact-inner">
      <div class="contact-copy">
        <p class="eyebrow">Let's talk</p>
        <h2>{e(heading)}<span class="sq" aria-hidden="true"></span></h2>
        <p>{e(blurb)}</p>
        <dl class="contact-list">
          <div><dt>Email</dt><dd><a href="mailto:hello.marketstudio@gmail.com">hello.marketstudio@gmail.com</a></dd></div>
          <div><dt>Phone</dt><dd><a href="tel:+16473131074">(647) 313-1074</a></dd></div>
          <div><dt>Address</dt><dd><a href="https://www.google.com/maps/search/?api=1&amp;query=Suite+207+918+16+Ave+NW+Calgary+AB+T2M+0K3" target="_blank" rel="noopener">Suite 207 - 918 16 Ave NW<br>Calgary, AB T2M 0K3</a></dd></div>
        </dl>
      </div>
      <form class="form" id="contactForm" novalidate>
        <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" required autocomplete="name"></div>
        <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" required autocomplete="email"></div>
        <div class="field"><label for="f-phone">Phone <span class="opt">(optional)</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
        <div class="field"><label for="f-biz">Business name</label><input id="f-biz" name="business" autocomplete="organization"></div>
        <div class="field field-wide">
          <label for="f-service">What do you need help with?</label>
          <select id="f-service" name="service">{opts}</select>
        </div>
        <div class="field field-wide"><label for="f-msg">Tell us about your goals</label><textarea id="f-msg" name="message" rows="4"></textarea></div>
        <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="btn btn-full" type="submit" id="formBtn">Request my free audit</button>
        <p class="form-note" id="formNote" role="status">We usually reply within one business day.</p>
      </form>
    </div>
  </section>"""


def schema(p):
    url = f"{SITE}/{p['slug']}/"
    area = ({"@type": "City", "name": "Calgary", "containedInPlace": {"@type": "AdministrativeArea", "name": "Alberta"}}
            if p["area"] == "Calgary" else {"@type": "Country", "name": "Canada"})
    if p["area"] == "North America":
        area_list = [{"@type": "Country", "name": "Canada"}, {"@type": "Country", "name": "United States"}]
    if p["area"] == "Province":
        prov = {"@type": "AdministrativeArea", "name": p["province"], "containedInPlace": {"@type": "Country", "name": "Canada"}}
        area_list = [prov] + [{"@type": "City", "name": a, "containedInPlace": {"@type": "AdministrativeArea", "name": p["province"]}} for a in p["areas"]]
    graph = [
      {"@type": "Service", "@id": url + "#service", "name": p["h1"], "serviceType": p["service_type"],
       "description": p["desc"], "url": url,
       "provider": {"@id": SITE + "/#business"},
       "areaServed": area_list if p["area"] in ("North America", "Province") else [area] if p["area"] == "Canada" else [area] + [{"@type": "City", "name": a} for a in p.get("areas", []) if not a.startswith(("Calgary", "Downtown"))] + [{"@type": "Country", "name": "Canada"}],
       "hasOfferCatalog": {"@type": "OfferCatalog", "name": p["h1"],
                           "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": t, "description": d}} for t, d in p["included"]]}},
      {"@type": "ProfessionalService", "@id": SITE + "/#business", "name": "Market Studio", "url": SITE + "/",
       "telephone": "+1-647-313-1074", "email": "hello.marketstudio@gmail.com",
       "image": SITE + "/assets/brand/og-image.png",
       "address": {"@type": "PostalAddress", "streetAddress": "Suite 207, 918 16 Ave NW", "addressLocality": "Calgary",
                   "addressRegion": "AB", "postalCode": "T2M 0K3", "addressCountry": "CA"}},
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        *([{"@type": "ListItem", "position": 2, "name": BY_SLUG[p["parent"]]["nav"], "item": f"{SITE}/{p['parent']}/"}] if p.get("parent") else []),
        {"@type": "ListItem", "position": 3 if p.get("parent") else 2, "name": p["nav"], "item": url}]},
      {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"][:MAX_FAQS]]},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False)


def local_section(p):
    if not p.get("local_h2"):
        return ""
    paras = "\n".join(f"        <p>{e(x)}</p>" for x in p["local_paras"][:1])
    areas = "".join(f"<li>{e(a)}</li>" for a in p["areas"])
    return f"""  <section class="section section-mist section-tight local">
    <div class="wrap fit-inner">
      <div class="section-head">
        <p class="eyebrow">{e(p.get('local_eyebrow', 'Marketing in Calgary'))}</p>
        <h2>{e(p['local_h2'])}<span class="sq" aria-hidden="true"></span></h2>
      </div>
      <div class="local-body">
{paras}
        <p class="local-k">{e(p.get('areas_k', 'Areas we serve'))}</p>
        <ul class="tags areas">{areas}</ul>
        <p class="local-visit">{e(p['local_visit']) + ' · ' if p.get('local_visit') else ''}<a href="https://www.google.com/maps/search/?api=1&amp;query=Suite+207+918+16+Ave+NW+Calgary+AB+T2M+0K3" target="_blank" rel="noopener">Suite 207 - 918 16 Ave NW, Calgary, AB T2M 0K3</a> · <a href="tel:+16473131074">(647) 313-1074</a></p>
      </div>
    </div>
  </section>
"""


def sample_pic(key, suffix, alt, eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    jpg = f'<img src="/assets/samples/{key}{suffix}-880.jpg" ' if not suffix else f'<img src="/assets/samples/{key}{suffix}-880.webp" '
    return (f'<picture><source type="image/webp" srcset="/assets/samples/{key}{suffix}-480.webp 480w, /assets/samples/{key}{suffix}-880.webp 880w" '
            f'sizes="(max-width: 620px) 92vw, (max-width: 980px) 46vw, 380px">'
            f'{jpg}alt="{e(alt)}" width="880" height="1100" {load}></picture>')


def hero_media(p):
    k = p.get("hero_clip")
    if not k:
        return ""
    return f"""      <figure class="hero-clip">
        <video class="lazy-clip" muted loop playsinline preload="none" poster="/assets/samples/{k}-poster.webp" data-src="/assets/samples/{k}.mp4" width="540" height="960" aria-label="Sample product video: {e(next((x['name'] for x in SAMPLES if x['key'] == k), k))}"></video>
        <figcaption>Sample clip</figcaption>
      </figure>
"""


def samples_section(p):
    items = p.get("samples")
    if not items:
        return ""
    cards = []
    for s_ in items:
        k = s_["key"]
        if s_.get("before"):
            media = f"""<div class="compare" style="--pos:50%">
            <div class="compare-before">{sample_pic(k, "-before", "Original phone photo: " + s_["alt"])}<span class="tag">Before</span></div>
            <div class="compare-after">{sample_pic(k, "", s_["alt"])}<span class="tag tag-after">After</span></div>
            <input class="compare-range" type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after: {e(s_['name'])}">
          </div>"""
        else:
            media = sample_pic(k, "", s_["alt"])
        cards.append(f"""        <figure class="sample">
          {media}
          <figcaption><span class="sample-cat">{e(s_['cat'])}</span><span class="sample-name">{e(s_['name'])}</span></figcaption>
        </figure>""")
    clips = "\n".join(f"""        <figure class="clip">
          <video class="lazy-clip" muted loop playsinline preload="none" poster="/assets/samples/{s_['key']}-poster.webp" data-src="/assets/samples/{s_['key']}.mp4" width="540" height="960" aria-label="Sample product video: {e(s_['name'])}"></video>
          <figcaption>{e(s_['cat'])}</figcaption>
        </figure>""" for s_ in items if s_.get("clip"))
    return f"""  <section class="section section-tight samples-sec" id="samples">
    <div class="wrap">
      <div class="section-head section-head-split">
        <p class="eyebrow">Sample work</p>
        <h2>What the studio produces<span class="sq" aria-hidden="true"></span></h2>
        <p class="section-sub">A set of demo visuals made in the Market Studio product studio to show the kind of images and clips we deliver. They are samples, not client work.</p>
      </div>
      <div class="samples">
{chr(10).join(cards)}
      </div>
      <div class="clips-head">
        <h3>The same products, in motion</h3>
        <p>Short, silent loops for reels, ads and product pages.</p>
      </div>
      <div class="clips">
{clips}
      </div>
      <p class="samples-note">Demo visuals created by Market Studio for illustration. Products and labels are fictional.</p>
    </div>
  </section>

"""


def demos_section(p):
    if not p.get("demos"):
        return ""
    reels = "\n".join(f"""        <figure class="reel">
          <video class="lazy-clip" muted loop playsinline controls preload="none" poster="/assets/creative/{r['key']}-poster.webp" data-src="/assets/creative/{r['key']}.mp4" width="540" height="960" aria-label="Demo video: {e(r['name'])}"></video>
          <figcaption><span class="sample-cat">{e(r['cat'])}</span><h3>{e(r['name'])}</h3><p>{e(r['desc'])}</p></figcaption>
        </figure>""" for r in CREATIVE_REELS)
    lifestyle = "\n".join(f"""        <figure class="ls">
          <video class="lazy-clip" muted loop playsinline preload="none" poster="/assets/creative/lifestyle-{c['key']}-poster.webp" data-src="/assets/creative/lifestyle-{c['key']}.mp4" width="576" height="720" aria-label="{e(c['label'])}"></video>
          <figcaption><span class="sample-cat">{e(c['cat'])}</span><span class="sample-name">{e(c['name'])}</span></figcaption>
        </figure>""" for c in CREATIVE_LIFESTYLE)
    variants = "\n".join(f"""        <figure class="variant">
          <picture><source type="image/webp" srcset="/assets/creative/{v['key']}.webp"><img src="/assets/creative/{v['key']}.jpg" alt="{e(v['alt'])}" width="{v['w']}" height="{v['h']}" loading="lazy" decoding="async"></picture>
          <figcaption><span class="sample-cat">{e(v['size'])}</span><span class="sample-name">{e(v['hook'])}</span></figcaption>
        </figure>""" for v in CREATIVE_VARIANTS)
    return f"""  <section class="section section-tight samples-sec" id="demo">
    <div class="wrap">
      <div class="section-head section-head-split">
        <p class="eyebrow">Demo work</p>
        <h2>See what we make<span class="sq" aria-hidden="true"></span></h2>
        <p class="section-sub">Lifestyle ads for four kinds of business, made by the Market Studio creative team to show the kind of work on a monthly plan. They are demo pieces for fictional brands, not client work.</p>
      </div>
      <div class="lifestyle">
{lifestyle}
      </div>
      <div class="clips-head">
        <h3>Reels and motion graphics</h3>
        <p>Short edited pieces with music, text and your branding.</p>
      </div>
      <div class="reels">
{reels}
      </div>
      <div class="clips-head">
        <h3>One product, four ad variations</h3>
        <p>Different hooks, layouts and sizes from a single product photo, ready to test.</p>
      </div>
      <div class="variants">
{variants}
      </div>
      <p class="samples-note">Demo work created by Market Studio for illustration. People, products and brands are AI-generated and fictional.</p>
    </div>
  </section>

"""


def ls_video(key, label, cap=None):
    fc = f'<figcaption><span class="sample-cat">{e(cap)}</span></figcaption>' if cap else ""
    return (f'<figure class="ls"><video class="lazy-clip" muted loop playsinline preload="none" poster="/assets/creative/lifestyle-{key}-poster.webp" '
            f'data-src="/assets/creative/lifestyle-{key}.mp4" width="576" height="720" aria-label="{e(label)}"></video>{fc}</figure>')


def photo_tile(key, alt, cap=None):
    fc = f'<figcaption><span class="sample-cat">{e(cap)}</span></figcaption>' if cap else ""
    return f'<figure class="sample">{sample_pic(key, "", alt)}{fc}</figure>'


def variant_tile(v, cap=True):
    fc = f'<figcaption><span class="sample-cat">{e(v["size"])}</span></figcaption>' if cap else ""
    return (f'<figure class="variant"><picture><source type="image/webp" srcset="/assets/creative/{v["key"]}.webp">'
            f'<img src="/assets/creative/{v["key"]}.jpg" alt="{e(v["alt"])}" width="{v["w"]}" height="{v["h"]}" loading="lazy" decoding="async"></picture>{fc}</figure>')


def work_section(p):
    """Gallery of demo work for the marketing hub page."""
    if not p.get("work"):
        return ""
    ls = "\n        ".join(ls_video(c["key"], c["label"], c["cat"]) for c in CREATIVE_LIFESTYLE)
    photos = "\n        ".join(photo_tile(x["key"], x["alt"], x["cat"]) for x in SAMPLES)
    variants = "\n        ".join(variant_tile(v) for v in CREATIVE_VARIANTS)
    reels = "\n".join(f"""        <figure class="reel">
          <video class="lazy-clip" muted loop playsinline controls preload="none" poster="/assets/creative/{r['key']}-poster.webp" data-src="/assets/creative/{r['key']}.mp4" width="540" height="960" aria-label="Demo video: {e(r['name'])}"></video>
          <figcaption><span class="sample-cat">{e(r['cat'])}</span></figcaption>
        </figure>""" for r in CREATIVE_REELS)
    return f"""  <section class="section section-tight samples-sec" id="work">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Our work</p>
        <h2>See what we make<span class="sq" aria-hidden="true"></span></h2>
      </div>
      <div class="lifestyle">
        {ls}
      </div>
      <div class="clips-head">
        <h3>Product photography</h3>
        <p><a href="/ai-product-photography/">More product photos</a></p>
      </div>
      <div class="work-photos">
        {photos}
      </div>
      <div class="clips-head">
        <h3>Ad variations</h3>
        <p><a href="/ai-creative-production/">More creative</a></p>
      </div>
      <div class="variants">
        {variants}
      </div>
      <div class="clips-head">
        <h3>Reels and motion graphics</h3>
      </div>
      <div class="reels">
{reels}
      </div>
      <p class="samples-note">Demo work by Market Studio for fictional brands, not client work.</p>
    </div>
  </section>

"""


def home_work_section():
    """Visual strip for the home page (pasted into index.html between WORK markers)."""
    v = {x["key"]: x for x in CREATIVE_VARIANTS}
    sm = {x["key"]: x for x in SAMPLES}
    lsm = {x["key"]: x for x in CREATIVE_LIFESTYLE}
    tiles = [ls_video("coffee", lsm["coffee"]["label"]), photo_tile("necklace", sm["necklace"]["alt"]),
             variant_tile(v["serum-ad-4x5"], cap=False), ls_video("runner", lsm["runner"]["label"]),
             photo_tile("armchair", sm["armchair"]["alt"]), ls_video("burger", lsm["burger"]["label"]),
             photo_tile("jam", sm["jam"]["alt"]), ls_video("salon", lsm["salon"]["label"])]
    body = "\n        ".join(tiles)
    return f"""  <!-- WORK -->
  <section class="section section-tight" id="work">
    <div class="wrap">
      <div class="section-head section-head-split">
        <p class="eyebrow">Our work</p>
        <h2>Made by Market Studio<span class="sq" aria-hidden="true"></span></h2>
        <p class="section-sub"><a href="/end-to-end-marketing/#work" class="btn btn-ghost">See more work</a></p>
      </div>
      <div class="work-grid">
        {body}
      </div>
      <p class="samples-note">Demo work for fictional brands.</p>
    </div>
  </section>
  <!-- /WORK -->

"""


def chat_demo(p):
    if not p.get("agent_demo"):
        return ""
    return """      <div class="chat" id="agentDemo">
        <div class="chat-head">
          <span class="chat-avatar" aria-hidden="true">N</span>
          <div><p class="chat-name">Northside Clinic</p><p class="chat-sub">AI assistant · online</p></div>
          <span class="chat-badge">Demo</span>
        </div>
        <div class="chat-log" id="chatLog" aria-live="polite"></div>
        <div class="chat-opts" id="chatOpts"></div>
        <p class="chat-note">Try it. Scripted demo for a fictional clinic.</p>
      </div>
"""


MOCKS = """        <figure class="mock">
          <div class="mock-ui">
            <p class="mk-k"><span class="mk-live"></span>Incoming call · 7:42 pm</p>
            <p class="mk-bubble">Hi, can I book a cleaning this week?</p>
            <p class="mk-bubble mk-bot">Sure. Thursday at 10:30 works. Shall I book it?</p>
            <p class="mk-done">Booked · Thu 10:30</p>
          </div>
          <figcaption>Calls</figcaption>
        </figure>
        <figure class="mock">
          <div class="mock-ui">
            <p class="mk-k"><span class="mk-live"></span>New lead · website form</p>
            <ul class="mk-steps"><li>Reply sent</li><li>Lead qualified</li><li>Added to CRM</li></ul>
            <p class="mk-done">Call booked</p>
          </div>
          <figcaption>Leads</figcaption>
        </figure>
        <figure class="mock">
          <div class="mock-ui">
            <p class="mk-k"><span class="mk-live"></span>invoice_2048.pdf</p>
            <dl class="mk-fields"><div><dt>Vendor</dt><dd>Harbour Supply</dd></div><div><dt>Total</dt><dd>$1,240.00</dd></div><div><dt>Due</dt><dd>Jan 15</dd></div></dl>
            <p class="mk-done">Entered in accounting</p>
          </div>
          <figcaption>Invoices</figcaption>
        </figure>
        <figure class="mock">
          <div class="mock-ui">
            <p class="mk-k"><span class="mk-live"></span>Monday report</p>
            <div class="mk-bars" aria-hidden="true"><i style="--h:45%"></i><i style="--h:62%"></i><i style="--h:54%"></i><i style="--h:78%"></i><i style="--h:70%"></i><i style="--h:88%"></i></div>
            <p class="mk-done">Sent to the team</p>
          </div>
          <figcaption>Reports</figcaption>
        </figure>"""


def agent_sections(p):
    if not p.get("agent_demo"):
        return ""
    return f"""  <section class="section section-tight" id="examples">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">What they do</p>
        <h2>Agents at work<span class="sq" aria-hidden="true"></span></h2>
      </div>
      <div class="mocks">
{MOCKS}
      </div>
      <p class="samples-note">Illustrations. Names and numbers are made up.</p>
    </div>
  </section>

  <section class="section section-tight" id="how">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">How it works</p>
        <h2>Something happens. The agent handles it.<span class="sq" aria-hidden="true"></span></h2>
      </div>
      <ol class="flow">
        <li><p class="flow-k">Trigger</p><h3>A call, email, form or file arrives</h3></li>
        <li><p class="flow-k">Agent</p><h3>Reads it, decides, takes action</h3></li>
        <li><p class="flow-k">Result</p><h3>Booked, filed or followed up, and your team is told</h3></li>
      </ol>
    </div>
  </section>

"""


SPEED_ROWS = [("Priya", "Bathroom", "Warm", "Follow-up day 3"), ("Marc", "Basement", "Hot", "Booked Fri 9:00 am"), ("Dana", "Kitchen", "Cold", "Nurture list")]


def speed_section(p):
    if not p.get("agent_demo"):
        return ""
    rows = "".join(f'<li><span class="sl-who">{e(n)}<small>{e(s)}</small></span><span class="sl-tag sl-{t.lower()}">{e(t)}</span><span class="sl-st">{e(st)}</span></li>' for n, s, t, st in SPEED_ROWS)
    return f"""  <section class="section section-mist section-tight" id="speed-to-lead">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Speed to lead</p>
        <h2>Every new lead gets a text in seconds<span class="sq" aria-hidden="true"></span></h2>
      </div>
      <div class="sl" id="speedDemo">
        <div class="sl-col">
          <p class="sl-k"><span>1</span>Lead comes in</p>
          <form class="sl-card sl-form" id="slForm" autocomplete="off">
            <p class="sl-biz">Ridgeline Renovations<small>Free estimate</small></p>
            <label>First name<input id="slName" type="text" maxlength="20" value="Sam"></label>
            <label>Project<select id="slProj"><option>Kitchen</option><option>Bathroom</option><option>Basement</option></select></label>
            <button class="btn btn-mint" type="submit">Request estimate</button>
          </form>
        </div>
        <div class="sl-col">
          <p class="sl-k"><span>2</span>AI texts and qualifies</p>
          <div class="sl-phone">
            <div class="sl-phone-top"><span class="sl-avatar" aria-hidden="true">R</span><p>Ridgeline Renovations<small id="slTimer">Waiting for a lead</small></p></div>
            <div class="sl-sms" id="slSms" aria-live="polite"><p class="sl-empty">Fill in the form to start.</p></div>
            <div class="sl-opts" id="slOpts"></div>
          </div>
        </div>
        <div class="sl-col">
          <p class="sl-k"><span>3</span>Owner sees it all</p>
          <div class="sl-card sl-dash">
            <p class="sl-alert" id="slAlert" hidden></p>
            <p class="sl-dash-h">New leads<small>Today</small></p>
            <ul class="sl-rows" id="slRows">{rows}</ul>
          </div>
        </div>
      </div>
      <p class="samples-note">Try it. Scripted demo for a fictional business. Nothing is sent.</p>
    </div>
  </section>

"""

DAY_BEFORE = [("Inbox", "148 unread"), ("Orders", "Copied into a spreadsheet by hand"), ("Invoices", "6 unpaid, chased one by one"),
              ("Calls", "4 missed after hours"), ("Report", "Friday afternoon, from scratch")]
DAY_AFTER = [("Inbox", "Sorted. 12 need you"), ("Orders", "Synced to your books automatically"), ("Invoices", "Reminders sent"),
             ("Calls", "Answered and booked"), ("Report", "Ready in your inbox")]
INDUSTRIES = [
  ("Clinic", ["Calls answered and appointments booked after hours", "Intake forms turned into patient records", "Reminders that cut no-shows"]),
  ("Retail", ["Orders, stock and accounting kept in sync", "Product questions answered on chat", "A weekly sales summary in your inbox"]),
  ("Trades", ["Calls and texts turned into booked quotes", "Quotes drafted from photos and notes", "Unpaid invoices chased automatically"]),
  ("Real estate", ["Every listing inquiry answered in minutes", "Listing descriptions and posts drafted", "CRM updated after every showing"]),
  ("Restaurant", ["Reservations and FAQs handled by chat", "Supplier invoices and food costs tracked", "Reviews answered in your voice"]),
  ("Agency", ["Client reports pulled together automatically", "Briefs, copy and first drafts written faster", "Requests and approvals routed across tools"]),
]
TOOLS = ["Gmail", "Google Sheets", "Microsoft 365", "Shopify", "QuickBooks", "HubSpot", "Slack"]


def integration_sections(p):
    if not p.get("integration_demo"):
        return ""
    def day(rows, after):
        lis = "".join(f'<li><span class="day-k">{e(k)}</span><span class="day-v">{e(v)}</span></li>' for k, v in rows)
        tag = "With AI" if after else "Today"
        return f'<div class="day {"day-after" if after else "day-before"}"><p class="day-head"><span>Monday, 9:00 am</span><span class="day-tag">{tag}</span></p><ul>{lis}</ul></div>'
    tabs = "".join(f'<button type="button" role="tab" class="ind-tab" id="ind-t{i}" aria-controls="ind-p{i}" aria-selected="{"true" if i == 0 else "false"}">{e(n)}</button>' for i, (n, _) in enumerate(INDUSTRIES))
    panels = "".join(f'<ul class="ind-panel" role="tabpanel" id="ind-p{i}" aria-labelledby="ind-t{i}"{"" if i == 0 else " hidden"}>' + "".join(f"<li>{e(x)}</li>" for x in ideas) + "</ul>" for i, (_, ideas) in enumerate(INDUSTRIES))
    tools = "".join(f"<li>{e(t)}</li>" for t in TOOLS)
    return f"""  <section class="section section-tight" id="before-after">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Before and after</p>
        <h2>The same Monday, with AI built in<span class="sq" aria-hidden="true"></span></h2>
      </div>
      <div class="ba" style="--pos:50%">
        {day(DAY_BEFORE, False)}
        {day(DAY_AFTER, True)}
        <span class="ba-line" aria-hidden="true"></span>
        <input class="ba-range" type="range" min="0" max="100" value="50" aria-label="Drag to compare a workday before and after AI">
      </div>
      <p class="samples-note">Drag to compare. Illustration.</p>
    </div>
  </section>

  <section class="section section-mist section-tight" id="industries">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Any industry</p>
        <h2>Pick yours<span class="sq" aria-hidden="true"></span></h2>
      </div>
      <div class="ind">
        <div class="ind-tabs" role="tablist" aria-label="Industries">{tabs}</div>
        {panels}
      </div>
    </div>
  </section>

  <section class="section section-tight" id="tools">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Works with your tools</p>
        <h2>No new software to learn<span class="sq" aria-hidden="true"></span></h2>
      </div>
      <ul class="tool-row">{tools}<li>and more</li></ul>
      <p class="samples-note">Product names belong to their owners.</p>
    </div>
  </section>

  <section class="section section-mist section-tight" id="how">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">How it works</p>
        <h2>Audit. Build. Support.<span class="sq" aria-hidden="true"></span></h2>
      </div>
      <ol class="flow">
        <li><p class="flow-k">Audit</p><h3>We find where AI saves you the most time</h3></li>
        <li><p class="flow-k">Build</p><h3>We build it into the tools you already use</h3></li>
        <li><p class="flow-k">Support</p><h3>We train your team and keep it running</h3></li>
      </ol>
    </div>
  </section>

"""


def monthly_section(p):
    items = p.get("monthly")
    if not items:
        return ""
    lis = "\n".join(f"          <li>{e(m)}</li>" for m in items[:5])
    return f"""  <section class="section section-tight">
    <div class="wrap fit-inner">
      <div class="section-head">
        <p class="eyebrow">Monthly plan</p>
        <h2>{e(p['monthly_h2'])}<span class="sq" aria-hidden="true"></span></h2>
      </div>
      <div>
        <ul class="fit">
{lis}
        </ul>
        <p class="fit-note">Sized to you after a free consultation.</p>
      </div>
    </div>
  </section>

"""


def crumb_parent(p):
    if not p.get("parent"):
        return ""
    par = BY_SLUG[p["parent"]]
    return f'<a href="/{par["slug"]}/">{e(par["nav"])}</a><span aria-hidden="true">/</span>'


def hub_section(p):
    if not p.get("hub"):
        return ""
    links = "\n".join(f"""        <a class="rel" href="/{r}/"><span class="rel-k">{e(BY_SLUG[r]['eyebrow'])}</span><span class="rel-t">{e(BY_SLUG[r]['h1'])}</span></a>""" for r in p["hub"])
    return f"""  <section class="section section-mist section-tight">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Marketing services</p>
        <h2>{e(p.get('hub_h2', 'Explore each service'))}<span class="sq" aria-hidden="true"></span></h2>
      </div>
      <div class="rels">
{links}
      </div>
    </div>
  </section>

"""


def page(p):
    url = f"{SITE}/{p['slug']}/"
    inc = "\n".join(f"""        <li class="inc"><h3>{e(t)}</h3><p>{e(d)}</p></li>""" for t, d in p["included"])
    included_block = f"""  <section class="section section-tight">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">What's included</p>
        <h2>{e(p.get('included_h2', 'What we do for you'))}<span class="sq" aria-hidden="true"></span></h2>
      </div>
      <ul class="incs">
{inc}
      </ul>
    </div>
  </section>

"""
    inc = "\n".join(f"""        <li class="inc"><h3>{e(t)}</h3><p>{e(d)}</p></li>""" for t, d in p["included"])
    fit = "\n".join(f"          <li>{e(f)}</li>" for f in p["fit"])
    faqs = "\n".join(f"""        <details class="faq-item">
          <summary>{e(q)}</summary>
          <p>{e(a)}</p>
        </details>""" for q, a in p["faqs"][:MAX_FAQS])
    steps = "\n".join(f"""        <li><span class="step-n">{i:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>""" for i, (t, d) in enumerate(p.get("steps", DEFAULT_STEPS), 1))
    rel = "\n".join(f"""        <a class="rel" href="/{r}/"><span class="rel-k">{e(BY_SLUG[r]['eyebrow'])}</span><span class="rel-t">{e(BY_SLUG[r]['h1'])}</span></a>""" for r in p["related"])
    return f"""<!doctype html>
<html lang="en-CA">
<head>
{HEAD_COMMON}
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Market Studio">
<meta property="og:locale" content="en_CA">
<meta property="og:title" content="{e(p['title'])}">
<meta property="og:description" content="{e(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/brand/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
{schema(p)}
</script>
</head>
<body>

{header()}

<main id="top">
  <section class="page-hero{' page-hero-media' if p.get('hero_clip') else ''}{' page-hero-media page-hero-demo' if p.get('agent_demo') else ''}">
    <div class="wrap">
{'      <div class="hero-text">' + chr(10) if p.get('hero_clip') or p.get('agent_demo') else ''}      <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span>{crumb_parent(p)}<span aria-current="page">{e(p['nav'])}</span></nav>
      <p class="eyebrow">{e(p['eyebrow'])}</p>
      <h1>{e(p['h1'])}<span class="sq" aria-hidden="true"></span></h1>
      <p class="lede">{e(SHORT_LEDE[p['slug']])}</p>
      <div class="hero-ctas">
        <a href="#contact" class="btn">{e(p.get('cta', 'Book a free marketing audit'))}</a>
        <a href="tel:+16473131074" class="btn btn-ghost">Call (647) 313-1074</a>
      </div>
{'      </div>' + chr(10) if p.get('hero_clip') or p.get('agent_demo') else ''}{hero_media(p)}{chat_demo(p)}    </div>
  </section>

{work_section(p)}{agent_sections(p)}{speed_section(p)}{integration_sections(p)}{samples_section(p)}{demos_section(p)}{local_section(p)}{'' if p.get('agent_demo') or p.get('integration_demo') else included_block}{monthly_section(p)}{hub_section(p)}  <section class="section section-tight" id="faq">
    <div class="wrap faq-inner">
      <div class="section-head">
        <p class="eyebrow">Questions</p>
        <h2>Frequently asked questions<span class="sq" aria-hidden="true"></span></h2>
      </div>
      <div class="faq">
{faqs}
      </div>
    </div>
  </section>

  <section class="section section-tight">
    <div class="wrap">
      <div class="section-head">
        <p class="eyebrow">Related</p>
        <h2>Often paired with<span class="sq" aria-hidden="true"></span></h2>
      </div>
      <div class="rels">
{rel}
      </div>
    </div>
  </section>

  {contact(p['form'], p.get('contact_h2', 'Book a free consultation' if p.get('cta') else 'Get a free marketing audit'), p.get('contact_blurb', 'Tell us what you need. We reply within one business day.'))}
</main>

{footer(p['slug'])}

<script src="/script.js" defer></script>
{'<script src="/assets/agent-demo.js" defer></script>' + chr(10) + '<script src="/assets/speed-to-lead.js" defer></script>' + chr(10) if p.get('agent_demo') else ''}{'<script src="/assets/ai-integration.js" defer></script>' + chr(10) if p.get('integration_demo') else ''}</body>
</html>
"""


def sitemap():
    urls = [(SITE + "/", "1.0")] + [(f"{SITE}/{p['slug']}/", "0.8") for p in PAGES] + [(SITE + "/privacy.html", "0.2")]
    body = "\n".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>" for u, pr in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}\n</urlset>\n'


if __name__ == "__main__":
    for p in PAGES:
        assert p["form"] in FORM_OPTIONS, (p["slug"], p["form"])
        assert all(r in BY_SLUG for r in p["related"] + p.get("hub", []) + ([p["parent"]] if p.get("parent") else [])), p["slug"]
    for p in PAGES:
        os.makedirs(p["slug"], exist_ok=True)
        with open(os.path.join(p["slug"], "index.html"), "w") as f:
            f.write(page(p))
    with open("sitemap.xml", "w") as f:
        f.write(sitemap())
    # Home page visual strip
    with open("index.html") as f:
        home = f.read()
    a, b = home.index("  <!-- WORK -->"), home.index("  <!-- /WORK -->\n\n") + len("  <!-- /WORK -->\n\n")
    with open("index.html", "w") as f:
        f.write(home[:a] + home_work_section() + home[b:])
    print("built", len(PAGES), "pages + sitemap.xml")
