# Cybersecurity audit page (ET). All prices of the page are in this file.
# Executed after the other content files.
T["nav"]["security"] = "Küberturvalisuse audit"
T["slugs"]["security"] = "kuberturvalisuse-audit.html"
T["home"]["svc"].append(("security", "Küberturvalisuse audit", "Läbistustest kodulehtedele, API-dele, võrkudele ja pilvele koos selge plaaniga, mida esimesena parandada."))

T["pages"]["security"] = {
    "title": "Küberturvalisuse audit ja läbistustestimine | BoostLab",
    "desc": "Küberturvalisuse audit ettevõttele: kodulehtede, API-de, võrkude ja AWS-i käsitsi läbistustestimine. Selge aruanne ja parandusplaan. Alates €2,300.",
    "crumb": "Küberturvalisuse audit",
    "h1": "Küberturvalisuse audit <span class=\"acc\">sinu ettevõttele</span>",
    "lead": "Kontrollime sinu kodulehte, API-t, servereid ja sisevõrku nii, nagu teeks seda ründaja. Saad aruande, mis näitab, mida leidsime, kui ohtlik see on ja mida esimesena parandada.",
    "stats": [
        ("€2,300", "audit alates"),
        ("3-5", "päeva, välisvõrk"),
        ("6", "valdkonda, mida kontrollime"),
    ],
    "feat_title": "Mida me <span class=\"acc\">kontrollime</span>",
    "feats": [
        ("Kodulehed ja veebirakendused", "Kontrollime käsitsi sisselogimist, ligipääsuõigusi, seansse, süstimisründeid ja äriloogikat: kõike, mida külastaja või klient saaks kuritarvitada.", "€3,000"),
        ("API", "Otspunktid, autentimine, ligipääsuõigused, tundlike andmete lekked ja vead äriloogikas.", "€3,000"),
        ("Välisvõrk", "Kõik, mis on internetist nähtav: serverid, avatud teenused, võrgu perimeeter ja võimalikud sissepääsud.", "€2,300"),
        ("Sisevõrk", "Mida saaks sissetungija teha, kui ta on juba sees: võrgu eraldatus, haavatavad teenused, lisaõiguste saamine ja liikumine süsteemide vahel.", "€3,800"),
        ("Active Directory", "Domeeni turvalisus, sisselogimise mehhanismid, ligipääsuõigused ja teed, mis viivad kogu domeeni ülevõtmiseni.", "€4,500"),
        ("AWS-i pilv", "IAM-i õigused, avalikult ligipääsetavad ressursid, seadistusvead ja kontodevahelised riskid.", "€3,800"),
    ],
    "price_table": {
        "title": "Hinnad ja tähtajad",
        "note": "Hinnad on orienteeruvad ja sisaldavad testimist ning aruannet. Täpse hinna ja tähtaja ütleme pärast lühikest kõnet. Korduskontroll pärast parandusi tellitakse eraldi.",
        "rows": [
            ("Välisvõrk", "3-5 päeva", "€2,300-3,800"),
            ("Sisevõrk", "5-8 päeva", "€3,800-6,000"),
            ("Active Directory", "6-10 päeva", "€4,500-7,500"),
            ("Veebirakendus, tavakontroll", "4-5 päeva", "€3,000-3,800"),
            ("Veebirakendus, põhjalik kontroll", "6-10 päeva", "€4,500-7,500"),
            ("API", "4-7 päeva", "€3,000-5,300"),
            ("Veebirakendus ja API", "6-10 päeva", "€4,500-7,500"),
            ("AWS-i pilv", "5-10 päeva", "€3,800-7,500"),
            ("Sisevõrk ja Active Directory", "8-12 päeva", "€6,000-9,000"),
            ("Täiskontroll: rakendused, võrgud ja pilv", "10+ päeva", "alates €7,500"),
            ("Korduskontroll pärast parandusi", "1-3 päeva", "€800-2,300"),
        ],
    },
    "deliver": {
        "title": "Mida sa saad",
        "lead": "Kaks dokumenti ühes: lühikokkuvõte juhtkonnale ja tehnilised üksikasjad arendajatele.",
        "points": [
            "Ülesande kooskõlastamine ja testimisplaan",
            "Käsitsi testimine, mida toetavad automaatsed tööriistad",
            "Iga haavatavus on kinnitatud, mitte lihtsalt skannerist võetud",
            "Ohtlikkuse hinnang (võimalusel CVSS-i järgi)",
            "Kokkuvõte juhtkonnale",
            "Põhjalik tehniline aruanne",
            "Tõendid iga leiu kohta",
            "Mõju sinu ettevõttele",
            "Soovitused parandamiseks",
            "Tulemuste esitlus ja vastused küsimustele",
        ],
    },
    "steps": [
        ("Kõne", "Uurime, mis süsteemid sul on ja mis sulle muret teeb, ning lepime kokku, mida kontrollime."),
        ("Kirjalik luba", "Allkirjastad loa ja reeglid: milliseid süsteeme, millal ja kuidas testime."),
        ("Testimine", "Spetsialist kontrollib süsteeme käsitsi, automaatsed tööriistad on abiks."),
        ("Aruanne ja arutelu", "Saad aruande, vaatame selle koos läbi ja vastame küsimustele."),
    ],
    "seo": [
        ("Millal vajab ettevõte turvaauditit", "Enne uue kodulehe, e-poe või platvormi avamist, pärast suuremat uuendust, kui hoiad klientide andmeid või võtad vastu makseid ning siis, kui partner või suur klient küsib turvalisuse kinnitust. Audit näitab päris sissemurdmisvõimalusi, mitte teoreetiliste riskide loendit."),
        ("Black-box, grey-box või white-box", "Black-box: testija teab ainult seda, mida iga kõrvaline inimene. Grey-box: testijal on tavaline kasutajakonto ja ta kontrollib, mida saaks teha klient või töötaja. White-box: testijal on ligipääs dokumentatsioonile või koodile. Aitame valida variandi, mis sobib sinu eesmärgi ja eelarvega. Töö järgib OWASP-i, PTES-i ja NIST SP 800-115 metoodikaid."),
        ("Saame leitud vead ka parandada", "BoostLab arendab kodulehti, CRM-süsteeme ja platvorme, seega saavad meie arendajad pärast auditit haavatavused sulgeda. Aruande võid anda ka oma meeskonnale. Pärast parandusi teeme korduskontrolli ja kinnitame, et augud on suletud."),
    ],
    "faq": [
        ("Kui palju maksab küberturvalisuse audit?", "Välisvõrgu kontroll maksab alates €2,300, veebirakenduse või API kontroll alates €3,000 ja täiskontroll alates €7,500. Täpne hind sõltub süsteemide arvust ja keerukusest ning ütleme selle pärast lühikest kõnet."),
        ("Kui kaua see aega võtab?", "Enamik kontrolle võtab 3 kuni 10 päeva, sisevõrk koos Active Directoryga 8-12 päeva. Täiskontroll võtab vähemalt 10 päeva."),
        ("Kes testib?", "Läbistustestimise spetsialist. Ta testib käsitsi ja kinnitab iga haavatavuse, seega ei ole aruandes skanneri oletusi."),
        ("Mida on meilt vaja?", "Süsteemide omaniku kirjalikku luba ja nimekirja sellest, mida kontrollime. Grey-box testiks ka testkontot. Ilma kirjaliku loata me midagi ei testi."),
        ("Kas meie andmed on kaitstud?", "Jah. Kõik leiud ja kliendi info on rangelt konfidentsiaalsed."),
        ("Kuidas toimub maksmine?", "50% tellimuse kinnitamisel ja 50% lõpparuande üleandmisel."),
    ],
    "posts": [],
    "cta": {"title": "Saa teada, kus<br>sa oled <span class=\"acc\">haavatav</span>", "lead": "Kirjuta, mida on vaja kontrollida: kodulehte, API-t, servereid või sisevõrku. 24 tunni jooksul saad tasuta konsultatsiooni ja esialgse hinnangu."},
}
