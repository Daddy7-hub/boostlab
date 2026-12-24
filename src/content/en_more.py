# SEO + AI search, website support, company facts (EN). Executed after the other pages, before en_keywords.py.
T["ui"]["about_nav"] = "About BoostLab"
T["nav"].update({"seo": "SEO & AI search", "support": "Website support"})
T["slugs"].update({"seo": "seo-services.html", "support": "website-maintenance.html", "about": "about.html"})
T["home"]["svc"].append(("seo", "SEO & AI search", "We help your company get found in Google and in the answers of ChatGPT, Gemini and Perplexity."))
T["pages"]["seo"] = {
    "title": "SEO Services in Estonia & the Baltics, AI Search | BoostLab", "crumb": "SEO & AI search",
    "desc": "SEO services in Estonia, Latvia and Lithuania: technical SEO, keywords, content, Google Business Profile and visibility in ChatGPT and Google AI.",
    "h1": "SEO services for Google <span class=\"acc\">and AI search</span>",
    "lead": "People look for companies in Google and, more and more often, ask ChatGPT, Gemini or Perplexity. We prepare your website so that both can find it, understand it and recommend it.",
    "stats": [("5", "languages we optimise in"), ("3", "Baltic markets"), ("Free", "first website check")],
    "feat_title": "What SEO <span class=\"acc\">includes</span>",
    "feats": [
        ("Technical SEO", "Indexing, speed, mobile version, redirects, sitemap, hreflang and errors that stop Google from reading the site.", ""),
        ("Keywords", "Real searches of your customers in each country and language, matched to pages, including price and city searches.", ""),
        ("Pages and texts", "Service, price and industry pages that answer the question, plus articles your customers actually look for.", ""),
        ("AI search", "Clear facts, direct answers and structured data, so ChatGPT, Gemini, Perplexity and Copilot can quote your company correctly.", ""),
        ("Local search", "Google Business Profile, address, reviews and local directories, so nearby customers find you on the map.", ""),
        ("Links and report", "Mentions on relevant websites and a monthly report: positions, visits, requests and the next steps.", ""),
    ],
    "seo": [
        ("How much do SEO services cost?", "The price depends on the size of the website, the number of languages and the competition in your field. We check the website for free, show what holds it back and name a fixed price for the first stage. Basic SEO is already included in every website we build."),
        ("How to appear in ChatGPT and Google AI answers", "AI search takes facts from pages it can open and trust. What helps: direct answers to questions, visible prices and terms, correct company details, structured data, mentions on other websites and good positions in normal search. There is no button that puts a company into an AI answer, but these steps raise the chance of being mentioned."),
        ("How long does SEO take?", "Narrow searches usually move in 1-3 months, competitive ones in 6 months or more. Nobody can honestly guarantee first place in Google. If you need customers this week, we start Google Ads alongside SEO."),
    ],
    "faq": [
        ("What is SEO?", "SEO is the work that helps a website appear higher in unpaid search results: technical quality, useful pages, correct keywords and trust from other websites."),
        ("Do you guarantee first place in Google?", "No. Nobody controls Google's results. We agree on the work, show the positions every month and explain what changed."),
        ("SEO or Google Ads?", "Ads bring visitors from the first day but stop when the budget stops. SEO grows slowly and keeps working. New companies usually start with ads and build SEO in parallel."),
        ("Which languages do you work with?", "Estonian, Latvian, Lithuanian, Russian and English. Each version gets its own keywords, not a word-for-word translation."),
    ],
    "posts": ["seo-checklist", "redesign-without-seo-loss"],
}
T["pages"]["support"] = {
    "title": "Website Maintenance, Support & Redesign | BoostLab", "crumb": "Website support",
    "desc": "Website maintenance and redesign in Estonia, Latvia and Lithuania: updates, backups, security, fixes, new pages and a modern design without losing Google.",
    "h1": "Website maintenance <span class=\"acc\">and redesign</span>",
    "lead": "We look after your website so that it works, loads fast and stays safe. If it looks outdated, we redesign it and keep your Google positions.",
    "stats": [("24/7", "monitoring"), ("5", "languages"), ("Free", "design mockup before you decide")],
    "feat_title": "What we <span class=\"acc\">take care of</span>",
    "feats": [
        ("Updates and backups", "System, plugins and server are updated, and copies of the website are stored separately.", ""),
        ("Security", "Protection from hacking, SSL, access rights and a check after every serious update.", ""),
        ("Fixes and changes", "Texts, photos, prices, new pages, forms and anything that has stopped working.", ""),
        ("Speed", "We find what slows the website down: images, scripts, hosting, and put it right.", ""),
        ("Redesign", "A new design and structure with redirects from old addresses, so visitors and positions are not lost.", "€700"),
        ("Moving the website", "Transfer to new hosting, a new domain or a new system with a check after the move.", ""),
    ],
    "seo": [
        ("How much does website maintenance cost?", "It depends on the system, the size of the website and how often you need changes. We look at the website for free and offer either a monthly plan or payment for work done. A redesign starts at €700 for a landing page and €1,700 for a business website."),
        ("We also take websites made by others", "WordPress, Shopify, a custom system or an old website whose developer has disappeared: we first check the code, access and backups, tell you honestly what is worth fixing and what is cheaper to rebuild, and only then start work."),
    ],
    "faq": [
        ("Can you support a website you did not build?", "Yes. We start with a check of access, code and backups and then name the price."),
        ("Will the website disappear from Google after a redesign?", "Not if it is done properly. We keep the pages that bring visitors, set up redirects and watch Search Console after launch."),
        ("What do I need to start?", "A link to the website and a few words about what bothers you. Access is needed only after we agree on the work."),
    ],
    "posts": ["redesign-without-seo-loss", "website-cost"],
}
T["pages"]["about"] = {
    "title": "About BoostLab: Facts, Services, Prices | Tallinn", "crumb": "About BoostLab", "img": "process",
    "desc": "BoostLab is a web development studio in Tallinn run by FANARI OÜ. Services, starting prices, timelines, countries, languages and contacts in one place.",
    "h1": "BoostLab, a web development studio <span class=\"acc\">in Tallinn</span>",
    "lead": "BoostLab builds websites, online stores, CRM systems, platforms and mobile apps for businesses in Estonia, Latvia and Lithuania, and helps them find customers through SEO, ads and B2B outreach.",
    "stats": [("200+", "websites a year"), ("5", "website languages"), ("€700", "websites from")],
    "feat_title": "Our own <span class=\"acc\">projects</span>",
    "feats": [
        ("BalticLeads", "Our B2B platform with 1.4M companies from Estonia, Latvia, Lithuania and Finland, AI search and email campaigns: balticleads.ee.", ""),
        ("RentMe", "Our international rental marketplace for transport, places to stay and things: rentme.rent. In development.", ""),
        ("AFTER", "An event platform with ticket sales, QR check-in and a guest CRM: after.ee.", ""),
    ],
    "deliver": {"title": "Company facts", "lead": "Everything you need to check who you are dealing with.", "points": [
        "BoostLab is the brand of FANARI OÜ, an Estonian company", "Registry code 16648170", "Address: Ehitajate tee 15-20, 12612 Tallinn, Estonia",
        "Markets: Estonia, Latvia, Lithuania, Finland and the rest of Europe", "Email info@boostlab.lt", "Phone and WhatsApp +372 568 25854",
        "Quote within 24 hours, free design mockup", "Official website: boostlab.lt"]},
    "price_table": {"title": "Services, timelines and prices", "note": "Starting prices. After a short call you get a fixed quote.", "rows": [
        ("Landing page", "5-7 days", "from €700"), ("Business website", "2-3 weeks", "from €1,700"), ("Online store", "3-5 weeks", "from €3,500"),
        ("CRM system", "4-8 weeks", "from €4,500"), ("Turnkey platform", "2-4 months", "from €18,790"), ("Mobile app", "6-12 weeks", "from €4,970"),
        ("Google or Meta ads setup", "one-time", "€599"), ("Ads + SMM", "monthly", "€1,399"), ("Cybersecurity audit", "3-10 days", "from €2,300")]},
    "seo": [],
    "faq": [
        ("What is BoostLab?", "BoostLab is a web development studio in Tallinn, Estonia. It builds websites, online stores, CRM systems, platforms and mobile apps and runs SEO and advertising for companies in the Baltics."),
        ("Which countries does BoostLab work in?", "Estonia, Latvia, Lithuania, Finland and other European countries. The office is in Tallinn, other cities are served remotely."),
        ("How much does a website from BoostLab cost?", "A landing page starts at €700, a business website at €1,700 and an online store at €3,500."),
        ("How do I contact BoostLab?", "Write on WhatsApp or call +372 568 25854, or send an email to info@boostlab.lt. A quote comes within 24 hours."),
    ],
    "posts": ["how-we-work"],
}
