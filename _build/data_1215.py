# -*- coding: utf-8 -*-
"""Content for Haytham's 15 Dec 2026 lesson (Space Race 2.0 → Nile → Egypt's economy)."""

# Seconds into the recording at which Krisp's 00:00 falls (Krisp joined late).
OFFSET = 795  # 13:15 – aligned at both ends (Krisp 00:00 ≈ rec 13:13, Krisp 58:26 = rec 71:41)

LESSON_CONFIG = {
    "studentName": "Haytham",
    "lessonNumber": "Latest Lesson",
    "lessonDate": "December 15, 2026",
    "lessonSubtitle": "Space Race 2.0 • The Nile • Egypt's Economy",
    "l1FlagAndLabel": "🇪🇬 بالعربية:",
    "heroHeadingHtml": "Welcome back, Haytham — <span class=\"text-autumn-700 italic font-semibold\">Who Owns the Moon?</span> and Other Big Questions",
    "heroIntroText": "Your full transcript from 15 December 2026. Krisp missed the first part of the lesson, so the opening was recovered from the recording. From the Moon and space debris to the Nile and Egypt's economy. Hover any highlighted word for its meaning and Arabic translation.",
    "defaultSpotlightKey": "space_debris",
}

# (seconds from lesson start, title) – assigned to the first turn at/after that time
CHAPTERS = [
    (0, "Chapter I • Warm-Up: The Cairo Conference"),
    (133, "Chapter II • Would You Go to Space? Risk & the Submersible"),
    (482, "Chapter III • The New Space Race & India's Frugal Engineering"),
    (None, "Chapter IV • Who Owns Space? Laws & Loopholes"),
    (None, "Chapter V • Tutankhamun's Meteorite Dagger"),
    (None, "Chapter VI • Space Debris & a Carbon-Tax Solution"),
    (None, "Chapter VII • Policing Space, Ethics & Cloning"),
    (None, "Chapter VIII • Artemis, Mars & Budget Cuts"),
    (None, "Chapter IX • Russian Satellites & GM Crops"),
    (None, "Chapter X • Mangoes, Rice & the Nile Dam"),
    (None, "Chapter XI • Egypt's Role in Africa & Its Economy"),
    (None, "Chapter XII • Ceasefire News & Next Topic: AI Procurement"),
]
# Krisp-relative start times (sec) for chapters IV onwards
KRISP_CHAPTERS = [1 * 60 + 23, 6 * 60 + 0, 13 * 60 + 55, 18 * 60 + 14, 24 * 60 + 24, 34 * 60 + 48, 39 * 60 + 38, 49 * 60 + 48, 58 * 60 + 26]

