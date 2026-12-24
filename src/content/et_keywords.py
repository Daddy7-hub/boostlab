# Search wording (ET): page titles and H1s follow what people really type into Google (Google suggestions for
# Estonia, Latvia and Lithuania, December 2026). Executed last, so it overrides the other content files.

T["home"].update({'title': 'Kodulehe tegemine, e-poed ja CRM süsteemid | BoostLab', 'desc': 'Kodulehe tegemine alates €700, e-poed, CRM süsteemid ja mobiilirakendused Tallinna stuudiost. Üle 200 kodulehe aastas. Tasuta hinnapakkumine 24 tunniga.'})
T["pages"]["web"].update({'title': 'Kodulehe tegemine - hind alates €700 | BoostLab', 'h1': 'Kodulehe tegemine <span class="acc">ja veebiarendus</span>'})
T["pages"]["crm"].update({'title': 'CRM süsteem ja CRM tarkvara arendus | BoostLab', 'h1': 'CRM süsteem <span class="acc">igale ärile</span>'})
T["pages"]["platforms"].update({'title': 'Broneerimissüsteem kodulehele ja platvormid | BoostLab', 'h1': 'Broneerimis&shy;süsteemid, platvormid <span class="acc">ja turuplatsid</span>'})
T["pages"]["apps"].update({'title': 'Mobiilirakenduste arendus iOS ja Android | BoostLab', 'h1': 'Mobiilirakenduste arendus <span class="acc">iOS ja Android</span>'})
T["pages"]["ads"].update({'title': 'Google ja Facebook reklaam - hind al. €599 | BoostLab', 'h1': 'Google\'i ja Facebooki reklaam, <span class="acc">mis tasub end ära</span>'})
T["pages"]["smm"].update({'title': 'Sotsiaalmeedia haldus ja turundus - hind | BoostLab', 'h1': 'Sotsiaalmeedia haldus <span class="acc">ja turundus</span>'})
T["niches"]["clinics"].update({'title': 'Broneerimissüsteem ja CRM salongile, kliinikule | BoostLab'})
T["niches"]["restaurants"].update({'title': 'Restorani koduleht ja broneerimissüsteem | BoostLab'})
T["pricing"].update({'title': 'Kodulehe tegemise hind, e-poe ja CRM-i hind | BoostLab', 'h1': 'Kodulehe, e-poe ja CRM-i <span class="acc">hinnad</span>'})
T["pages"]["web"]["seo"] += [
    ('Kodulehe tegemise hind', 'Maandumisleht maksab alates €700, ettevõtte koduleht alates €1,700, e-pood alates €3,500 ja veebiplatvorm alates €4,500. Hinda mõjutavad lehtede arv, keeled, disain ja liidestused, näiteks maksed, broneerimine või raamatupidamine. Pärast lühikest vestlust saad kindla hinna. Enne otsust teeme tasuta disainikavandi, et näeksid, mille eest maksad.'),
    ('Kodulehe tegemine Tallinnas, Tartus ja üle Eesti', 'Meie stuudio on Tallinnas. Tartu, Pärnu, Narva ja teiste linnade ettevõtetega töötame kaugteel: videokõne, klikitav prototüüp, WhatsApp ja e-post. Koduleht valmib sama kiiresti ja sama hinnaga, ükskõik kus sinu ettevõte asub.'),
]

# Search Console, December 2026: already shown for "sotsiaalmeedia haldamine" and "sotsiaalmeedia haldus"
T["pages"]["smm"].update({"title": "Sotsiaalmeedia haldamine ettevõttele, hind kuus | BoostLab",
    "desc": "Sotsiaalmeedia haldus ja haldamine ettevõttele: sisuplaan, postitused, reelsid, storyd, kommentaarid ja aruanne. Koos reklaamiga €1,399 kuus."})
T["pages"]["smm"]["seo"] += [
    ("Mida sotsiaalmeedia haldamine sisaldab?", "Sotsiaalmeedia haldamine tähendab, et me planeerime, loome ja avaldame sisu ning suhtleme sinu jälgijatega. Teeme kuu sisuplaani, tekstid, fotod, reelsid ja storyd, vastame kommentaaridele ja sõnumitele ning saadame kuu lõpus aruande. Sina kinnitad plaani enne avaldamist."),
    ("Kui palju sotsiaalmeedia haldus maksab?", "Pakett Reklaam + SMM maksab €1,399 kuus: 12 postitust, storyd ja reelsid, suhtlus jälgijatega ning Google'i ja Meta reklaamide haldus. Oma spetsialisti pakett 20+ postitusega maksab €2,500 kuus. Reklaamieelarve maksad eraldi otse platvormile."),
]
T["pages"]["smm"]["faq"] += [("Kui palju maksab sotsiaalmeedia haldamine kuus?", "Alates €1,399 kuus koos 12 postituse, storyde, reelside ja reklaamide haldusega.")]
