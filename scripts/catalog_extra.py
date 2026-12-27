"""Extra curated items expanding ALL 27 categories of The Song to ~28-45 cards each.

Merged cleanly by scripts/build_categories.py onto catalog_data.CATEGORIES.
"""

EXTRA_ITEMS: dict[str, list[dict]] = {
    # =========================================================================
    # 1. MUZYKA FILMOWA (34 -> ~48)
    # =========================================================================
    "muzyka-filmowa": [
        {"answer": "Mroczny Rycerz", "aliases": ["The Dark Knight", "Batman"], "query": "Hans Zimmer Why So Serious Dark Knight", "match": ["dark knight", "why so serious"]},
        {"answer": "Diuna", "aliases": ["Dune"], "query": "Hans Zimmer Paul's Dream Dune", "match": ["paul's dream", "dune"]},
        {"answer": "Oppenheimer", "query": "Ludwig Goransson Can You Hear The Music Oppenheimer", "match": ["can you hear the music", "oppenheimer"]},
        {"answer": "Matrix", "aliases": ["The Matrix"], "query": "Rob Dougan Clubbed to Death Matrix", "match": ["clubbed to death"]},
        {"answer": "Avatar", "query": "Leona Lewis I See You Avatar", "match": ["i see you", "avatar"]},
        {"answer": "E.T.", "aliases": ["ET"], "query": "John Williams Flying Theme E.T.", "match": ["flying theme", "e.t."]},
        {"answer": "Superman", "query": "John Williams Main Title March Superman", "match": ["superman"]},
        {"answer": "Waleczne serce", "aliases": ["Braveheart"], "query": "James Horner Braveheart Main Title", "match": ["braveheart"]},
        {"answer": "Ostatni Mohikanin", "aliases": ["The Last of the Mohicans"], "query": "Trevor Jones Promentory Last of the Mohicans", "match": ["mohicans", "promentory"]},
        {"answer": "Requiem dla snu", "aliases": ["Requiem for a Dream"], "query": "Clint Mansell Lux Aeterna Requiem for a Dream", "match": ["lux aeterna", "requiem"]},
        {"answer": "Kevin sam w domu", "aliases": ["Home Alone"], "query": "John Williams Somewhere in My Memory Home Alone", "match": ["somewhere in my memory", "home alone"]},
        {"answer": "Grease", "query": "John Travolta Olivia Newton-John You're the One That I Want", "match": ["one that i want"]},
        {"answer": "Król Rozrywki", "aliases": ["The Greatest Showman"], "query": "Keala Settle This Is Me Greatest Showman", "match": ["this is me", "greatest showman"]},
        {"answer": "Flashdance", "query": "Irene Cara Flashdance What a Feeling", "match": ["what a feeling", "flashdance"]},
        {"answer": "Footloose", "query": "Kenny Loggins Footloose", "match": ["footloose"]},
        {"answer": "Armageddon", "query": "Aerosmith I Don't Want to Miss a Thing", "match": ["miss a thing"]},
        {"answer": "Uwierz w ducha", "aliases": ["Ghost"], "query": "The Righteous Brothers Unchained Melody", "match": ["unchained melody"]},
        {"answer": "Kill Bill", "query": "Nancy Sinatra Bang Bang My Baby Shot Me Down", "match": ["bang bang"]},
        {"answer": "Podziemny krąg", "aliases": ["Fight Club"], "query": "Pixies Where Is My Mind", "match": ["where is my mind"]},
        {"answer": "Moulin Rouge!", "aliases": ["Moulin Rouge"], "query": "Christina Aguilera Lil Kim Pink Lady Marmalade", "match": ["lady marmalade"]},
        {"answer": "Ogniem i mieczem", "query": "Krzesimir Dębski Dumka na dwa serca", "match": ["dumka na dwa serca"]},
        {"answer": "Kiler", "query": "Elektryczne Gitary Kiler", "match": ["kiler"]},
        {"answer": "Vabank", "query": "Henryk Kuźniak Vabank", "match": ["vabank"]},
        {"answer": "Pan Tadeusz", "query": "Wojciech Kilar Polonez Pan Tadeusz", "match": ["pan tadeusz"]},
        {"answer": "Mamma Mia!", "aliases": ["Mamma Mia"], "query": "ABBA Mamma Mia", "match": ["mamma mia"]},
        {"answer": "Deszczowa piosenka", "aliases": ["Singin' in the Rain"], "query": "Gene Kelly Singin in the Rain", "match": ["singin' in the rain", "singin in the rain"]},
        {"answer": "Czarnoksiężnik z Oz", "aliases": ["The Wizard of Oz"], "query": "Judy Garland Over the Rainbow", "match": ["over the rainbow"]},
        {"answer": "Śniadanie u Tiffany'ego", "aliases": ["Breakfast at Tiffany's"], "query": "Audrey Hepburn Moon River", "match": ["moon river"]},
        {"answer": "Trainspotting", "query": "Iggy Pop Lust for Life", "match": ["lust for life"]},
        {"answer": "Notting Hill", "query": "Ronan Keating When You Say Nothing at All", "match": ["when you say nothing at all"]},
    ],

    # =========================================================================
    # 2. BAJKI I ANIMACJE (24 -> ~40)
    # =========================================================================
    "bajki-disney-animacje": [
        {"answer": "Kopciuszek", "aliases": ["Cinderella"], "query": "Ilene Woods A Dream Is a Wish Your Heart Makes Cinderella", "match": ["dream is a wish", "cinderella"]},
        {"answer": "Śpiąca królewna", "aliases": ["Sleeping Beauty"], "query": "Mary Costa Once Upon a Dream Sleeping Beauty", "match": ["once upon a dream", "sleeping beauty"]},
        {"answer": "Królewna Śnieżka", "aliases": ["Snow White"], "query": "Heigh-Ho Snow White", "match": ["heigh-ho", "snow white"]},
        {"answer": "Zakochany kundel", "aliases": ["Lady and the Tramp"], "query": "Bella Notte Lady and the Tramp", "match": ["bella notte"]},
        {"answer": "Piotruś Pan", "aliases": ["Peter Pan"], "query": "You Can Fly Peter Pan", "match": ["you can fly", "peter pan"]},
        {"answer": "Arystokraci", "aliases": ["The Aristocats"], "query": "Ev'rybody Wants to Be a Cat Aristocats", "match": ["wants to be a cat", "aristocats"]},
        {"answer": "Dzwonnik z Notre Dame", "aliases": ["The Hunchback of Notre Dame"], "query": "The Bells of Notre Dame", "match": ["notre dame"]},
        {"answer": "Mój brat niedźwiedź", "aliases": ["Brother Bear"], "query": "Phil Collins On My Way Brother Bear", "match": ["on my way", "brother bear"]},
        {"answer": "Lilo i Stich", "aliases": ["Lilo & Stitch"], "query": "Mark Keali'i Ho'omalu Hawaiian Roller Coaster Ride", "match": ["hawaiian roller coaster", "lilo"]},
        {"answer": "Księżniczka i żaba", "aliases": ["The Princess and the Frog"], "query": "Anika Noni Rose Almost There Princess and the Frog", "match": ["almost there", "princess and the frog"]},
        {"answer": "Gdzie jest Nemo", "aliases": ["Finding Nemo"], "query": "Thomas Newman Nemo Egg Finding Nemo", "match": ["nemo egg", "finding nemo"]},
        {"answer": "WALL-E", "aliases": ["Wall-E"], "query": "Thomas Newman Define Dancing WALL-E", "match": ["define dancing", "wall-e"]},
        {"answer": "W głowie się nie mieści", "aliases": ["Inside Out"], "query": "Michael Giacchino Bundle of Joy Inside Out", "match": ["bundle of joy", "inside out"]},
        {"answer": "Kung Fu Panda", "query": "Hans Zimmer John Powell Oogway Ascends Kung Fu Panda", "match": ["oogway", "kung fu panda"]},
        {"answer": "Epoka lodowcowa", "aliases": ["Ice Age"], "query": "Rusted Root Send Me on My Way", "match": ["send me on my way"]},
        {"answer": "Sing", "query": "Taron Egerton I'm Still Standing Sing", "match": ["still standing", "egerton"]},
        {"answer": "Lego Przygoda", "aliases": ["The Lego Movie"], "query": "Tegan and Sara Everything Is Awesome", "match": ["everything is awesome"]},
        {"answer": "Super Mario Bros. Film", "aliases": ["Super Mario Bros.", "Mario"], "query": "Jack Black Peaches Super Mario Bros", "match": ["peaches", "jack black"]},
        {"answer": "Życzenie", "aliases": ["Wish"], "query": "Ariana DeBose This Wish", "match": ["this wish"]},
        {"answer": "Bambi", "query": "Little April Shower Bambi", "match": ["april shower", "bambi"]},
    ],

    # =========================================================================
    # 3. BAJKI PO POLSKU (16 -> ~28)
    # =========================================================================
    "polskie-bajki-piosenki": [
        {"answer": "Kraina lodu (Bałwan)", "aliases": ["Kraina lodu", "Ulepimy dziś bałwana"], "query": "Ulepimy dziś bałwana Kraina lodu", "match": ["ulepimy", "bałwana", "balwana"]},
        {"answer": "Królewna Śnieżka", "query": "Hej ho do pracy by się szło", "match": ["hej ho", "pracy"]},
        {"answer": "Mój brat niedźwiedź", "query": "Mój brat niedźwiedź W drogę", "match": ["niedźwiedź", "w drogę"]},
        {"answer": "Dzwonnik z Notre Dame", "query": "Dzwony Notre Dame", "match": ["dzwony notre dame"]},
        {"answer": "Księżniczka i żaba", "query": "Prawie udało się Księżniczka i żaba", "match": ["prawie udało", "księżniczka i żaba"]},
        {"answer": "Anastazja", "query": "Grudniowy sen Anastazja", "match": ["grudniowy sen"]},
        {"answer": "Król Lew II", "aliases": ["Król Lew"], "query": "On żyje w tobie Król Lew", "match": ["żyje w tobie", "zyje w tobie"]},
        {"answer": "Akademia Pana Kleksa (Kaczka)", "aliases": ["Akademia Pana Kleksa", "Kaczka dziwaczka"], "query": "Kaczka dziwaczka Akademia Pana Kleksa", "match": ["kaczka dziwaczka"]},
        {"answer": "Podróże Pana Kleksa", "aliases": ["Pan Kleks"], "query": "Małgorzata Ostrowska Meluzyna", "match": ["meluzyna"]},
        {"answer": "Psi Patrol", "aliases": ["PAW Patrol"], "query": "Psi Patrol piosenka tytułowa", "match": ["psi patrol"]},
        {"answer": "Świnka Peppa", "aliases": ["Peppa Pig"], "query": "Świnka Peppa piosenka", "match": ["świnka peppa", "swinka peppa"]},
        {"answer": "Muminki", "query": "Muminki piosenka", "match": ["muminki"]},
        {"answer": "Miś Uszatek", "query": "Miś Uszatek na dobranoc", "match": ["miś uszatek", "mis uszatek"]},
        {"answer": "Błękitny zamek / Kot w butach", "aliases": ["Kot w butach"], "query": "Koci Domek Gabi", "match": ["koci domek gabi"]},
        {"answer": "Bing", "query": "Królik Bing piosenka", "match": ["bing"]},
        {"answer": "Miraculum: Biedronka i Czarny Kot", "aliases": ["Miraculum", "Biedronka i Czarny Kot"], "query": "Miraculum Biedronka i Czarny Kot", "match": ["miraculum", "biedronka"]},
    ],

    # =========================================================================
    # 4. CZOŁÓWKI I MOTYWY SERIALI (17 -> ~34)
    # =========================================================================
    "czolowki-seriali": [
        {"answer": "Drużyna A", "aliases": ["The A-Team"], "query": "Mike Post The A-Team Theme", "match": ["a-team"]},
        {"answer": "MacGyver", "query": "Randy Edelman MacGyver Theme", "match": ["macgyver"]},
        {"answer": "Nieustraszony", "aliases": ["Knight Rider"], "query": "Stu Phillips Knight Rider Theme", "match": ["knight rider"]},
        {"answer": "Policjanci z Miami", "aliases": ["Miami Vice"], "query": "Jan Hammer Crockett's Theme Miami Vice", "match": ["miami vice", "crockett"]},
        {"answer": "Seks w wielkim mieście", "aliases": ["Sex and the City"], "query": "Douglas Cuomo Sex and the City Theme", "match": ["sex and the city"]},
        {"answer": "Miasteczko South Park", "aliases": ["South Park"], "query": "Primus South Park Theme", "match": ["south park"]},
        {"answer": "Rick i Morty", "aliases": ["Rick and Morty"], "query": "Ryan Elder Rick and Morty Theme", "match": ["rick and morty"]},
        {"answer": "BoJack Horseman", "query": "Patrick Carney BoJack's Theme", "match": ["bojack"]},
        {"answer": "Better Call Saul", "aliases": ["Zadzwoń do Saula"], "query": "Little Barrie Better Call Saul", "match": ["better call saul"]},
        {"answer": "The Walking Dead", "aliases": ["Żywe trupy"], "query": "Bear McCreary The Walking Dead Main Title", "match": ["walking dead"]},
        {"answer": "Dexter", "query": "Rolfe Kent Dexter Main Title", "match": ["dexter"]},
        {"answer": "Wikingowie", "aliases": ["Vikings"], "query": "Fever Ray If I Had a Heart", "match": ["if i had a heart"]},
        {"answer": "Dark", "query": "Apparat Goodbye Dark", "match": ["goodbye", "apparat"]},
        {"answer": "Biały Lotos", "aliases": ["The White Lotus"], "query": "Cristobal Tapia de Veer Renaissance White Lotus", "match": ["white lotus", "renaissance"]},
        {"answer": "The Crown", "query": "Hans Zimmer The Crown Main Title", "match": ["the crown"]},
        {"answer": "07 zgłoś się", "query": "Włodzimierz Korcz 07 zgłoś się", "match": ["07 zgłoś", "07 zglos"]},
        {"answer": "Janosik", "query": "Jerzy Matuszkiewicz Janosik", "match": ["janosik"]},
        {"answer": "Czterej pancerni i pies", "query": "Edmund Fetting Deszcze niespokojne", "match": ["deszcze niespokojne", "pancerni"]},
        {"answer": "Klan", "query": "Ryszard Rynkowski Życie jest nowelą", "match": ["życie jest nowelą", "zycie jest nowela"]},
        {"answer": "Na Wspólnej", "query": "Krzysztof Krawczyk Na Wspólnej", "match": ["na wspólnej", "na wspolnej"]},
    ],

    # =========================================================================
    # 5. REKLAMY, DŻINGLE I SPORT (16 -> ~28)
    # =========================================================================
    "reklamy-i-dzingle": [
        {"answer": "THX", "aliases": ["THX Deep Note", "Kino THX"], "subtitle": "THX Deep Note", "wiki": "THX_Deep_Note.mp3", "wikiPage": "THX"},
        {"answer": "Wikimedia / Wikipedia", "aliases": ["Wikipedia", "Wikimedia"], "subtitle": "Wikimedia Sonic Logo", "wiki": "Wikimedia_Sonic_Logo_-_4-seconds.wav", "wikiPage": "Wikipedia"},
        {"answer": "NBA (Chicago Bulls)", "aliases": ["Chicago Bulls", "NBA", "Koszykówka"], "query": "The Alan Parsons Project Sirius", "match": ["sirius"]},
        {"answer": "Apple (iPod)", "aliases": ["Apple", "iPod"], "query": "Caesars Jerk It Out", "match": ["jerk it out"]},
        {"answer": "Pepsi", "query": "Queen We Will Rock You", "match": ["we will rock you"]},
        {"answer": "Volkswagen", "aliases": ["VW"], "query": "Trio Da Da Da", "match": ["da da da"]},
        {"answer": "Sony Bravia", "aliases": ["Sony"], "query": "Jose Gonzalez Heartbeats", "match": ["heartbeats"]},
        {"answer": "Rydwany ognia (Sport)", "aliases": ["Rydwany ognia", "Igrzyska"], "query": "Vangelis Chariots of Fire", "match": ["chariots of fire"]},
        {"answer": "Milionerzy", "aliases": ["Who Wants to Be a Millionaire"], "query": "Keith Strachan Who Wants to Be a Millionaire", "match": ["millionaire"]},
        {"answer": "Jeopardy!", "query": "Merv Griffin Think Jeopardy", "match": ["jeopardy"]},
        {"answer": "Puchar / Zwycięstwo (Queen)", "aliases": ["Sport", "Mistrzostwa", "Zwycięstwo"], "query": "Queen We Are the Champions", "match": ["we are the champions"]},
        {"answer": "Stadiony piłkarskie (White Stripes)", "aliases": ["Piłka nożna", "Stadion"], "query": "The White Stripes Seven Nation Army", "match": ["seven nation army"]},
        {"answer": "Cadbury (Goryl na perkusji)", "aliases": ["Cadbury", "Phil Collins"], "query": "Phil Collins In the Air Tonight", "match": ["in the air tonight"]},
        {"answer": "Volvo (Szpagat Van Damme'a)", "aliases": ["Volvo", "Jean-Claude Van Damme"], "query": "Enya Only Time", "match": ["only time"]},
        {"answer": "Allegro (Święta)", "aliases": ["Allegro"], "query": "Louis Armstrong What a Wonderful World", "match": ["wonderful world"]},
        {"answer": "Apple (iPod Nano)", "aliases": ["Apple", "iPod"], "query": "Feist 1234", "match": ["1234"]},
        {"answer": "Koko Euro Spoko (Euro 2012)", "aliases": ["Euro 2012", "Reprezentacja Polski"], "query": "Jarzębina Koko Euro Spoko", "match": ["koko euro spoko"]},
        {"answer": "iPod / Apple (Jet)", "aliases": ["Apple", "iPod"], "query": "Jet Are You Gonna Be My Girl", "match": ["are you gonna be my girl"]},
        {"answer": "Coca-Cola (Avicii)", "aliases": ["Coca-Cola"], "query": "Avicii Conrad Sewell Taste the Feeling", "match": ["taste the feeling"]},
        {"answer": "Nike / Sport (Moby)", "aliases": ["Nike", "Sport"], "query": "Moby Flower", "match": ["flower"]},
        {"answer": "Kinder Bueno", "aliases": ["Kinder"], "query": "Supertramp Give a Little Bit", "match": ["give a little bit"]},
        {"answer": "Chanel No. 5", "aliases": ["Chanel"], "query": "Baz Luhrmann Moulin Rouge Chanel", "match": ["chanel"]},
        {"answer": "FIFA / Piłka nożna (Ricky Martin)", "aliases": ["Mundial", "FIFA", "Mistrzostwa Świata"], "query": "Ricky Martin La Copa de la Vida", "match": ["copa de la vida", "cup of life"]},
    ],

    # =========================================================================
    # 6. MUZYKA Z GIER WIDEO (16 -> ~34)
    # =========================================================================
    "muzyka-z-gier": [
        {"answer": "Fallout", "aliases": ["Fallout 3", "Fallout 4"], "query": "The Ink Spots I Don't Want to Set the World on Fire", "match": ["set the world on fire"]},
        {"answer": "Cuphead", "query": "Kristofer Maddigan Don't Deal With the Devil Cuphead", "match": ["deal with the devil", "cuphead"]},
        {"answer": "Persona 5", "query": "Lyn Last Surprise Persona 5", "match": ["last surprise"]},
        {"answer": "NieR: Automata", "aliases": ["Nier Automata"], "query": "Keiichi Okabe Weight of the World Nier", "match": ["weight of the world"]},
        {"answer": "Dark Souls", "aliases": ["Dark Souls III"], "query": "Motoi Sakuraba Gwyn Lord of Cinder Dark Souls", "match": ["gwyn", "dark souls"]},
        {"answer": "Diablo II", "aliases": ["Diablo"], "query": "Matt Uelmen Tristram Diablo", "match": ["tristram"]},
        {"answer": "World of Warcraft", "aliases": ["WoW"], "query": "Jason Hayes Legends of Azeroth World of Warcraft", "match": ["azeroth", "world of warcraft"]},
        {"answer": "Heroes of Might and Magic III", "aliases": ["Heroes 3", "HoMM3"], "query": "Paul Romero Heroes of Might and Magic III", "match": ["heroes of might and magic"]},
        {"answer": "Stardew Valley", "query": "ConcernedApe Stardew Valley Overture", "match": ["stardew valley"]},
        {"answer": "Wii Sports", "aliases": ["Nintendo Wii"], "query": "Kazumi Totaka Wii Sports Theme", "match": ["wii sports"]},
        {"answer": "Angry Birds", "query": "Ari Pulkkinen Angry Birds Theme", "match": ["angry birds"]},
        {"answer": "Plants vs. Zombies", "aliases": ["PvZ"], "query": "Laura Shigihara Grasswalk Plants vs Zombies", "match": ["plants vs", "grasswalk"]},
        {"answer": "Hotline Miami", "query": "M|O|O|N Hydrogen Hotline Miami", "match": ["hydrogen"]},
        {"answer": "Death Stranding", "query": "Low Roar Don't Be So Serious", "match": ["don't be so serious"]},
        {"answer": "Baldur's Gate 3", "aliases": ["Baldur's Gate"], "query": "Borislav Slavov Down by the River Baldur's Gate 3", "match": ["down by the river", "baldur"]},
        {"answer": "Hades", "query": "Darren Korb Good Riddance Hades", "match": ["good riddance", "darren korb"]},
        {"answer": "Animal Crossing", "query": "Animal Crossing New Horizons Main Theme", "match": ["animal crossing"]},
        {"answer": "Pac-Man", "query": "Pac-Man Theme", "match": ["pac-man"]},
        {"answer": "Street Fighter II", "aliases": ["Street Fighter"], "query": "Guile's Theme Street Fighter", "match": ["guile", "street fighter"]},
        {"answer": "Genshin Impact", "query": "Yu-Peng Chen Genshin Impact Main Theme", "match": ["genshin impact"]},
    ],

    # =========================================================================
    # 7. OPENINGI I MUZYKA Z ANIME (16 -> ~30)
    # =========================================================================
    "anime-openingi": [
        {"answer": "Bleach", "query": "ORANGE RANGE Asterisk Bleach", "match": ["asterisk"]},
        {"answer": "My Hero Academia", "aliases": ["Boku no Hero Academia"], "query": "Kenshi Yonezu Peace Sign", "match": ["peace sign"]},
        {"answer": "Spy x Family", "query": "Official HIGE DANdism Mixed Nuts", "match": ["mixed nuts"]},
        {"answer": "Hunter x Hunter", "query": "Masatoshi Ono Departure Hunter x Hunter", "match": ["departure"]},
        {"answer": "Code Geass", "query": "FLOW COLORS Code Geass", "match": ["colors"]},
        {"answer": "One Punch Man", "query": "JAM Project The Hero One Punch Man", "match": ["the hero", "jam project"]},
        {"answer": "Black Clover", "query": "Vickeblanka Black Rover", "match": ["black rover"]},
        {"answer": "Frieren", "aliases": ["Sousou no Frieren"], "query": "YOASOBI Yusha Frieren", "match": ["yusha", "勇者"]},
        {"answer": "Dandadan", "query": "Creepy Nuts Otonoke", "match": ["otonoke"]},
        {"answer": "Mashle", "query": "Creepy Nuts Bling-Bang-Bang-Born", "match": ["bling-bang-bang-born"]},
        {"answer": "Księżniczka Mononoke", "aliases": ["Princess Mononoke"], "query": "Joe Hisaishi The Legend of Ashitaka Princess Mononoke", "match": ["ashitaka", "mononoke"]},
        {"answer": "Podniebna poczta Kiki", "aliases": ["Kiki's Delivery Service"], "query": "Joe Hisaishi A Town with an Ocean View", "match": ["ocean view"]},
        {"answer": "Ponyo", "query": "Joe Hisaishi Ponyo on the Cliff", "match": ["ponyo"]},
        {"answer": "Suzume", "query": "RADWIMPS Suzume", "match": ["suzume"]},
        {"answer": "Czarodziejka z Księżyca", "aliases": ["Sailor Moon"], "query": "Moonlight Densetsu Sailor Moon", "match": ["moonlight densetsu", "sailor moon"]},
        {"answer": "Mob Psycho 100", "query": "MOB CHOIR 99", "match": ["mob choir"]},
        {"answer": "Steins;Gate", "query": "Kanako Ito Hacking to the Gate", "match": ["hacking to the gate"]},
        {"answer": "Haikyu!!", "aliases": ["Haikyuu"], "query": "SPYAIR Imagination Haikyu", "match": ["imagination", "spyair"]},
    ],

    # =========================================================================
    # 8. HYMNY PAŃSTWOWE (31 -> ~48)
    # =========================================================================
    "hymny-panstwowe": [
        {"answer": "Ukraina", "subtitle": "Szcze ne wmerła Ukrajina", "iso": "ua", "wiki": "National_anthem_of_Ukraine,_instrumental.oga"},
        {"answer": "Islandia", "subtitle": "Lofsöngur", "iso": "is", "wiki": "Lofsöngur.ogg"},
        {"answer": "Serbia", "subtitle": "Bože pravde", "iso": "rs", "wiki": "National_anthem_of_Serbia,_performed_by_the_United_States_Navy_Band.wav"},
        {"answer": "Rumunia", "subtitle": "Deșteaptă-te, române!", "iso": "ro", "wiki": "Desteapta-te,_romane!.ogg"},
        {"answer": "Bułgaria", "subtitle": "Miła Rodino", "iso": "bg", "wiki": "Mila_Rodino_instrumental.ogg"},
        {"answer": "Litwa", "subtitle": "Tautiška giesmė", "iso": "lt", "wiki": "Tautiška_giesme_instrumental.oga"},
        {"answer": "Łotwa", "subtitle": "Dievs, svētī Latviju!", "iso": "lv", "wiki": "Latvian_National_Anthem.ogg"},
        {"answer": "Estonia", "subtitle": "Mu isamaa, mu õnn ja rõõm", "iso": "ee", "wiki": "Estonian_National_Anthem_(first_instrumental_recording).oga"},
        {"answer": "Nowa Zelandia", "subtitle": "God Defend New Zealand", "iso": "nz", "wiki": "New_Zealand_national_anthem,_performed_by_the_United_States_Navy_Band.wav"},
        {"answer": "RPA", "aliases": ["Republika Południowej Afryki"], "subtitle": "Nkosi Sikelel' iAfrika", "iso": "za", "wiki": "South_African_national_anthem.oga"},
        {"answer": "Egipt", "subtitle": "Bilady, Bilady, Bilady", "iso": "eg", "wiki": "Bilady,_Bilady,_Bilady.ogg"},
        {"answer": "Maroko", "subtitle": "Hymn Szarifów", "iso": "ma", "wiki": "National_Anthem_of_Morocco.ogg"},
        {"answer": "Kolumbia", "subtitle": "¡Oh, gloria inmarcesible!", "iso": "co", "wiki": "United_States_Navy_Band_-_¡Oh,_gloria_inmarcesible!.ogg"},
        {"answer": "Chile", "subtitle": "Himno Nacional de Chile", "iso": "cl", "wiki": "United_States_Navy_Band_-_National_Anthem_of_Chile.ogg"},
        {"answer": "Urugwaj", "subtitle": "Himno Nacional de Uruguay", "iso": "uy", "wiki": "United_States_Navy_Band_-_National_Anthem_of_Uruguay_(short).ogg"},
        {"answer": "Izrael", "subtitle": "Hatikwa", "iso": "il", "wiki": "Hatikvah_instrumental.ogg"},
        {"answer": "Szkocja", "subtitle": "Flower of Scotland", "iso": "gb-sct", "wiki": "Flower_of_Scotland_·_The_Royal_Scots_Dragoon_Guards.wav"},
        {"answer": "Walia", "subtitle": "Hen Wlad Fy Nhadau", "iso": "gb-wls", "wiki": "Hen_Wlad_Fy_Nhadau.ogg"},
    ],

    # =========================================================================
    # 9. MUZYKA KLASYCZNA – KOMPOZYTORZY (18 -> ~32)
    # =========================================================================
    "muzyka-klasyczna-kompozytorzy": [
        {"answer": "Stanisław Moniuszko", "aliases": ["Moniuszko"], "query": "Moniuszko Straszny Dwór Mazur", "match": ["moniuszko"]},
        {"answer": "Wojciech Kilar", "aliases": ["Kilar"], "query": "Wojciech Kilar Orawa", "match": ["kilar"]},
        {"answer": "Henryk Wieniawski", "aliases": ["Wieniawski"], "query": "Wieniawski Polonaise de Concert", "match": ["wieniawski"]},
        {"answer": "Felix Mendelssohn", "aliases": ["Mendelssohn"], "query": "Mendelssohn Wedding March", "match": ["mendelssohn"]},
        {"answer": "Antonín Dvořák", "aliases": ["Dvorak", "Dworzak"], "query": "Dvorak Symphony No 9 New World", "match": ["dvořák", "dvorak"]},
        {"answer": "Bedřich Smetana", "aliases": ["Smetana"], "query": "Smetana The Moldau Vltava", "match": ["smetana"]},
        {"answer": "Erik Satie", "aliases": ["Satie"], "query": "Erik Satie Gymnopédie No 1", "match": ["satie"]},
        {"answer": "Camille Saint-Saëns", "aliases": ["Saint-Saens"], "query": "Saint-Saens Danse Macabre", "match": ["saint-sa"]},
        {"answer": "Gustav Holst", "aliases": ["Holst"], "query": "Gustav Holst The Planets Mars", "match": ["holst"]},
        {"answer": "Giacomo Puccini", "aliases": ["Puccini"], "query": "Puccini Turandot Nessun Dorma", "match": ["puccini", "nessun dorma"]},
        {"answer": "Franz Liszt", "aliases": ["Liszt"], "query": "Franz Liszt Hungarian Rhapsody No 2", "match": ["liszt"]},
        {"answer": "Siergiej Rachmaninow", "aliases": ["Rachmaninow", "Rachmaninoff"], "query": "Rachmaninoff Piano Concerto No 2", "match": ["rachmanin"]},
        {"answer": "Dmitrij Szostakowicz", "aliases": ["Szostakowicz", "Shostakovich"], "query": "Shostakovich Waltz No 2", "match": ["shostakovich", "szostakowicz"]},
        {"answer": "Modest Musorgski", "aliases": ["Musorgski", "Mussorgsky"], "query": "Mussorgsky Night on Bald Mountain", "match": ["mussorgsky"]},
        {"answer": "Nikołaj Rimski-Korsakow", "aliases": ["Rimski-Korsakow", "Rimsky-Korsakov"], "query": "Rimsky-Korsakov Flight of the Bumblebee", "match": ["rimsky-korsakov"]},
        {"answer": "Edward Elgar", "aliases": ["Elgar"], "query": "Elgar Pomp and Circumstance March No 1", "match": ["elgar"]},
        {"answer": "Joseph Haydn", "aliases": ["Haydn"], "query": "Haydn Symphony No 94 Surprise", "match": ["haydn"]},
        {"answer": "Samuel Barber", "aliases": ["Barber"], "query": "Samuel Barber Adagio for Strings", "match": ["barber", "adagio for strings"]},
    ],

    # =========================================================================
    # 10. SŁYNNE UTWORY KLASYCZNE (17 -> ~32)
    # =========================================================================
    "muzyka-klasyczna-utwory": [
        {"answer": "V Symfonia c-moll", "aliases": ["V Symfonia", "Piąta symfonia"], "query": "Beethoven Symphony No 5 Allegro con brio", "match": ["symphony no. 5", "symphony no 5"]},
        {"answer": "Symfonia z Nowego Świata", "aliases": ["IX Symfonia Dvořáka"], "query": "Dvorak Symphony No 9 From the New World", "match": ["new world", "symphony no. 9"]},
        {"answer": "Wełtawa", "aliases": ["Moja ojczyzna", "Vltava"], "query": "Smetana Vltava The Moldau", "match": ["moldau", "vltava"]},
        {"answer": "Danse Macabre", "aliases": ["Taniec szkieletów"], "query": "Saint-Saens Danse Macabre", "match": ["danse macabre"]},
        {"answer": "Gymnopédie nr 1", "aliases": ["Gymnopedie"], "query": "Erik Satie Gymnopédie No 1", "match": ["gymnop"]},
        {"answer": "Rapsodia węgierska nr 2", "aliases": ["Rapsodia węgierska"], "query": "Liszt Hungarian Rhapsody No 2", "match": ["hungarian rhapsody"]},
        {"answer": "Etiuda rewolucyjna", "aliases": ["Etiuda c-moll"], "query": "Chopin Revolutionary Etude Op 10 No 12", "match": ["revolutionary", "op. 10, no. 12", "op. 10 no. 12"]},
        {"answer": "Polonez As-dur", "aliases": ["Polonez Heroiczny"], "query": "Chopin Polonaise in A-Flat Major Op 53", "match": ["op. 53", "heroic"]},
        {"answer": "Pożegnanie Ojczyzny", "aliases": ["Polonez Ogińskiego"], "query": "Oginski Polonaise Farewell to Homeland", "match": ["oginski", "ogiński", "pożegnanie ojczyzny"]},
        {"answer": "Nessun dorma", "aliases": ["Turandot"], "query": "Luciano Pavarotti Nessun Dorma", "match": ["nessun dorma"]},
        {"answer": "Taniec z szablami", "aliases": ["Sabre Dance"], "query": "Khachaturian Sabre Dance", "match": ["sabre dance"]},
        {"answer": "Noc na Łysej Górze", "aliases": ["Night on Bald Mountain"], "query": "Mussorgsky Night on Bald Mountain", "match": ["bald mountain"]},
        {"answer": "Walc nr 2", "aliases": ["Suita jazzowa"], "query": "Shostakovich Waltz No 2", "match": ["waltz no. 2", "waltz no 2"]},
        {"answer": "Adagio dla smyczków", "aliases": ["Adagio for Strings"], "query": "Samuel Barber Adagio for Strings", "match": ["adagio for strings"]},
        {"answer": "Alleluja (Mesjasz)", "aliases": ["Alleluja", "Mesjasz"], "query": "Handel Messiah Hallelujah Chorus", "match": ["hallelujah"]},
        {"answer": "Uwertura 1812", "aliases": ["Rok 1812"], "query": "Tchaikovsky 1812 Overture", "match": ["1812 overture"]},
        {"answer": "Wilhelm Tell", "aliases": ["Uwertura Wilhelm Tell"], "query": "Rossini William Tell Overture", "match": ["william tell"]},
        {"answer": "Kankan", "aliases": ["Orfeusz w piekle"], "query": "Offenbach Orpheus in the Underworld Can Can", "match": ["can-can", "can can", "orpheus"]},
        {"answer": "Ave Maria", "query": "Schubert Ave Maria", "match": ["ave maria"]},
    ],

    # =========================================================================
    # 11. POLSCY WYKONAWCY I ZESPOŁY (26 -> ~42)
    # =========================================================================
    "polscy-wykonawcy": [
        {"answer": "Agnieszka Chylińska", "aliases": ["Chylińska"], "query": "Agnieszka Chylińska Królowa łez", "match": ["chylińska", "chylinska"]},
        {"answer": "Edyta Bartosiewicz", "query": "Edyta Bartosiewicz Ostatni", "match": ["bartosiewicz"]},
        {"answer": "Kasia Kowalska", "query": "Kasia Kowalska Antidotum", "match": ["kasia kowalska"]},
        {"answer": "Andrzej Piaseczny", "aliases": ["Piasek"], "query": "Andrzej Piaseczny Chodź przytul przebacz", "match": ["piaseczny"]},
        {"answer": "Ryszard Rynkowski", "query": "Ryszard Rynkowski Wypijmy za błędy", "match": ["rynkowski"]},
        {"answer": "Grzegorz Turnau", "query": "Grzegorz Turnau Bracka", "match": ["turnau"]},
        {"answer": "Krzysztof Zalewski", "aliases": ["Zalewski"], "query": "Krzysztof Zalewski Miłość Miłość", "match": ["zalewski"]},
        {"answer": "Ralph Kaminski", "query": "Ralph Kaminski Bal u Rafała", "match": ["ralph kaminski"]},
        {"answer": "Kaśka Sochacka", "query": "Kaśka Sochacka Ciche dni", "match": ["sochacka"]},
        {"answer": "Artur Rojek", "query": "Artur Rojek Beksa", "match": ["rojek"]},
        {"answer": "Kamil Bednarek", "aliases": ["Bednarek"], "query": "Kamil Bednarek Cisza", "match": ["bednarek"]},
        {"answer": "Cleo", "query": "Cleo Łowcy gwiazd", "match": ["cleo"]},
        {"answer": "Margaret", "query": "Margaret Thank You Very Much", "match": ["margaret"]},
        {"answer": "Roksana Węgiel", "aliases": ["Roxie"], "query": "Roksana Węgiel Anyone I Want to Be", "match": ["roksana węgiel", "roksana wegiel"]},
        {"answer": "Natalia Szroeder", "query": "Natalia Szroeder Lustra", "match": ["szroeder"]},
        {"answer": "Ania Dąbrowska", "query": "Ania Dąbrowska W głowie", "match": ["ania dąbrowska", "ania dabrowska"]},
        {"answer": "Varius Manx", "query": "Varius Manx Orła cień", "match": ["varius manx"]},
        {"answer": "De Mono", "query": "De Mono Kochać inaczej", "match": ["de mono"]},
        {"answer": "Golec uOrkiestra", "query": "Golec uOrkiestra Ściernisko", "match": ["golec"]},
        {"answer": "Zakopower", "query": "Zakopower Boso", "match": ["zakopower"]},
        {"answer": "Feel", "query": "Feel A gdy jest już ciemno", "match": ["feel"]},
        {"answer": "LemON", "aliases": ["Igor Herbut"], "query": "LemON Napraw", "match": ["lemon"]},
        {"answer": "Oskar Cyms", "query": "Oskar Cyms Daj mi znać", "match": ["oskar cyms"]},
        {"answer": "Tribbs", "query": "Tribbs Ostatni raz zatańczysz ze mną", "match": ["tribbs"]},
    ],

    # =========================================================================
    # 12. POLSKIE PRZEBOJE – PODAJ TYTUŁ (21 -> ~38)
    # =========================================================================
    "polskie-przeboje-tytuly": [
        {"answer": "Ściernisko", "query": "Golec uOrkiestra Ściernisko", "match": ["ściernisko", "sciernisko"]},
        {"answer": "Lornetka", "query": "Golec uOrkiestra Lornetka", "match": ["lornetka"]},
        {"answer": "Boso", "aliases": ["Pójdę boso"], "query": "Zakopower Boso", "match": ["boso"]},
        {"answer": "Orła cień", "query": "Varius Manx Orła cień", "match": ["orła cień", "orla cien"]},
        {"answer": "Piosenka księżycowa", "query": "Varius Manx Piosenka księżycowa", "match": ["księżycowa", "ksiezycowa"]},
        {"answer": "Mój przyjacielu", "query": "Krzysztof Krawczyk Mój przyjacielu", "match": ["mój przyjacielu", "moj przyjacielu"]},
        {"answer": "Bo jesteś Ty", "query": "Krzysztof Krawczyk Bo jesteś Ty", "match": ["bo jesteś ty", "bo jestes ty"]},
        {"answer": "Chciałem być", "query": "Krzysztof Krawczyk Chciałem być", "match": ["chciałem być", "chcialem byc"]},
        {"answer": "Takie tango", "query": "Budka Suflera Takie tango", "match": ["takie tango"]},
        {"answer": "Bal wszystkich świętych", "query": "Budka Suflera Bal wszystkich świętych", "match": ["wszystkich świętych", "wszystkich swietych"]},
        {"answer": "Cykady na Cykladach", "query": "Maanam Cykady na Cykladach", "match": ["cykady"]},
        {"answer": "Krakowski spleen", "query": "Maanam Krakowski spleen", "match": ["krakowski spleen"]},
        {"answer": "Biała armia", "query": "Bajm Biała armia", "match": ["biała armia", "biala armia"]},
        {"answer": "A wszystko to... (bo ciebie kocham)", "aliases": ["Bo ciebie kocham"], "query": "Ich Troje A wszystko to", "match": ["a wszystko to"]},
        {"answer": "Pokolenie", "query": "Kombii Pokolenie", "match": ["pokolenie"]},
        {"answer": "Słodkiego miłego życia", "query": "Kombi Słodkiego miłego życia", "match": ["miłego życia", "milego zycia"]},
        {"answer": "Kochać inaczej", "query": "De Mono Kochać inaczej", "match": ["kochać inaczej", "kochac inaczej"]},
        {"answer": "Testosteron", "query": "Kayah Testosteron", "match": ["testosteron"]},
        {"answer": "Królowa łez", "query": "Agnieszka Chylińska Królowa łez", "match": ["królowa łez", "krolowa lez"]},
        {"answer": "Nie ma fal", "query": "Dawid Podsiadło Nie ma fal", "match": ["nie ma fal"]},
        {"answer": "Ale jazz!", "aliases": ["Ale jazz"], "query": "sanah Vito Bambino Ale jazz", "match": ["ale jazz"]},
        {"answer": "Ostatnia nadzieja", "query": "sanah Dawid Podsiadło Ostatnia nadzieja", "match": ["ostatnia nadzieja"]},
        {"answer": "I Ciebie też, bardzo", "query": "Męskie Granie Orkiestra I Ciebie też bardzo", "match": ["ciebie też, bardzo", "ciebie tez bardzo"]},
        {"answer": "Złoto", "query": "Mrozu Złoto", "match": ["złoto", "zloto"]},
    ],

    # =========================================================================
    # 13. POLSKI ROCK (13 -> ~30)
    # =========================================================================
    "polski-rock": [
        {"answer": "Kobranocka", "query": "Kobranocka Kocham Cię jak Irlandię", "match": ["kobranocka"]},
        {"answer": "Róże Europy", "query": "Róże Europy Jedwab", "match": ["róże europy", "roze europy"]},
        {"answer": "Big Cyc", "query": "Big Cyc Makumba", "match": ["big cyc"]},
        {"answer": "Chłopcy z Placu Broni", "query": "Chłopcy z Placu Broni O Ela", "match": ["chłopcy z placu broni", "chlopcy z placu broni"]},
        {"answer": "Rezerwat", "query": "Rezerwat Zaopiekuj się mną", "match": ["rezerwat"]},
        {"answer": "Golden Life", "query": "Golden Life Oprócz błękitnego nieba", "match": ["golden life"]},
        {"answer": "O.N.A.", "aliases": ["ONA"], "query": "O.N.A. Kiedy powiem sobie dość", "match": ["o.n.a"]},
        {"answer": "Lao Che", "query": "Lao Che Wojenka", "match": ["lao che"]},
        {"answer": "Luxtorpeda", "query": "Luxtorpeda Autystyczny", "match": ["luxtorpeda"]},
        {"answer": "Akurat", "query": "Akurat Do prostego człowieka", "match": ["akurat"]},
        {"answer": "KSU", "query": "KSU Moje Bieszczady", "match": ["ksu"]},
        {"answer": "Voo Voo", "query": "Voo Voo Nim stanie się tak", "match": ["voo voo"]},
        {"answer": "Raz, Dwa, Trzy", "aliases": ["Raz Dwa Trzy"], "query": "Raz Dwa Trzy Trudno nie wierzyć w nic", "match": ["raz, dwa, trzy", "raz dwa trzy"]},
        {"answer": "Tilt", "query": "Tilt Mówię Ci że", "match": ["tilt"]},
        {"answer": "Brygada Kryzys", "query": "Brygada Kryzys Centrala", "match": ["brygada kryzys"]},
        {"answer": "Hunter", "query": "Hunter T.E.L.I.", "match": ["hunter"]},
        {"answer": "Acid Drinkers", "query": "Acid Drinkers Love Shack", "match": ["acid drinkers"]},
        {"answer": "Behemoth", "query": "Behemoth Ov Fire and the Void", "match": ["behemoth"]},
        {"answer": "Riverside", "query": "Riverside Conceiving You", "match": ["riverside"]},
        {"answer": "Farben Lehre", "query": "Farben Lehre Spodnie z GS-u", "match": ["farben lehre"]},
        {"answer": "Bajm", "query": "Bajm Co mi Panie dasz", "match": ["bajm"]},
    ],

    # =========================================================================
    # 14. POLSKI RAP I HIP-HOP (16 -> ~32)
    # =========================================================================
    "polski-rap": [
        {"answer": "Tede", "query": "Tede Drin za drinem", "match": ["tede"]},
        {"answer": "Białas", "query": "Białas Grill u Gawrona", "match": ["białas", "bialas"]},
        {"answer": "Otsochodzi", "query": "Otsochodzi Nie nie", "match": ["otsochodzi"]},
        {"answer": "Jan-Rapowanie", "query": "Jan-Rapowanie Wybory", "match": ["jan-rapowanie"]},
        {"answer": "Tymek", "query": "Tymek Język ciała", "match": ["tymek"]},
        {"answer": "ReTo", "query": "ReTo Papierosy", "match": ["reto"]},
        {"answer": "KęKę", "aliases": ["Keke"], "query": "KęKę Presja", "match": ["kękę", "keke"]},
        {"answer": "Słoń", "query": "Słoń Love Forever", "match": ["słoń"]},
        {"answer": "donguralesko", "aliases": ["Gural"], "query": "donguralesko El Polako", "match": ["donguralesko"]},
        {"answer": "Ten Typ Mes", "query": "Ten Typ Mes Trzeba było zostać dresiarzem", "match": ["ten typ mes"]},
        {"answer": "Eldo", "query": "Eldo Nie pytaj o nią", "match": ["eldo"]},
        {"answer": "WWO", "query": "WWO Damy radę", "match": ["wwo"]},
        {"answer": "Guzior", "query": "Guzior BLUEBERRY", "match": ["guzior"]},
        {"answer": "Chivas", "query": "Chivas Narcyz", "match": ["chivas"]},
        {"answer": "Gibbs", "query": "Gibbs Stan", "match": ["gibbs"]},
        {"answer": "bambi", "aliases": ["Bambi"], "query": "bambi IRL", "match": ["bambi"]},
        {"answer": "Sarius", "query": "Sarius Wiking", "match": ["sarius"]},
        {"answer": "Zeus", "query": "Zeus Hipotermia", "match": ["zeus"]},
        {"answer": "Kabe", "query": "Kabe Allez", "match": ["kabe"]},
        {"answer": "Kali", "query": "Kali 30 km/h", "match": ["kali"]},
    ],

    # =========================================================================
    # 15. DISCO POLO (15 -> ~28)
    # =========================================================================
    "disco-polo": [
        {"answer": "Życie to są chwile", "query": "Akcent Życie to są chwile", "match": ["życie to są chwile", "zycie to sa chwile"]},
        {"answer": "Królowa nocy", "query": "Akcent Królowa nocy", "match": ["królowa nocy", "krolowa nocy"]},
        {"answer": "Ona by tak chciała", "query": "Ronnie Ferrari Ona by tak chciała", "match": ["ona by tak chciała", "ona by tak chciala"]},
        {"answer": "Mama ostrzegała", "query": "Daj to głośniej Mama ostrzegała", "match": ["mama ostrzegała", "mama ostrzegala"]},
        {"answer": "Niewiara", "query": "Piękni i Młodzi Niewiara", "match": ["niewiara"]},
        {"answer": "Tak już bez ciebie", "query": "Piękni i Młodzi Tak już bez ciebie", "match": ["tak już bez ciebie", "tak juz bez ciebie"]},
        {"answer": "Ona jest taka cudowna", "query": "Piękni i Młodzi Ona jest taka cudowna", "match": ["taka cudowna"]},
        {"answer": "Ciało do ciała", "query": "Defis Ciało do ciała", "match": ["ciało do ciała", "cialo do ciala"]},
        {"answer": "Niespotykany kolor", "query": "Defis Niespotykany kolor", "match": ["niespotykany kolor"]},
        {"answer": "Biały miś", "query": "Top One Biały miś", "match": ["biały miś", "bialy mis"]},
        {"answer": "Chodź na kolana", "query": "Czadoman Chodź na kolana", "match": ["chodź na kolana", "chodz na kolana"]},
        {"answer": "Będziesz moja", "query": "Classic Będziesz moja", "match": ["będziesz moja", "bedziesz moja"]},
        {"answer": "Jolka, Jolka (Classic)", "aliases": ["Jolka"], "query": "Classic Jolka Jolka", "match": ["jolka"]},
        {"answer": "Mydełko Fa", "query": "Mydełko Fa", "match": ["mydełko", "mydelko"]},
        {"answer": "Wódko ma", "query": "Baciary Wódko ma", "match": ["wódko ma", "wodko ma"]},
        {"answer": "Żyje się raz", "query": "Baciary Żyje się raz", "match": ["żyje się raz", "zyje sie raz"]},
        {"answer": "Daj mi tę noc", "query": "Bolter Daj mi tę noc", "match": ["daj mi tę noc", "daj mi te noc"]},
        {"answer": "Lejde", "query": "Playboys Lejde", "match": ["lejde"]},
        {"answer": "Ona działa na mnie jak", "query": "After Party Ona działa na mnie jak", "match": ["działa na mnie", "dziala na mnie"]},
        {"answer": "Tylko ona jedyna", "query": "After Party Tylko ona jedyna", "match": ["ona jedyna"]},
        {"answer": "Jesteś wyjątkowa", "query": "Boys Jesteś wyjątkowa", "match": ["wyjątkowa", "wyjatkowa"]},
        {"answer": "Mleczko", "query": "Top Girls Mleczko", "match": ["mleczko"]},
        {"answer": "Złote obrączki", "query": "Baciary Złote obrączki", "match": ["obrączki", "obraczki"]},
        {"answer": "Słodka wariatka", "query": "MIG Słodka wariatka", "match": ["słodka wariatka", "slodka wariatka"]},
        {"answer": "Nie ma mocnych na Mariolę", "query": "MIG Nie ma mocnych na Mariolę", "match": ["mariolę", "mariole"]},
        {"answer": "Noc taka czarna", "query": "Extazy Noc taka czarna", "match": ["noc taka czarna"]},
    ],

    # =========================================================================
    # 16. KOLĘDY I PASTORAŁKI (22 -> ~34)
    # =========================================================================
    "koledy": [
        {"answer": "Kolęda dla nieobecnych", "query": "Zbigniew Preisner Kolęda dla nieobecnych", "match": ["dla nieobecnych"]},
        {"answer": "Mario, czy już wiesz?", "aliases": ["Mario czy już wiesz"], "query": "Mario czy już wiesz", "match": ["mario, czy", "mario czy"]},
        {"answer": "Kto wie?", "aliases": ["Kto wie czy za rogiem"], "query": "De Su Kto wie", "match": ["kto wie"]},
        {"answer": "Skrzypi wóz", "query": "Skrzypi wóz pastorałka", "match": ["skrzypi wóz", "skrzypi woz"]},
        {"answer": "Bosy pastuszek", "query": "Bosy pastuszek pastorałka", "match": ["bosy pastuszek"]},
        {"answer": "Nie było miejsca dla Ciebie", "query": "Nie było miejsca dla Ciebie kolęda", "match": ["miejsca dla ciebie"]},
        {"answer": "Świeć, gwiazdeczko, świeć", "aliases": ["Świeć gwiazdeczko"], "query": "Arka Noego Świeć gwiazdeczko", "match": ["świeć, gwiazdeczko", "swiec gwiazdeczko", "świeć gwiazdeczko"]},
        {"answer": "W dzień Bożego Narodzenia", "query": "W dzień Bożego Narodzenia kolęda", "match": ["bożego narodzenia", "bozego narodzenia"]},
        {"answer": "Pastorałka od serca do ucha", "query": "Rokiczanka Pastorałka od serca do ucha", "match": ["od serca do ucha"]},
        {"answer": "Jakaż to gwiazda", "query": "Jakaż to gwiazda kolęda", "match": ["jakaż to gwiazda", "jakaz to gwiazda"]},
        {"answer": "Cicho, cicho pastuszkowie", "query": "Cicho cicho pastuszkowie", "match": ["pastuszkowie"]},
        {"answer": "Zaśnij dziecino", "query": "Zaśnij dziecino kolęda", "match": ["zaśnij dziecino", "zasnij dziecino"]},
        {"answer": "Przy onej górze", "query": "Przy onej górze pastorałka", "match": ["onej górze", "onej gorze"]},
        {"answer": "Biały śnieg i ty", "query": "Biały śnieg i ty pastorałka", "match": ["biały śnieg i ty"]},
    ],

    # =========================================================================
    # 17. POLSKIE KLASYKI PRL (16 -> ~32)
    # =========================================================================
    "polskie-klasyki-prl": [
        {"answer": "Pod papugami", "query": "Czesław Niemen Pod papugami", "match": ["pod papugami"]},
        {"answer": "Wspomnienie", "aliases": ["Mimozami jesień się zaczyna"], "query": "Czesław Niemen Wspomnienie", "match": ["wspomnienie"]},
        {"answer": "Jej portret", "query": "Bogusław Mec Jej portret", "match": ["jej portret"]},
        {"answer": "Do zakochania jeden krok", "query": "Andrzej Dąbrowski Do zakochania jeden krok", "match": ["zakochania jeden krok"]},
        {"answer": "Serduszko puka w rytmie cza-cza", "aliases": ["Serduszko puka"], "query": "Maria Koterbska Serduszko puka", "match": ["serduszko puka"]},
        {"answer": "Sing-Sing", "aliases": ["Sing Sing"], "query": "Maryla Rodowicz Sing Sing", "match": ["sing-sing", "sing sing"]},
        {"answer": "Trzynastego", "query": "Katarzyna Sobczyk Trzynastego", "match": ["trzynastego"]},
        {"answer": "Rudy rydz", "query": "Helena Majdaniec Rudy rydz", "match": ["rudy rydz"]},
        {"answer": "Kasztany", "query": "Edyta Górniak Kasztany", "match": ["kasztany"]},
        {"answer": "Cicha woda", "query": "Zbigniew Kurtycz Cicha woda", "match": ["cicha woda"]},
        {"answer": "Kwiaty we włosach", "query": "Czerwone Gitary Kwiaty we włosach", "match": ["kwiaty we włosach", "kwiaty we wlosach"]},
        {"answer": "Historia jednej znajomości", "query": "Czerwone Gitary Historia jednej znajomości", "match": ["jednej znajomości", "jednej znajomosci"]},
        {"answer": "Dozwolone od lat 18", "query": "Czerwone Gitary Dozwolone od lat 18", "match": ["dozwolone od lat"]},
        {"answer": "Płoną góry, płoną lasy", "query": "Czerwone Gitary Płoną góry płoną lasy", "match": ["płoną góry", "plona gory"]},
        {"answer": "Medytacje wiejskiego listonosza", "query": "Skaldowie Medytacje wiejskiego listonosza", "match": ["wiejskiego listonosza"]},
        {"answer": "Jesteś lekiem na całe zło", "query": "Krystyna Prońko Jesteś lekiem na całe zło", "match": ["lekiem na całe zło", "lekiem na cale zlo"]},
        {"answer": "Kawiarenki", "query": "Irena Jarocka Kawiarenki", "match": ["kawiarenki"]},
        {"answer": "Tych lat nie odda nikt", "query": "Irena Santor Tych lat nie odda nikt", "match": ["lat nie odda nikt"]},
        {"answer": "Powrócisz tu", "query": "Irena Santor Powrócisz tu", "match": ["powrócisz tu", "powrocisz tu"]},
        {"answer": "Bądź moim natchnieniem", "query": "Andrzej Zaucha Bądź moim natchnieniem", "match": ["moim natchnieniem"]},
        {"answer": "Byłaś serca biciem", "query": "Andrzej Zaucha Byłaś serca biciem", "match": ["serca biciem"]},
        {"answer": "Papierowy księżyc", "query": "Halina Frąckowiak Papierowy księżyc", "match": ["papierowy księżyc", "papierowy ksiezyc"]},
    ],

    # =========================================================================
    # 18. ODGŁOSY ZWIERZĄT (28 -> ~38)
    # =========================================================================
    "odglosy-zwierzat": [
        {"answer": "Lis", "subtitle": "Krzyk lisa", "wiki": "FuchsSchreit.mp3", "wikiPage": "Red_fox"},
        {"answer": "Dzik", "subtitle": "Pomrukiwanie dzika", "wiki": "Boar.Grwls(1).ogg", "wikiPage": "Wild_boar"},
        {"answer": "Jeleń", "aliases": ["Rykowisko"], "subtitle": "Ryk jelenia", "wiki": "Red_Deer_(Cervus_elaphus)_(W1CDR0001424_BD3).ogg", "wikiPage": "Red_deer"},
        {"answer": "Foka", "aliases": ["Uchatka"], "subtitle": "Odgłosy foki", "wiki": "Arctocephalus_forsteri_-_sound.ogg", "wikiPage": "Seal"},
        {"answer": "Papuga", "subtitle": "Krzyk papugi", "wiki": "Pionus_seniloides_-_White-capped_Parrot_XC251382.mp3", "wikiPage": "Parrot"},
        {"answer": "Paw", "subtitle": "Krzyk pawia", "wiki": "Indian_Peafowl.ogg", "wikiPage": "Indian_peafowl"},
        {"answer": "Łabędź", "subtitle": "Głos łabędzia", "wiki": "Cygnus_buccinator_-_Trumpeter_Swan_-_XC96531.ogg", "wikiPage": "Swan"},
        {"answer": "Hiena", "subtitle": "„Śmiech” hieny cętkowanej", "wiki": "Giggling_call_of_a_spotted_hyena_(Crocuta_crocuta)_-_1472-6785-10-9-S4.oga", "wikiPage": "Spotted_hyena"},
        {"answer": "Pingwin", "subtitle": "Kolonia pingwinów królewskich", "wiki": "King_Penguin_Rookery_Audio.oga", "wikiPage": "King_penguin"},
        {"answer": "Świnka morska", "aliases": ["Kawia domowa"], "subtitle": "Piski świnki morskiej", "wiki": "Guinea_Pig_Happy.ogg", "wikiPage": "Guinea_pig"},
        {"answer": "Kojot", "subtitle": "Wycie kojotów", "wiki": "Pack_of_coyotes_howling.ogg", "wikiPage": "Coyote"},
        {"answer": "Aligator", "aliases": ["Krokodyl"], "subtitle": "Ryk aligatora", "wiki": "27alligator2bellow.ogg", "wikiPage": "Alligator"},
        {"answer": "Wiewiórka", "subtitle": "Pisk wiewiórki", "wiki": "Squirrel_squealing-audio.ogg", "wikiPage": "Squirrel"},
        {"answer": "Wielbłąd", "subtitle": "Ryk wielbłąda", "wiki": "Cri_du_chameau.wav", "wikiPage": "Camel"},
        {"answer": "Żubr / Bizon", "aliases": ["Bizon", "Żubr"], "subtitle": "Pomruk bizona", "wiki": "Bison.wav", "wikiPage": "Bison"},
        {"answer": "Cykada", "subtitle": "Śpiew cykad", "wiki": "Chorus_Cicada_singing.ogg", "wikiPage": "Cicada"},
    ],

    # =========================================================================
    # 19. ODGŁOSY CODZIENNOŚCI (25 -> ~32)
    # =========================================================================
    "odglosy-codziennosci": [
        {"answer": "Deszcz", "aliases": ["Ulewa"], "subtitle": "Odgłos padającego deszczu", "wiki": "Bourne_woods_rain_2020-05-10_0804.mp3", "wikiPage": "Rain"},
        {"answer": "Śmiech", "aliases": ["Śmianie się"], "subtitle": "Ludzki śmiech", "wiki": "Laughter_and_clearing_voice.ogg", "wikiPage": "Laughter"},
        {"answer": "Budzik", "aliases": ["Tykanie budzika"], "subtitle": "Tykanie starego budzika", "wiki": "Alarm_clock_ticking.ogg", "wikiPage": "Alarm_clock"},
        {"answer": "Fajerwerki (Sylwester)", "aliases": ["Fajerwerki", "Sztuczne ognie"], "subtitle": "Pokaz fajerwerków", "wiki": "20100704-SeattleFireworks.ogg", "wikiPage": "Fireworks"},
        {"answer": "Grzmot", "aliases": ["Piorun", "Burza"], "subtitle": "Uderzenie pioruna", "wiki": "Thunder_crack_2B.ogg", "wikiPage": "Thunder"},
        {"answer": "Klawiatura mechaniczna", "aliases": ["Pisanie na klawiaturze", "Klawiatura"], "subtitle": "Szybkie pisanie na klawiaturze", "wiki": "Typing_on_Keychron_V1_Ultra_(Red_Linear_Switch).wav", "wikiPage": "Computer_keyboard"},
        {"answer": "Oklaski i wiwaty", "aliases": ["Oklaski", "Koncert"], "subtitle": "Brawa na sali koncertowej", "wiki": "277021_sandermotions_applause-2.wav", "wikiPage": "Applause"},
        {"answer": "Syrena przeciwlotnicza", "aliases": ["Alarm", "Syrena"], "subtitle": "Sygnał alarmowy", "wiki": "Civil_defense_sire,_alert,_England,_1968.ogg", "wikiPage": "Civil_defense_siren"},
    ],

    # =========================================================================
    # 20. ŚWIATOWE GWIAZDY MUZYKI (25 -> ~42)
    # =========================================================================
    "swiatowe-gwiazdy": [
        {"answer": "Céline Dion", "aliases": ["Celine Dion"], "query": "Celine Dion Because You Loved Me", "match": ["celine dion", "céline dion"]},
        {"answer": "Justin Bieber", "query": "Justin Bieber Sorry", "match": ["justin bieber"]},
        {"answer": "Ariana Grande", "query": "Ariana Grande 7 rings", "match": ["ariana grande"]},
        {"answer": "Shawn Mendes", "query": "Shawn Mendes Senorita", "match": ["shawn mendes"]},
        {"answer": "Olivia Rodrigo", "query": "Olivia Rodrigo drivers license", "match": ["olivia rodrigo"]},
        {"answer": "Sabrina Carpenter", "query": "Sabrina Carpenter Espresso", "match": ["sabrina carpenter"]},
        {"answer": "Doja Cat", "query": "Doja Cat Say So", "match": ["doja cat"]},
        {"answer": "Drake", "query": "Drake Hotline Bling", "match": ["drake"]},
        {"answer": "Kendrick Lamar", "query": "Kendrick Lamar HUMBLE", "match": ["kendrick lamar"]},
        {"answer": "Post Malone", "query": "Post Malone Circles", "match": ["post malone"]},
        {"answer": "Lana Del Rey", "query": "Lana Del Rey Summertime Sadness", "match": ["lana del rey"]},
        {"answer": "Sam Smith", "query": "Sam Smith Stay with Me", "match": ["sam smith"]},
        {"answer": "Lewis Capaldi", "query": "Lewis Capaldi Someone You Loved", "match": ["lewis capaldi"]},
        {"answer": "Hozier", "query": "Hozier Take Me to Church", "match": ["hozier"]},
        {"answer": "One Direction", "query": "One Direction What Makes You Beautiful", "match": ["one direction"]},
        {"answer": "BTS", "query": "BTS Dynamite", "match": ["bts"]},
        {"answer": "BLACKPINK", "query": "BLACKPINK How You Like That", "match": ["blackpink"]},
        {"answer": "Jennifer Lopez", "aliases": ["J.Lo"], "query": "Jennifer Lopez On the Floor", "match": ["jennifer lopez"]},
        {"answer": "Enrique Iglesias", "query": "Enrique Iglesias Bailando", "match": ["enrique iglesias"]},
        {"answer": "Selena Gomez", "query": "Selena Gomez Lose You to Love Me", "match": ["selena gomez"]},
        {"answer": "Charlie Puth", "query": "Charlie Puth Attention", "match": ["charlie puth"]},
        {"answer": "Camila Cabello", "query": "Camila Cabello Havana", "match": ["camila cabello"]},
        {"answer": "Benson Boone", "query": "Benson Boone Beautiful Things", "match": ["benson boone"]},
        {"answer": "Teddy Swims", "query": "Teddy Swims Lose Control", "match": ["teddy swims"]},
    ],

    # =========================================================================
    # 21. HITY LAT 80. (13 -> ~32)
    # =========================================================================
    "hity-lat-80": [
        {"answer": "Journey", "query": "Journey Don't Stop Believin", "match": ["journey"]},
        {"answer": "Foreigner", "query": "Foreigner I Want to Know What Love Is", "match": ["foreigner"]},
        {"answer": "Simple Minds", "query": "Simple Minds Don't You Forget About Me", "match": ["simple minds"]},
        {"answer": "New Order", "query": "New Order Blue Monday", "match": ["new order"]},
        {"answer": "The Cure", "query": "The Cure Friday I'm in Love", "match": ["the cure"]},
        {"answer": "INXS", "query": "INXS Need You Tonight", "match": ["inxs"]},
        {"answer": "Billy Idol", "query": "Billy Idol Rebel Yell", "match": ["billy idol"]},
        {"answer": "Bruce Springsteen", "query": "Bruce Springsteen Born in the U.S.A.", "match": ["bruce springsteen"]},
        {"answer": "Tina Turner", "query": "Tina Turner The Best", "match": ["tina turner"]},
        {"answer": "Lionel Richie", "query": "Lionel Richie Hello", "match": ["lionel richie"]},
        {"answer": "Stevie Wonder", "query": "Stevie Wonder I Just Called to Say I Love You", "match": ["stevie wonder"]},
        {"answer": "Bryan Adams", "query": "Bryan Adams Summer of 69", "match": ["bryan adams"]},
        {"answer": "Katrina and the Waves", "query": "Katrina and the Waves Walking on Sunshine", "match": ["katrina"]},
        {"answer": "Men at Work", "query": "Men at Work Down Under", "match": ["men at work"]},
        {"answer": "Spandau Ballet", "query": "Spandau Ballet True", "match": ["spandau ballet"]},
        {"answer": "Dead or Alive", "query": "Dead or Alive You Spin Me Round", "match": ["dead or alive"]},
        {"answer": "Blondie", "query": "Blondie Call Me", "match": ["blondie"]},
        {"answer": "Belinda Carlisle", "query": "Belinda Carlisle Heaven Is a Place on Earth", "match": ["belinda carlisle"]},
        {"answer": "Starship", "query": "Starship Nothing's Gonna Stop Us Now", "match": ["starship"]},
        {"answer": "Opus", "query": "Opus Live Is Life", "match": ["opus"]},
    ],

    # =========================================================================
    # 22. HITY LAT 90. (11 -> ~32)
    # =========================================================================
    "hity-lat-90": [
        {"answer": "2 Unlimited", "query": "2 Unlimited No Limit", "match": ["2 unlimited"]},
        {"answer": "Culture Beat", "query": "Culture Beat Mr. Vain", "match": ["culture beat"]},
        {"answer": "La Bouche", "query": "La Bouche Be My Lover", "match": ["la bouche"]},
        {"answer": "Vanilla Ice", "query": "Vanilla Ice Ice Ice Baby", "match": ["vanilla ice"]},
        {"answer": "MC Hammer", "query": "MC Hammer U Can't Touch This", "match": ["mc hammer"]},
        {"answer": "Snoop Dogg", "query": "Snoop Dogg Gin and Juice", "match": ["snoop dogg"]},
        {"answer": "Fugees", "query": "Fugees Killing Me Softly", "match": ["fugees"]},
        {"answer": "Destiny's Child", "query": "Destiny's Child Say My Name", "match": ["destiny's child"]},
        {"answer": "NSYNC", "aliases": ["*NSYNC"], "query": "NSYNC Bye Bye Bye", "match": ["nsync"]},
        {"answer": "Christina Aguilera", "query": "Christina Aguilera Genie in a Bottle", "match": ["christina aguilera"]},
        {"answer": "Lou Bega", "query": "Lou Bega Mambo No 5", "match": ["lou bega"]},
        {"answer": "Natalie Imbruglia", "query": "Natalie Imbruglia Torn", "match": ["natalie imbruglia"]},
        {"answer": "Alanis Morissette", "query": "Alanis Morissette Ironic", "match": ["alanis morissette"]},
        {"answer": "Shania Twain", "query": "Shania Twain Man I Feel Like a Woman", "match": ["shania twain"]},
        {"answer": "The Verve", "query": "The Verve Bitter Sweet Symphony", "match": ["the verve"]},
        {"answer": "The Cardigans", "query": "The Cardigans Lovefool", "match": ["the cardigans"]},
        {"answer": "Fatboy Slim", "query": "Fatboy Slim Praise You", "match": ["fatboy slim"]},
        {"answer": "Moby", "query": "Moby Porcelain", "match": ["moby"]},
        {"answer": "Goo Goo Dolls", "query": "Goo Goo Dolls Iris", "match": ["goo goo dolls"]},
        {"answer": "Will Smith", "query": "Will Smith Men in Black", "match": ["will smith"]},
    ],

    # =========================================================================
    # 23. HITY LAT 2000. (15 -> ~32)
    # =========================================================================
    "hity-lat-2000": [
        {"answer": "Kanye West", "query": "Kanye West Stronger", "match": ["kanye west"]},
        {"answer": "Nelly", "query": "Nelly Dilemma", "match": ["nelly"]},
        {"answer": "Fergie", "query": "Fergie Big Girls Don't Cry", "match": ["fergie"]},
        {"answer": "Kesha", "aliases": ["Ke$ha"], "query": "Kesha TiK ToK", "match": ["kesha", "ke$ha"]},
        {"answer": "MIKA", "aliases": ["Mika"], "query": "MIKA Grace Kelly", "match": ["mika"]},
        {"answer": "James Blunt", "query": "James Blunt You're Beautiful", "match": ["james blunt"]},
        {"answer": "OneRepublic", "query": "OneRepublic Apologize", "match": ["onerepublic"]},
        {"answer": "Fall Out Boy", "query": "Fall Out Boy Sugar We're Goin Down", "match": ["fall out boy"]},
        {"answer": "My Chemical Romance", "query": "My Chemical Romance Welcome to the Black Parade", "match": ["my chemical romance"]},
        {"answer": "Paramore", "query": "Paramore Misery Business", "match": ["paramore"]},
        {"answer": "Kings of Leon", "query": "Kings of Leon Sex on Fire", "match": ["kings of leon"]},
        {"answer": "Franz Ferdinand", "query": "Franz Ferdinand Take Me Out", "match": ["franz ferdinand"]},
        {"answer": "Snow Patrol", "query": "Snow Patrol Chasing Cars", "match": ["snow patrol"]},
        {"answer": "Keane", "query": "Keane Somewhere Only We Know", "match": ["keane"]},
        {"answer": "t.A.T.u.", "aliases": ["tatu"], "query": "t.A.T.u. All the Things She Said", "match": ["t.a.t.u"]},
        {"answer": "Crazy Frog", "query": "Crazy Frog Axel F", "match": ["crazy frog"]},
        {"answer": "Alicia Keys", "query": "Alicia Keys Fallin", "match": ["alicia keys"]},
        {"answer": "Ne-Yo", "query": "Ne-Yo So Sick", "match": ["ne-yo"]},
        {"answer": "Jason Mraz", "query": "Jason Mraz I'm Yours", "match": ["jason mraz"]},
        {"answer": "Lily Allen", "query": "Lily Allen Smile", "match": ["lily allen"]},
    ],

    # =========================================================================
    # 24. LEGENDY ROCKA I METALU (13 -> ~32)
    # =========================================================================
    "legendy-rocka": [
        {"answer": "The Who", "query": "The Who Baba O'Riley", "match": ["the who"]},
        {"answer": "Jimi Hendrix", "query": "Jimi Hendrix Purple Haze", "match": ["jimi hendrix"]},
        {"answer": "Creedence Clearwater Revival", "aliases": ["CCR"], "query": "Creedence Clearwater Revival Fortunate Son", "match": ["creedence"]},
        {"answer": "Fleetwood Mac", "query": "Fleetwood Mac The Chain", "match": ["fleetwood mac"]},
        {"answer": "Eagles", "query": "Eagles Hotel California", "match": ["eagles"]},
        {"answer": "Van Halen", "query": "Van Halen Jump", "match": ["van halen"]},
        {"answer": "ZZ Top", "query": "ZZ Top La Grange", "match": ["zz top"]},
        {"answer": "Judas Priest", "query": "Judas Priest Breaking the Law", "match": ["judas priest"]},
        {"answer": "Motörhead", "aliases": ["Motorhead"], "query": "Motorhead Ace of Spades", "match": ["motörhead", "motorhead"]},
        {"answer": "Slipknot", "query": "Slipknot Duality", "match": ["slipknot"]},
        {"answer": "Korn", "query": "Korn Freak on a Leash", "match": ["korn"]},
        {"answer": "Disturbed", "query": "Disturbed Down with the Sickness", "match": ["disturbed"]},
        {"answer": "Sabaton", "query": "Sabaton Primo Victoria", "match": ["sabaton"]},
        {"answer": "Nightwish", "query": "Nightwish Nemo", "match": ["nightwish"]},
        {"answer": "Nickelback", "query": "Nickelback How You Remind Me", "match": ["nickelback"]},
        {"answer": "Pearl Jam", "query": "Pearl Jam Alive", "match": ["pearl jam"]},
        {"answer": "Def Leppard", "query": "Def Leppard Pour Some Sugar on Me", "match": ["def leppard"]},
        {"answer": "Megadeth", "query": "Megadeth Symphony of Destruction", "match": ["megadeth"]},
        {"answer": "Pantera", "query": "Pantera Walk", "match": ["pantera"]},
        {"answer": "Audioslave", "query": "Audioslave Like a Stone", "match": ["audioslave"]},
    ],

    # =========================================================================
    # 25. HITY EUROWIZJI (8 -> ~28)
    # =========================================================================
    "eurowizja": [
        {"answer": "Céline Dion", "aliases": ["Celine Dion"], "query": "Celine Dion Ne partez pas sans moi", "match": ["celine dion", "céline dion"]},
        {"answer": "Toto Cutugno", "query": "Toto Cutugno Insieme 1992", "match": ["cutugno"]},
        {"answer": "Johnny Logan", "query": "Johnny Logan Hold Me Now", "match": ["johnny logan"]},
        {"answer": "Dana International", "query": "Dana International Diva", "match": ["dana international"]},
        {"answer": "Helena Paparizou", "query": "Helena Paparizou My Number One", "match": ["paparizou"]},
        {"answer": "Sertab Erener", "query": "Sertab Erener Everyway That I Can", "match": ["sertab"]},
        {"answer": "Emmelie de Forest", "query": "Emmelie de Forest Only Teardrops", "match": ["emmelie de forest"]},
        {"answer": "Eleni Foureira", "query": "Eleni Foureira Fuego", "match": ["foureira"]},
        {"answer": "Mahmood", "query": "Mahmood Soldi", "match": ["mahmood"]},
        {"answer": "Sam Ryder", "query": "Sam Ryder SPACE MAN", "match": ["sam ryder"]},
        {"answer": "Chanel", "query": "Chanel SloMo", "match": ["slomo"]},
        {"answer": "Go_A", "aliases": ["Go A"], "query": "Go_A SHUM", "match": ["go_a", "shum"]},
        {"answer": "Slimane", "query": "Slimane Mon amour", "match": ["slimane"]},
        {"answer": "Joost", "aliases": ["Joost Klein"], "query": "Joost Europapa", "match": ["europapa"]},
        {"answer": "Donatan & Cleo", "aliases": ["Cleo", "Donatan"], "query": "Donatan Cleo My Słowianie", "match": ["my słowianie", "my slowianie"]},
        {"answer": "Ochman", "aliases": ["Krystian Ochman"], "query": "Ochman River", "match": ["ochman"]},
        {"answer": "Luna", "query": "LUNA The Tower", "match": ["the tower", "luna"]},
        {"answer": "Justyna Steczkowska", "query": "Justyna Steczkowska Gaja", "match": ["steczkowska"]},
        {"answer": "Brotherhood of Man", "query": "Brotherhood of Man Save Your Kisses for Me", "match": ["save your kisses"]},
        {"answer": "Bucks Fizz", "query": "Bucks Fizz Making Your Mind Up", "match": ["making your mind up"]},
    ],

    # =========================================================================
    # 26. ŚWIĄTECZNE HITY (13 -> ~30)
    # =========================================================================
    "swiateczne-hity": [
        {"answer": "Jingle Bells", "query": "Frank Sinatra Jingle Bells", "match": ["jingle bells"]},
        {"answer": "We Wish You a Merry Christmas", "query": "We Wish You a Merry Christmas", "match": ["wish you a merry christmas"]},
        {"answer": "Rudolph the Red-Nosed Reindeer", "aliases": ["Rudolf Czerwononosy"], "query": "Dean Martin Rudolph the Red-Nosed Reindeer", "match": ["rudolph"]},
        {"answer": "Santa Claus Is Comin' to Town", "aliases": ["Santa Claus Is Coming to Town"], "query": "Bruce Springsteen Santa Claus Is Comin to Town", "match": ["santa claus is comin"]},
        {"answer": "Winter Wonderland", "query": "Michael Buble Winter Wonderland", "match": ["winter wonderland"]},
        {"answer": "Sleigh Ride", "query": "The Ronettes Sleigh Ride", "match": ["sleigh ride"]},
        {"answer": "Frosty the Snowman", "query": "Gene Autry Frosty the Snowman", "match": ["frosty the snowman"]},
        {"answer": "Blue Christmas", "query": "Elvis Presley Blue Christmas", "match": ["blue christmas"]},
        {"answer": "Step Into Christmas", "query": "Elton John Step Into Christmas", "match": ["step into christmas"]},
        {"answer": "Do They Know It's Christmas?", "query": "Band Aid Do They Know It's Christmas", "match": ["do they know it's christmas"]},
        {"answer": "Fairytale of New York", "query": "The Pogues Fairytale of New York", "match": ["fairytale of new york"]},
        {"answer": "Mistletoe", "query": "Justin Bieber Mistletoe", "match": ["mistletoe"]},
        {"answer": "Holly Jolly Christmas", "aliases": ["A Holly Jolly Christmas"], "query": "Michael Buble Holly Jolly Christmas", "match": ["holly jolly"]},
        {"answer": "Have Yourself a Merry Little Christmas", "query": "Frank Sinatra Have Yourself a Merry Little Christmas", "match": ["merry little christmas"]},
        {"answer": "It's the Most Wonderful Time of the Year", "query": "Andy Williams Most Wonderful Time of the Year", "match": ["most wonderful time"]},
        {"answer": "Run Rudolph Run", "query": "Chuck Berry Run Rudolph Run", "match": ["run rudolph run"]},
        {"answer": "Christmas (Baby Please Come Home)", "aliases": ["Baby Please Come Home"], "query": "Darlene Love Christmas Baby Please Come Home", "match": ["baby please come home"]},
        {"answer": "Silent Night", "query": "Michael Buble Silent Night", "match": ["silent night"]},
    ],

    # =========================================================================
    # 27. HITY IMPREZOWE I DANCE (11 -> ~32)
    # =========================================================================
    "imprezowe-dance": [
        {"answer": "Skrillex", "query": "Skrillex Bangarang", "match": ["skrillex"]},
        {"answer": "Zedd", "query": "Zedd Clarity", "match": ["zedd"]},
        {"answer": "Alesso", "query": "Alesso Heroes We Could Be", "match": ["alesso"]},
        {"answer": "Armin van Buuren", "query": "Armin van Buuren This Is What It Feels Like", "match": ["armin van buuren"]},
        {"answer": "Robin Schulz", "query": "Robin Schulz Sugar", "match": ["robin schulz"]},
        {"answer": "Lost Frequencies", "query": "Lost Frequencies Are You with Me", "match": ["lost frequencies"]},
        {"answer": "Felix Jaehn", "query": "Felix Jaehn Ain't Nobody", "match": ["felix jaehn"]},
        {"answer": "Sigala", "query": "Sigala Easy Love", "match": ["sigala"]},
        {"answer": "Joel Corry", "query": "Joel Corry Head & Heart", "match": ["joel corry"]},
        {"answer": "Peggy Gou", "query": "Peggy Gou It Goes Like Nanana", "match": ["peggy gou"]},
        {"answer": "FISHER", "aliases": ["Fisher"], "query": "FISHER Losing It", "match": ["losing it"]},
        {"answer": "Purple Disco Machine", "query": "Purple Disco Machine Hypnotized", "match": ["purple disco machine"]},
        {"answer": "Kungs", "query": "Kungs This Girl", "match": ["kungs"]},
        {"answer": "Clean Bandit", "query": "Clean Bandit Rather Be", "match": ["clean bandit"]},
        {"answer": "Galantis", "query": "Galantis Runaway U & I", "match": ["galantis"]},
        {"answer": "The Chainsmokers", "query": "The Chainsmokers Closer", "match": ["chainsmokers"]},
        {"answer": "Icona Pop", "query": "Icona Pop I Love It", "match": ["icona pop"]},
        {"answer": "Safri Duo", "query": "Safri Duo Played-A-Live", "match": ["safri duo"]},
        {"answer": "Faithless", "query": "Faithless Insomnia", "match": ["faithless"]},
        {"answer": "Modjo", "query": "Modjo Lady Hear Me Tonight", "match": ["modjo"]},
        {"answer": "Hardwell", "query": "Hardwell Spaceman", "match": ["hardwell"]},
        {"answer": "Afrojack", "query": "Afrojack Take Over Control", "match": ["afrojack"]},
    ],
}