ASR_FIXES = [
    {"find": None, "time": "08:02", "speaker": "Haytham", "wrong": "some kind of erasing", "right": "some kind of race",
     "note": "Recovered from the recording (Krisp missed the first 13 minutes)."},
    {"find": None, "time": "05:39", "speaker": "Haytham", "wrong": "a bar of shot", "right": "a parachute",
     "note": "<b>Parachute</b> /ˈpær.ə.ʃuːt/: stress on the first syllable, and the <i>ch</i> sounds like <i>sh</i>."},
    {"find": None, "time": "06:49", "speaker": "Louie", "wrong": "to create jaggery", "right": "to create jamming",
     "note": "<i>Jaggery</i> is a kind of sugar! Louie said <b>jamming</b>: blocking signals."},
    {"find": None, "time": "10:03", "speaker": "Haytham", "wrong": "fragile engineering", "right": "frugal engineering",
     "note": "<b>Frugal</b> /ˈfruː.ɡəl/ = careful with money. <i>Fragile</i> = easily broken, almost the opposite of what India's Moon mission showed!"},
    {"find": None, "time": "10:03", "speaker": "Haytham", "wrong": "a small lid", "right": "a small LED",
     "note": "<b>LED</b> is said letter by letter: /ˌel.iːˈdiː/."},
    {"find": "all the tracks they", "replace": "all the trucks, they", "time": "Krisp", "speaker": "Haytham",
     "wrong": "all the tracks", "right": "all the trucks", "note": "He was talking about vehicles on the highway with a 60 km/h speed limit, so <b>trucks</b> /trʌks/, not <i>tracks</i>."},
    {"find": "for this tracks", "replace": "for these trucks", "time": "Krisp", "speaker": "Haytham",
     "wrong": "for this tracks", "right": "for these trucks", "note": "Plural noun → <b>these</b>, not <i>this</i>."},
    {"find": "Ié, I believe", "replace": "Yes, I believe", "time": "Krisp", "speaker": "Haytham",
     "wrong": "Ié", "right": "Yes", "note": "The note-taker guessed a foreign word for a quick \"Yes\"."},
    {"find": "something like loop if there is something in the law, we could loop hole, yes, in the laws",
     "replace": "something like a loop… if there is something in the law, we call it a loophole, yes, in the laws",
     "time": "Krisp", "speaker": "Haytham", "wrong": "we could loop hole", "right": "we call it a loophole",
     "note": "<b>Loophole</b> is one word: a gap in a law that lets people avoid it. Great word to use!"},
    {"find": "it is naive but in English", "replace": "it is a knife, but in English", "time": "Krisp", "speaker": "Haytham",
     "wrong": "it is naive", "right": "it is a knife", "note": "<i>Naive</i> means innocent/inexperienced. He said <b>knife</b> (the k is silent: /naɪf/)."},
    {"find": "Tut Ankh-Amun", "replace": "Tutankhamun", "time": "Krisp", "speaker": "Haytham",
     "wrong": "Tut Ankh-Amun", "right": "Tutankhamun", "note": "Standard English spelling of the pharaoh's name."},
    {"find": "2060s studies", "replace": "2016 studies", "time": "Krisp", "speaker": "Haytham",
     "wrong": "2060s studies", "right": "2016 studies", "note": "The X-ray fluorescence study that confirmed the meteorite iron was published in <b>2016</b>."},
    {"find": "further banality", "replace": "further penalty", "time": "Krisp", "speaker": "Haytham",
     "wrong": "banality", "right": "penalty", "note": "<b>Penalty</b> /ˈpen.əl.ti/ = a fine or punishment. <i>Banality</i> means something boring and unoriginal!"},
    {"find": "apply banality on others", "replace": "apply penalties on others", "time": "Krisp", "speaker": "Haytham",
     "wrong": "apply banality", "right": "apply penalties", "note": "Same word again: <b>penalty / penalties</b>. Natural collocation: <i>impose penalties on</i>."},
    {"find": "Dramatic reaction yes", "replace": "Chain reaction, yes", "time": "Krisp", "speaker": "Haytham",
     "wrong": "Dramatic reaction", "right": "Chain reaction", "note": "He repeated Louie's phrase <b>chain reaction</b>."},
    {"find": "specific battery from different countries", "replace": "specific body from different countries", "time": "Krisp", "speaker": "Haytham",
     "wrong": "a specific battery", "right": "a specific body", "note": "A <b>body</b> here means an official organisation, e.g. <i>a regulatory body</i>."},
    {"find": "it's unpleasable", "replace": "it's unpoliceable", "time": "Krisp", "speaker": "Louie",
     "wrong": "unpleasable", "right": "unpoliceable", "note": "Louie meant it is impossible to police/control."},
    {"find": "Ja, ja, das, ja, ja, ich sah a very old documentary", "replace": "Yeah, yeah, yes, yes, I saw a very old documentary",
     "time": "Krisp", "speaker": "Haytham", "wrong": "Ja, ja, das, ja, ja, ich sah", "right": "Yeah, yeah, yes, yes, I saw",
     "note": "The note-taker briefly thought Haytham was speaking German!"},
    {"find": "protect your corpse from bugs", "replace": "protect your crops from bugs", "time": "Krisp", "speaker": "Haytham",
     "wrong": "protect your corpse", "right": "protect your crops", "note": "<b>Crops</b> /krɒps/ = plants grown for food. A <i>corpse</i> is a dead body. Watch that the vowel stays short."},
    {"find": "unstarted way", "replace": "uncoordinated way", "time": "Krisp", "speaker": "Haytham",
     "wrong": "an unstarted way", "right": "an uncoordinated way", "note": "Best guess from context: the gates were opened without coordinating with Sudan."},
    {"find": "Swiss Canal", "replace": "Suez Canal", "time": "Krisp", "speaker": "Haytham",
     "wrong": "Swiss Canal", "right": "Suez Canal", "note": "<b>Suez</b> /ˈsuː.ɪz/. The note-taker heard \"Swiss\"."},
    {"find": "Houthi in Yemen", "replace": "the Houthis in Yemen", "time": "Krisp", "speaker": "Haytham",
     "wrong": "Houthi in Yemen", "right": "the Houthis in Yemen", "note": "The group is usually written <b>the Houthis</b>."},
    {"find": "even Husi stop", "replace": "even the Houthis stop", "time": "Krisp", "speaker": "Haytham",
     "wrong": "Husi", "right": "the Houthis", "note": "Same name, misheard a second time."},
    {"find": "or Husi in Yemen", "replace": "or the Houthis in Yemen", "time": "Krisp", "speaker": "Haytham",
     "wrong": "Husi in Yemen", "right": "the Houthis in Yemen", "note": "And a third time!"},
    {"find": "We invented more in infrastructure", "replace": "We invested more in infrastructure", "time": "Krisp", "speaker": "Haytham",
     "wrong": "invented more", "right": "invested more", "note": "<b>Invest in</b> infrastructure: spend money on roads, bridges, ports."},
    {"find": "unagreement", "replace": "disagreement", "time": "Krisp", "speaker": "Haytham",
     "wrong": "unagreement", "right": "disagreement", "note": "The opposite of <i>agreement</i> is <b>disagreement</b>."},
]

