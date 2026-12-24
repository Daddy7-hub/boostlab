# Search wording (EN): page titles and H1s follow what people really type into Google (Google suggestions for
# Estonia, Latvia and Lithuania, December 2026). Executed last, so it overrides the other content files.

T["home"].update({'title': 'Web Development in Tallinn, CRM & Platforms | BoostLab'})
T["pages"]["web"].update({'title': 'Web Design & Development in Estonia from €700 | BoostLab', 'h1': 'Web design <span class="acc">& development</span>'})
T["pages"]["ads"].update({'title': 'Google Ads & Facebook Ads Agency in Estonia | BoostLab', 'h1': 'Google and Facebook ads that <span class="acc">pay back</span>'})
T["pricing"].update({'title': 'Website Cost, CRM & App Prices | BoostLab', 'h1': 'Website, CRM and app <span class="acc">prices</span>'})
T["pages"]["web"]["seo"] += [
    ('What a website costs in Estonia, Latvia and Lithuania', 'A landing page starts at €700, a business website at €1,700, an online store at €3,500 and a web platform at €4,500. The price depends on the number of pages, languages, design and integrations such as payments, bookings or accounting. After a short call you get a fixed quote, and we design a free mockup before you decide.'),
    ('Web design in Tallinn, Riga and Vilnius', 'Our studio is in Tallinn. With companies in Riga, Vilnius, Kaunas and Tartu we work remotely: a video call, a clickable prototype, WhatsApp and email. The website can speak Estonian, Latvian, Lithuanian, Russian and English, each version ready for Google.'),
]

# Search Console, December 2026: already shown for "website cost estonia" and "estonia company for ecommerce cost"
T["blog"]["posts"]["website-cost"].update(title="Website Cost in Estonia: Prices from €700 | BoostLab")
T["blog"]["posts"]["ecommerce-cost"].update(title="E-commerce Website Cost in Estonia, from €3,500 | BoostLab")
T["blog"]["posts"]["website-cost"]["body"] = "<p><strong>Short answer:</strong> with BoostLab, a website in Estonia costs from €700 for a landing page, from €1,700 for a business website, from €3,500 for an online store and from €4,500 for a web platform or CRM.</p>\n" + T["blog"]["posts"]["website-cost"]["body"]
T["blog"]["posts"]["ecommerce-cost"]["body"] = "<p><strong>Short answer:</strong> with BoostLab, an Estonian web development company, an e-commerce website costs from €3,500 and is ready in 3-5 weeks. Hosting, payment fees, shipping and advertising are paid separately.</p>\n" + T["blog"]["posts"]["ecommerce-cost"]["body"]
