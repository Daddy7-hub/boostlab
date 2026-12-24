# Cybersecurity audit page (EN). All prices of the page are in this file.
# Executed after the other content files.
T["nav"]["security"] = "Cybersecurity audit"
T["slugs"]["security"] = "cybersecurity-audit.html"
T["home"]["svc"].append(("security", "Cybersecurity audit", "Penetration testing of websites, APIs, networks and cloud, with a clear plan of what to fix first."))

T["pages"]["security"] = {
    "title": "Cybersecurity Audit & Penetration Testing | BoostLab",
    "desc": "Cybersecurity audit for business: manual penetration testing of websites, APIs, networks and AWS. A clear report and fix plan. From €2,300.",
    "crumb": "Cybersecurity audit",
    "h1": "Cybersecurity audit <span class=\"acc\">for your business</span>",
    "lead": "We test your website, API, servers and internal network the way an attacker would. You get a report that shows what we found, how dangerous it is and what to fix first.",
    "stats": [
        ("€2,300", "audit from"),
        ("3-5", "days, external network"),
        ("6", "areas we test"),
    ],
    "feat_title": "What we <span class=\"acc\">test</span>",
    "feats": [
        ("Websites and web applications", "Manual testing of login, access rights, sessions, injections and business logic: everything a visitor or a customer could abuse.", "€3,000"),
        ("API", "Endpoints, authentication, access control, leaks of sensitive data and errors in business logic.", "€3,000"),
        ("External network", "Everything visible from the internet: servers, open services, the network perimeter and possible ways in.", "€2,300"),
        ("Internal network", "What an intruder could do once inside: network segmentation, vulnerable services, gaining extra rights and moving between systems.", "€3,800"),
        ("Active Directory", "Domain security, sign-in mechanisms, access rights and the paths that lead to control of the whole domain.", "€4,500"),
        ("AWS cloud", "IAM permissions, exposed resources, configuration errors and risks between accounts.", "€3,800"),
    ],
    "price_table": {
        "title": "Prices and timing",
        "note": "Prices are indicative and include testing and the report. The exact price and dates are set after a short scoping call. A retest after fixes is ordered separately.",
        "rows": [
            ("External network", "3-5 days", "€2,300-3,800"),
            ("Internal network", "5-8 days", "€3,800-6,000"),
            ("Active Directory", "6-10 days", "€4,500-7,500"),
            ("Web application, standard", "4-5 days", "€3,000-3,800"),
            ("Web application, advanced", "6-10 days", "€4,500-7,500"),
            ("API", "4-7 days", "€3,000-5,300"),
            ("Web application + API", "6-10 days", "€4,500-7,500"),
            ("AWS cloud", "5-10 days", "€3,800-7,500"),
            ("Internal network + Active Directory", "8-12 days", "€6,000-9,000"),
            ("Full-scope test: applications, networks and cloud", "10+ days", "from €7,500"),
            ("Retest after fixes", "1-3 days", "€800-2,300"),
        ],
    },
    "deliver": {
        "title": "What you get",
        "lead": "Two documents in one: a short summary for management and technical details for developers.",
        "points": [
            "Scoping and test plan",
            "Manual testing supported by automated tools",
            "Every vulnerability confirmed, not just listed by a scanner",
            "Severity rating (CVSS where applicable)",
            "Summary for management",
            "Detailed technical report",
            "Evidence for each finding",
            "Impact on your business",
            "Fix recommendations",
            "Presentation of the results and answers to questions",
        ],
    },
    "steps": [
        ("Scoping call", "We find out what you have and what worries you, and agree what will be tested."),
        ("Written permission", "You sign the permission and the rules: which systems, when and how we test."),
        ("Testing", "A specialist tests the systems by hand, with automated tools as support."),
        ("Report and debrief", "You get the report, we go through it together and answer questions."),
    ],
    "seo": [
        ("When a business needs a security audit", "It makes sense before launching a new website, shop or platform, after a major update, when you store customer data or take payments, and when a partner or a large client asks for proof of security. An audit shows real ways in, not a list of theoretical risks."),
        ("Black-box, grey-box or white-box", "Black-box: the tester knows only what any outsider knows. Grey-box: the tester has a normal user account and checks what a customer or employee could do. White-box: the tester has access to documentation or code. We help you choose the option that fits your goal and budget. The work follows OWASP, PTES and NIST SP 800-115."),
        ("We can fix what we find", "BoostLab develops websites, CRM systems and platforms, so after the audit our developers can close the gaps. You can also hand the report to your own team. After the fixes we retest and confirm that the holes are closed."),
    ],
    "faq": [
        ("How much does a cybersecurity audit cost?", "An external network test costs from €2,300, a web application or API test from €3,000, a full-scope test from €7,500. The exact price depends on the number of systems and their complexity, and we name it after a short call."),
        ("How long does it take?", "Most tests take 3 to 10 days, a combined test of the internal network and Active Directory 8 to 12 days. A full-scope test takes 10 days or more."),
        ("Who does the testing?", "A penetration testing specialist. They test by hand and confirm every vulnerability, so the report holds no guesses from a scanner."),
        ("What do you need from us?", "Written permission from the owner of the systems and a list of what to test. For a grey-box test also a test account. Without written permission we do not test anything."),
        ("Is our information safe?", "Yes. All findings and client information are strictly confidential."),
        ("How does payment work?", "50% when the order is confirmed and 50% when the final report is delivered."),
    ],
    "posts": [],
    "cta": {"title": "Find out where<br>you are <span class=\"acc\">vulnerable</span>", "lead": "Tell us what you want to test: a website, an API, servers or an internal network. Within 24 hours you get a free consultation and a rough estimate."},
}