VOCAB = {
    "submersible": {"re": r"\bsubmersible\b", "word": "submersible", "ipa": "/səbˈmɜː.sə.bəl/", "pos": "noun", "level": "C1", "cat": "science",
                    "def": "A small vessel that can go deep under the sea, usually for research or exploration.", "l1": "غوّاصة صغيرة للأعماق"},
    "postponement": {"re": r"\bpostpone(?:ment|d)?\b", "word": "postponement / to postpone", "ipa": "/pəʊstˈpəʊn.mənt/", "pos": "noun / verb", "level": "B2", "cat": "abstract",
                     "def": "The act of moving an event to a later time.", "l1": "تأجيل"},
    "astronaut": {"re": r"\bastronauts?\b", "word": "astronaut", "ipa": "/ˈæs.trə.nɔːt/", "pos": "noun", "level": "B1", "cat": "science",
                  "def": "A person trained to travel into space.", "l1": "رائد فضاء"},
    "frugal_engineering": {"re": r"\bfrugal engineering\b", "word": "frugal engineering", "ipa": "/ˈfruː.ɡəl ˌen.dʒɪˈnɪə.rɪŋ/", "pos": "noun phrase", "level": "C2", "cat": "industry",
                           "def": "Designing things to do the job well at the lowest possible cost; India's Moon mission is a famous example.", "l1": "الهندسة المقتصدة"},
    "feat": {"re": r"\bfeat\b", "word": "feat", "ipa": "/fiːt/", "pos": "noun", "level": "C1", "cat": "abstract",
             "def": "An impressive achievement that needs great skill or courage.", "l1": "إنجاز مذهل"},
    "parachute": {"re": r"\bparachute\b", "word": "parachute", "ipa": "/ˈpær.ə.ʃuːt/", "pos": "noun", "level": "B2", "cat": "lifestyle",
                  "def": "A large piece of cloth that lets a person fall slowly and safely from a plane.", "l1": "مظلّة هبوط"},
    "achievement": {"re": r"\bachievement\b", "word": "achievement", "ipa": "/əˈtʃiːv.mənt/", "pos": "noun", "level": "B2", "cat": "abstract",
                    "def": "Something difficult that you succeed in doing through effort.", "l1": "إنجاز"},
    "loophole": {"re": r"\bloophole\b", "word": "loophole", "ipa": "/ˈluːp.həʊl/", "pos": "noun", "level": "C1", "cat": "law",
                 "def": "A small gap or mistake in a law or rule that lets people avoid obeying it.", "l1": "ثغرة قانونية"},
    "extract": {"re": r"\bextract(?:ed|ing)?\b", "word": "to extract", "ipa": "/ɪkˈstrækt/", "pos": "verb", "level": "C1", "cat": "industry",
                "def": "To remove or take out a substance from the ground or from something else.", "l1": "يستخرج"},
    "dagger": {"re": r"\bdagger\b", "word": "dagger", "ipa": "/ˈdæɡ.ər/", "pos": "noun", "level": "B2", "cat": "history",
               "def": "A short, pointed knife used as a weapon.", "l1": "خنجر"},
    "meteorite": {"re": r"\bmeteorites?\b", "word": "meteorite", "ipa": "/ˈmiː.ti.ə.raɪt/", "pos": "noun", "level": "C1", "cat": "science",
                  "def": "A piece of rock or metal from space that has landed on Earth.", "l1": "نيزك"},
    "extraterrestrial": {"re": r"\bextraterrestrial\b", "word": "extraterrestrial", "ipa": "/ˌek.strə.təˈres.tri.əl/", "pos": "adjective", "level": "C1", "cat": "science",
                         "def": "Coming from outside the Earth.", "l1": "من خارج الأرض"},
    "satellite": {"re": r"\bsatellites?\b", "word": "satellite", "ipa": "/ˈsæt.əl.aɪt/", "pos": "noun", "level": "B2", "cat": "science",
                  "def": "A device sent into space to travel around the Earth, used for communications, TV or research.", "l1": "قمر صناعي"},
    "space_debris": {"re": r"\bspace debris\b", "word": "space debris", "ipa": "/speɪs ˈdeb.riː/", "pos": "noun phrase", "level": "C1", "cat": "science",
                     "def": "Old satellites, rocket parts and other broken objects left orbiting the Earth.", "l1": "حطام فضائي"},
    "carbon_tax": {"re": r"\bcarbon tax\b", "word": "carbon tax", "ipa": "/ˈkɑː.bən tæks/", "pos": "noun phrase", "level": "C1", "cat": "industry",
                   "def": "A tax paid on the carbon dioxide emitted when goods are produced or energy is used.", "l1": "ضريبة الكربون"},
    "deposit": {"re": r"\bdeposit\b", "word": "deposit", "ipa": "/dɪˈpɒz.ɪt/", "pos": "noun", "level": "B2", "cat": "industry",
                "def": "Money paid in advance as a guarantee, returned if you follow the agreement.", "l1": "تأمين / وديعة"},
    "chain_reaction": {"re": r"\bchain reaction\b", "word": "chain reaction", "ipa": "/ˌtʃeɪn riˈæk.ʃən/", "pos": "noun phrase", "level": "C1", "cat": "science",
                       "def": "A series of events where each one causes the next.", "l1": "تفاعل متسلسل"},
    "penalty": {"re": r"\bpenalt(?:y|ies)\b", "word": "penalty", "ipa": "/ˈpen.əl.ti/", "pos": "noun", "level": "B2", "cat": "law",
                "def": "A punishment, often a fine, for breaking a rule or agreement.", "l1": "غرامة / عقوبة"},
    "enforce": {"re": r"\benforce\b", "word": "to enforce", "ipa": "/ɪnˈfɔːs/", "pos": "verb", "level": "C1", "cat": "law",
                "def": "To make sure that people obey a law or rule.", "l1": "يفرض / يطبّق"},
    "cloning": {"re": r"\bclon(?:ing|e)\b", "word": "cloning / to clone", "ipa": "/ˈkləʊ.nɪŋ/", "pos": "noun / verb", "level": "C1", "cat": "science",
                "def": "Making an exact genetic copy of an animal or plant.", "l1": "استنساخ"},
    "exiled": {"re": r"\bexiled\b", "word": "exiled", "ipa": "/ˈek.saɪld/", "pos": "adjective", "level": "C1", "cat": "politics",
               "def": "Forced to leave your own country and live somewhere else.", "l1": "منفيّ"},
    "refuel": {"re": r"\brefuel\b", "word": "to refuel", "ipa": "/ˌriːˈfjuː.əl/", "pos": "verb", "level": "B2", "cat": "science",
               "def": "To fill a vehicle with fuel again.", "l1": "يتزوّد بالوقود"},
    "budget_cuts": {"re": r"\bbudget cuts\b", "word": "budget cuts", "ipa": "/ˈbʌdʒ.ɪt kʌts/", "pos": "noun phrase", "level": "B2", "cat": "politics",
                    "def": "Reductions in the amount of money available to spend.", "l1": "تخفيضات الميزانية"},
    "extinct": {"re": r"\bextinct\b", "word": "extinct", "ipa": "/ɪkˈstɪŋkt/", "pos": "adjective", "level": "B2", "cat": "science",
                "def": "No longer existing; all members of the species have died.", "l1": "منقرض"},
    "frontier": {"re": r"\bfrontier\b", "word": "frontier", "ipa": "/ˈfrʌn.tɪər/", "pos": "noun", "level": "C1", "cat": "abstract",
                 "def": "The limit of what is known or explored; an area that is new and not yet developed.", "l1": "آفاق جديدة / حدود المعرفة"},
    "interference": {"re": r"\binterference\b", "word": "interference", "ipa": "/ˌɪn.təˈfɪə.rəns/", "pos": "noun", "level": "C1", "cat": "science",
                     "def": "Noise or disturbance that stops a radio or electronic signal being received clearly.", "l1": "تشويش / تداخل"},
    "jamming": {"re": r"\bjamming\b", "word": "jamming (device)", "ipa": "/ˈdʒæm.ɪŋ/", "pos": "noun", "level": "C1", "cat": "politics",
                "def": "Deliberately blocking radio or communication signals.", "l1": "تشويش متعمّد"},
    "genetically_modified": {"re": r"\bgenetically modified\b", "word": "genetically modified (GM)", "ipa": "/dʒəˌnet.ɪ.kli ˈmɒd.ɪ.faɪd/", "pos": "adjective", "level": "C1", "cat": "science",
                             "def": "Having genes that scientists have changed, e.g. to resist insects.", "l1": "معدّل وراثيًا"},
    "downstream": {"re": r"\bdownstream\b", "word": "downstream (country)", "ipa": "/ˌdaʊnˈstriːm/", "pos": "adjective", "level": "C1", "cat": "politics",
                   "def": "Further along a river towards the sea; a downstream country receives the water after others.", "l1": "دولة المصبّ"},
    "unilateral": {"re": r"\bunilateral\b", "word": "unilateral", "ipa": "/ˌjuː.nɪˈlæt.ər.əl/", "pos": "adjective", "level": "C2", "cat": "politics",
                   "def": "Done by one side only, without the agreement of others.", "l1": "أحادي الجانب"},
    "mediation": {"re": r"\bmediation\b", "word": "mediation", "ipa": "/ˌmiː.diˈeɪ.ʃən/", "pos": "noun", "level": "C1", "cat": "politics",
                  "def": "When a neutral third party helps two sides settle a disagreement.", "l1": "وساطة"},
    "infrastructure": {"re": r"\binfrastructure\b", "word": "infrastructure", "ipa": "/ˈɪn.frəˌstrʌk.tʃər/", "pos": "noun", "level": "B2", "cat": "industry",
                       "def": "Basic systems a country needs: roads, bridges, ports, power and water supplies.", "l1": "بنية تحتية"},
    "rationalize": {"re": r"\brationali[sz]e\b", "word": "to rationalise", "ipa": "/ˈræʃ.ən.əl.aɪz/", "pos": "verb", "level": "C1", "cat": "industry",
                    "def": "To make spending or a system more efficient by cutting what is not needed.", "l1": "يرشّد"},
    "ceasefire": {"re": r"\bcease ?fire\b", "word": "ceasefire", "ipa": "/ˈsiːs.faɪər/", "pos": "noun", "level": "B2", "cat": "politics",
                  "def": "An agreement to stop fighting, often for a fixed period.", "l1": "وقف إطلاق النار"},
    "breach": {"re": r"\bbreach\b", "word": "to breach", "ipa": "/briːtʃ/", "pos": "verb / noun", "level": "C1", "cat": "law",
               "def": "To break an agreement, rule or law.", "l1": "يخرق / خرق"},
    "procurement": {"re": r"\bprocurement\b", "word": "procurement", "ipa": "/prəˈkjʊə.mənt/", "pos": "noun", "level": "C1", "cat": "industry",
                    "def": "The process of buying goods and services for a company or government.", "l1": "المشتريات / التوريد"},
}

