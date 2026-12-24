# Cybersecurity audit page (LT). All prices of the page are in this file.
# Executed after the other content files.
T["nav"]["security"] = "Kibernetinio saugumo auditas"
T["slugs"]["security"] = "kibernetinio-saugumo-auditas.html"
T["home"]["svc"].append(("security", "Kibernetinio saugumo auditas", "Svetainių, API, tinklų ir debesijos įsilaužimo testavimas su aiškiu planu, ką taisyti pirmiausia."))

T["pages"]["security"] = {
    "title": "Kibernetinio saugumo auditas ir testavimas | BoostLab",
    "desc": "Kibernetinio saugumo auditas verslui: rankinis svetainių, API, tinklų ir AWS įsilaužimo testavimas. Aiški ataskaita ir taisymo planas. Nuo €2,300.",
    "crumb": "Kibernetinio saugumo auditas",
    "h1": "Kibernetinio saugumo auditas <span class=\"acc\">jūsų verslui</span>",
    "lead": "Tikriname jūsų svetainę, API, serverius ir vidinį tinklą taip, kaip tai darytų įsilaužėlis. Gaunate ataskaitą: ką radome, kiek tai pavojinga ir ką taisyti pirmiausia.",
    "stats": [
        ("€2,300", "auditas nuo"),
        ("3-5", "dienos, išorinis tinklas"),
        ("6", "tikrinamos sritys"),
    ],
    "feat_title": "Ką <span class=\"acc\">tikriname</span>",
    "feats": [
        ("Svetainės ir žiniatinklio programos", "Rankiniu būdu tikriname prisijungimą, prieigos teises, sesijas, injekcijas ir verslo logiką: viską, kuo galėtų pasinaudoti lankytojas ar klientas.", "€3,000"),
        ("API", "Prieigos taškai, autentifikavimas, prieigos teisės, jautrių duomenų nutekėjimas ir verslo logikos klaidos.", "€3,000"),
        ("Išorinis tinklas", "Viskas, kas matoma iš interneto: serveriai, atviros paslaugos, tinklo perimetras ir galimi keliai į vidų.", "€2,300"),
        ("Vidinis tinklas", "Ką galėtų padaryti įsilaužėlis, jau patekęs į vidų: tinklo segmentavimas, pažeidžiamos paslaugos, papildomų teisių gavimas ir judėjimas tarp sistemų.", "€3,800"),
        ("Active Directory", "Domeno saugumas, prisijungimo mechanizmai, prieigos teisės ir keliai, vedantys į viso domeno perėmimą.", "€4,500"),
        ("AWS debesija", "IAM teisės, viešai pasiekiami ištekliai, konfigūravimo klaidos ir rizikos tarp paskyrų.", "€3,800"),
    ],
    "price_table": {
        "title": "Kainos ir terminai",
        "note": "Kainos orientacinės, į jas įeina testavimas ir ataskaita. Tikslią kainą ir terminus pasakome po trumpo pokalbio. Pakartotinis patikrinimas po pataisymų užsakomas atskirai.",
        "rows": [
            ("Išorinis tinklas", "3-5 d.", "€2,300-3,800"),
            ("Vidinis tinklas", "5-8 d.", "€3,800-6,000"),
            ("Active Directory", "6-10 d.", "€4,500-7,500"),
            ("Žiniatinklio programa, standartinis patikrinimas", "4-5 d.", "€3,000-3,800"),
            ("Žiniatinklio programa, išplėstinis patikrinimas", "6-10 d.", "€4,500-7,500"),
            ("API", "4-7 d.", "€3,000-5,300"),
            ("Žiniatinklio programa ir API", "6-10 d.", "€4,500-7,500"),
            ("AWS debesija", "5-10 d.", "€3,800-7,500"),
            ("Vidinis tinklas ir Active Directory", "8-12 d.", "€6,000-9,000"),
            ("Visapusis patikrinimas: programos, tinklai ir debesija", "10+ d.", "nuo €7,500"),
            ("Pakartotinis patikrinimas po pataisymų", "1-3 d.", "€800-2,300"),
        ],
    },
    "deliver": {
        "title": "Ką gaunate",
        "lead": "Du dokumentai viename: trumpa santrauka vadovybei ir techninės detalės programuotojams.",
        "points": [
            "Užduoties suderinimas ir testavimo planas",
            "Rankinis testavimas, padedant automatiniams įrankiams",
            "Kiekvienas pažeidžiamumas patvirtintas, o ne tik paimtas iš skenerio",
            "Pavojingumo įvertinimas (pagal CVSS, kur taikoma)",
            "Santrauka vadovybei",
            "Išsami techninė ataskaita",
            "Kiekvieno radinio įrodymai",
            "Poveikis jūsų verslui",
            "Taisymo rekomendacijos",
            "Rezultatų pristatymas ir atsakymai į klausimus",
        ],
    },
    "steps": [
        ("Pokalbis", "Išsiaiškiname, ką turite ir kas jums kelia nerimą, ir sutariame, ką tikrinsime."),
        ("Raštiškas leidimas", "Pasirašote leidimą ir taisykles: kurias sistemas, kada ir kaip testuojame."),
        ("Testavimas", "Specialistas sistemas tikrina rankiniu būdu, automatiniai įrankiai tik padeda."),
        ("Ataskaita ir aptarimas", "Gaunate ataskaitą, kartu ją peržiūrime ir atsakome į klausimus."),
    ],
    "seo": [
        ("Kada verslui reikia saugumo audito", "Prieš paleidžiant naują svetainę, parduotuvę ar platformą, po didelio atnaujinimo, kai saugote klientų duomenis ar priimate mokėjimus ir kai partneris ar didelis klientas prašo patvirtinti saugumą. Auditas parodo tikrus įsilaužimo kelius, o ne teorinių rizikų sąrašą."),
        ("Black-box, grey-box ar white-box", "Black-box: testuotojas žino tik tai, ką žino bet kuris pašalinis. Grey-box: jis turi įprastą naudotojo paskyrą ir tikrina, ką galėtų padaryti klientas ar darbuotojas. White-box: jis turi prieigą prie dokumentacijos arba kodo. Padėsime pasirinkti variantą pagal jūsų tikslą ir biudžetą. Dirbame pagal OWASP, PTES ir NIST SP 800-115 metodikas."),
        ("Galime patys ištaisyti tai, ką radome", "BoostLab kuria svetaines, CRM sistemas ir platformas, todėl po audito mūsų programuotojai gali pašalinti spragas. Ataskaitą galite perduoti ir savo komandai. Po pataisymų atliekame pakartotinį patikrinimą ir patvirtiname, kad spragos pašalintos."),
    ],
    "faq": [
        ("Kiek kainuoja kibernetinio saugumo auditas?", "Išorinio tinklo patikrinimas kainuoja nuo €2,300, žiniatinklio programos arba API - nuo €3,000, visapusis patikrinimas - nuo €7,500. Tiksli kaina priklauso nuo sistemų skaičiaus ir sudėtingumo, ją pasakome po trumpo pokalbio."),
        ("Kiek laiko tai trunka?", "Dauguma patikrinimų trunka nuo 3 iki 10 dienų, vidinis tinklas kartu su Active Directory - 8-12 dienų. Visapusis patikrinimas trunka nuo 10 dienų."),
        ("Kas atlieka testavimą?", "Įsilaužimo testavimo specialistas. Jis tikrina rankiniu būdu ir patvirtina kiekvieną pažeidžiamumą, todėl ataskaitoje nėra skenerio spėjimų."),
        ("Ko reikia iš mūsų?", "Raštiško sistemų savininko leidimo ir sąrašo, ką tikrinsime. Grey-box testui dar reikia testinės paskyros. Be raštiško leidimo nieko netestuojame."),
        ("Ar mūsų informacija saugi?", "Taip. Visi radiniai ir kliento informacija yra griežtai konfidencialūs."),
        ("Kaip vyksta apmokėjimas?", "50 % patvirtinus užsakymą ir 50 % pateikus galutinę ataskaitą."),
    ],
    "posts": [],
    "cta": {"title": "Sužinokite, kur<br>esate <span class=\"acc\">pažeidžiami</span>", "lead": "Parašykite, ką reikia patikrinti: svetainę, API, serverius ar vidinį tinklą. Per 24 valandas gausite nemokamą konsultaciją ir preliminarų įvertinimą."},
}