STRENGTHS = [
    {"time": "Krisp 00:36", "phrase": "\"They reserved their share in this race\"",
     "note": "A vivid metaphor for India's Moon landing: small budget, but a real place in the competition."},
    {"time": "Krisp 14:25", "phrase": "\"Not junk space – the correct expression is space debris\"",
     "note": "Excellent self-correction in real time. You noticed the better term and fixed it without stopping your flow."},
    {"time": "Krisp 14:25", "phrase": "Deposit → disposal → penalty",
     "note": "Your three-stage proposal, modelled on the EU carbon tax, was clear, logical and original. That's real C1 argument structure."},
    {"time": "Krisp 39:38", "phrase": "\"We import water instead of growing rice\"",
     "note": "A sharp way to explain a complex idea (economists call it \"virtual water\")."},
    {"time": "Krisp 42:25", "phrase": "\"Downstream countries\"",
     "note": "Precise, professional term, and you checked it before using it. Exactly how diplomats and journalists talk about the Nile."},
    {"time": "Krisp 53:49", "phrase": "\"We don't have the luxury to repeat it\"",
     "note": "A very natural, native-like expression. (Also common: <i>we can't afford to repeat it</i>.)"},
]

POLISHES = [
    {"topic": "Setting foot on the Moon", "time": "Krisp 00:36",
     "said": "they make a step at the moon", "natural": "they set foot on the Moon",
     "why": "<b>Set foot on</b> is the fixed expression for arriving somewhere for the first time."},
    {"topic": "Splitting a question", "time": "Krisp 02:07",
     "said": "I can understand your question in two separate question", "natural": "I'd split your question into two parts.",
     "why": "Shorter and clearer. Also: <i>There are two parts to your question.</i>"},
    {"topic": "Arab vs Arabic", "time": "Krisp 08:32",
     "said": "the first Arabic country who have its own satellite", "natural": "the first Arab country to have its own satellite",
     "why": "<b>Arab</b> = people/countries; <b>Arabic</b> = the language. After \"the first\", use <i>to + verb</i>."},
    {"topic": "Present continuous for now", "time": "Krisp 47:49",
     "said": "everyone now talking and no one listening", "natural": "everyone is talking and no one is listening",
     "why": "Don't drop <b>is</b>. It's short, but it makes the sentence grammatical."},
    {"topic": "Describing instability", "time": "Krisp 42:25",
     "said": "matters become very loose", "natural": "things became very unstable / the situation was very fragile",
     "why": "<i>Loose</i> describes clothes or screws. For politics: <b>unstable, fragile, volatile</b>."},
    {"topic": "Fewer fillers", "time": "Throughout",
     "said": "yani… you know… yani…", "natural": "(a short silent pause) / \"Let me put it this way…\"",
     "why": "A one-second pause sounds confident. Try replacing every second \"yani\" with silence next lesson."},
]

PLACES = [
    {"meta": "Ancient Egypt × Space", "badge": "Your Fact of the Day",
     "title": "Tutankhamun's Meteorite Dagger",
     "desc": "Howard Carter found two daggers in Tutankhamun's tomb in 1925. One has an iron blade, rare and precious in Bronze-Age Egypt. A 2016 study using portable X-ray fluorescence found about 11% nickel plus cobalt, the chemical fingerprint of an iron meteorite. So ancient Egyptians were working with metal from space more than 3,300 years ago.",
     "quote": "Haytham: \"Ancient Egyptians were using material from space from more than 3,000 years ago.\"",
     "tags": ["meteorite", "dagger", "extraterrestrial"]},
    {"meta": "Your Idea", "badge": "Space Policy",
     "title": "A Space-Debris Deposit, Modelled on the Carbon Tax",
     "desc": "Kessler syndrome: if orbit gets crowded, one collision creates debris that causes more collisions, a <b>chain reaction</b> that could close parts of space. Your proposal: (1) pay a <b>deposit</b> before launch; (2) get it back if you safely dispose of the satellite; (3) pay a further <b>penalty</b> if something goes wrong. It mirrors the EU's CBAM, where exporters like your company must report the full carbon footprint of flat steel, from raw material to finished product.",
     "quote": "Haytham: \"It is responsibility of everyone… the right of the generation who will come after us.\"",
     "tags": ["space debris", "carbon tax", "deposit", "penalty"]},
    {"meta": "Egypt · Sudan · Ethiopia", "badge": "Geopolitics",
     "title": "The Nile and the Grand Ethiopian Renaissance Dam",
     "desc": "Ethiopia sees the dam as a national project for electricity. Egypt and Sudan, as <b>downstream</b> countries, want joint management rather than <b>unilateral</b> decisions. For Egypt the main risk is shortage, not flooding: the Aswan High Dam and Lake Nasser hold a strategic reserve, and surplus water can be diverted into the desert. Water limits are also why Egypt restricts rice farming and imports rice instead.",
     "quote": "Haytham: \"We are not against a nation to build a dam… but the management should be common management between Sudan, Egypt and Ethiopia.\"",
     "tags": ["downstream", "unilateral", "mediation"]},
    {"meta": "Egypt's Economy", "badge": "Three Pillars",
     "title": "Suez, Tourism & Remittances",
     "desc": "Egypt's three main sources of foreign currency are the Suez Canal, tourism, and money sent home by Egyptians working in the Gulf and Europe. All three were hit by the war in Ukraine (grain imports), Red Sea attacks on shipping, and higher energy prices. Your balanced verdict: good investment in <b>infrastructure</b>, less useful spending on the new capital, so the economy is \"moving consistently, not upward and not downward\".",
     "quote": "Haytham: \"We learnt from this mistake, but we don't have the luxury to repeat it.\"",
     "tags": ["infrastructure", "Suez Canal", "economy"]},
    {"meta": "Moon & Mars", "badge": "Exploration",
     "title": "The Moon as a Gas Station",
     "desc": "NASA's Artemis programme aims to return humans to the Moon. Water ice at the lunar South Pole could be split into oxygen and hydrogen, so ships could <b>refuel</b> on the Moon on the way to Mars. Rising costs and <b>budget cuts</b> raise the question you debated: should private companies take over? Your view moved from \"governments only\" to \"private companies, but under full government supervision\".",
     "quote": "Haytham: \"Nothing will be banned or stopped; it will be a postponement till they find the proper moment.\"",
     "tags": ["refuel", "budget cuts", "frontier"]},
    {"meta": "Next Lesson", "badge": "Coming Up",
     "title": "AI in Procurement",
     "desc": "Next time we'll talk about AI in <b>procurement</b>: what you heard at the conference in Cairo, spend analysis, supplier risk, AI in negotiations, collecting supplier carbon data for CBAM, and which decisions should always stay with a human.",
     "quote": "Louie: \"It's quite a good topic because it spans so much… especially as you went to a conference as well.\"",
     "tags": ["procurement", "AI", "next lesson"]},
]

QUIZ = [
    {"q": "1. A gap in a law that lets people avoid obeying it is a…", "options": ["loophole", "deposit", "frontier"], "correct": 0,
     "explain": "<b>Loophole</b> (C1): \"Can't own the land, but can you extract the ice? That's the loophole.\""},
    {"q": "2. What made Tutankhamun's dagger special?", "options": ["Its blade was made of meteorite iron", "It was made of pure gold", "It was found on the Moon"], "correct": 0,
     "explain": "The blade's high nickel content points to an <b>extraterrestrial</b> origin: a <b>meteorite</b>."},
    {"q": "3. Egypt and Sudan are ___ countries on the Nile.", "options": ["downstream", "upstream", "unilateral"], "correct": 0,
     "explain": "They receive the water after Ethiopia: <b>downstream</b>."},
    {"q": "4. Which word means a fine or punishment for breaking an agreement?", "options": ["penalty", "banality", "mediation"], "correct": 0,
     "explain": "<b>Penalty</b>. Krisp wrote <i>banality</i>, which means something boring!"},
    {"q": "5. In Haytham's plan, what happens before a satellite is launched?", "options": ["The company pays a deposit", "The satellite is cloned", "A ceasefire is signed"], "correct": 0,
     "explain": "Step 1 is a <b>deposit</b>, returned after safe disposal, just like the logic of the carbon tax."},
    {"q": "6. Choose the natural phrase: \"India ___ on the Moon.\"", "options": ["set foot", "made a step at", "did a step"], "correct": 0,
     "explain": "<b>Set foot on</b> is the fixed expression."},
]

STATIC_SWAPS = [
    ("B2–C2 words, UK audio & Spanish equivalents", "B1–C2 words, UK audio & Arabic translations"),
]

PROMPTS_HTML = """<!-- 3 Thoughtful Conversation Prompts -->
      <div class="sanctuary-card rounded-3xl p-6 sm:p-8 space-y-4">
        <div class="flex items-center gap-2 text-autumn-800 font-serif font-bold text-2xl">
          <i data-lucide="coffee" class="w-5 h-5 text-autumn-600"></i>
          <span>3 Thoughtful Conversation Prompts for Haytham (Next Lesson: AI in Procurement)</span>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-4 text-xs sm:text-sm">
          <div class="sanctuary-subcard rounded-2xl p-5 space-y-2 border-l-4 border-l-sage-500">
            <span class="text-[11px] font-mono uppercase text-sage-700 font-semibold">Prompt 01 • The Conference</span>
            <h4 class="font-serif font-bold text-lg text-slatewarm-900">Three Take-Aways in Two Minutes</h4>
            <p class="text-stone-600 leading-relaxed">
              What were the three most important messages about AI at your conference in Cairo? Which one was over-hyped, and which one will you actually try at work? Use <em>"The key take-away was…"</em> and <em>"To be honest, I'm not convinced that…"</em>
            </p>
          </div>
          <div class="sanctuary-subcard rounded-2xl p-5 space-y-2 border-l-4 border-l-autumn-500">
            <span class="text-[11px] font-mono uppercase text-autumn-700 font-semibold">Prompt 02 • Human vs Machine</span>
            <h4 class="font-serif font-bold text-lg text-slatewarm-900">What Would You Never Automate?</h4>
            <p class="text-stone-600 leading-relaxed">
              Spend analysis, supplier onboarding, tenders, negotiations, CBAM carbon data: which of these would you hand to an AI tomorrow, and which must always have a <em>human in the loop</em>? Give one reason for each.
            </p>
          </div>
          <div class="sanctuary-subcard rounded-2xl p-5 space-y-2 border-l-4 border-l-sage-500">
            <span class="text-[11px] font-mono uppercase text-sage-700 font-semibold">Prompt 03 • Second Conditional</span>
            <h4 class="font-serif font-bold text-lg text-slatewarm-900">If AI Ran Your Department…</h4>
            <p class="text-stone-600 leading-relaxed">
              Finish the sentence three ways: <em>"If an AI chose our suppliers, we would…"</em>. Think about price, quality, risk, and relationships with local suppliers.
            </p>
          </div>
        </div>
      </div>
"""
