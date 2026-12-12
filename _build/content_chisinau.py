# Chișinău page (09.12.2026). History, people and buildings = the client's text from the old page, typos fixed only.
# Highlights texts are new (facts checked on Wikipedia / visit.chisinau.md); the client still has to confirm them.

IMG = '/img/commons/chisinau-'

QUOTE_LINE = 'I like to walk through it slowly / On the streets of lime, of chestnut trees and roses…'
INTRO = [
    'Looking for one of the greenest cities in Europe that isn’t Copenhagen? A city on seven hills that isn’t Rome, built of white stone but not Arequipa with its chocolate tourism, and not Zurich either? Welcome to Chișinău, the capital of the Republic of Moldova.',
    'Chișinău is the political, administrative, economic, scientific and cultural centre of the Republic of Moldova. It is one of the largest cities in Central and Eastern Europe.',
]
FACTS = [('1436', 'first written mention'), ('120 km²', 'city area'), ('5', 'sectors: Center, Botanica, Buiucani, Ciocana, Rîșcani'), ('14 October', 'City Day')]
GEO = 'Geographic coordinates: 47°00′ N, 28°55′ E · River: Bîc, with the Durlești, Bulbocica and Isnovăț tributaries · Time zone: GMT+2'

# (photo, name, text)
HIGHLIGHTS = [
    ('cathedral', 'Nativity Cathedral & Bell Tower', 'Built in 1830–1836 in the very heart of the city. The bell tower was destroyed in 1962 and rebuilt in 1997.'),
    ('arch', 'Triumphal Arch', 'Raised in the 1840s to hold a bell too large for the cathedral’s bell tower. It stands on the main square, facing Government House.'),
    ('stephen', 'Stephen the Great Monument', 'Moldova’s national hero, by the sculptor Alexandru Plămădeală, unveiled in 1928 at the entrance to the central park.'),
    ('alley', 'Alley of Classics', 'An open-air gallery of busts honouring great figures of Romanian literature and culture, opened in 1958 inside the central park.'),
    ('park', 'Stephen the Great Central Park', 'The oldest park in the city, with tall trees and fountains: where Chișinău goes for a stroll.'),
    ('history-museum', 'National Museum of History', 'The history of Moldova from archaeological finds to modern times, in the building of the former Boys’ Gymnasium.'),
    ('ethnography-museum', 'Museum of Ethnography & Natural History', 'The oldest museum in the country, founded in 1889: folk costumes, carpets and nature in a Moorish-style building.'),
    ('organ-hall', 'Organ Hall', 'A concert hall since 1978, in an elegant former bank building of the early 1900s on the main boulevard.'),
    # added 12.12.2026 (client): the rest of the city tour; photos from Wikimedia Commons
    ('boulevard', 'Ștefan cel Mare Boulevard', 'The main avenue of Chișinău, running through the centre past government buildings, theatres, parks and cafés.'),
    ('presidency', 'Presidential Palace', 'The seat of the President of Moldova, a white Soviet-era building on Ștefan cel Mare Boulevard, facing the Parliament.'),
    ('parliament', 'Parliament', 'A Soviet-era building on the main boulevard, home of the Parliament of the Republic of Moldova since independence.'),
    ('cityhall', 'City Hall', 'Built in 1902 for the City Duma, in a Venetian Gothic style. It still houses the city’s administration.'),
    ('theatre', 'Mihai Eminescu National Theatre', 'The national drama theatre, named after the poet Mihai Eminescu, in a neoclassical building on the main boulevard.'),
    ('circus', 'National Circus', 'A landmark of Soviet modernist architecture, opened in 1981 on the banks of the Bîc river.'),
    ('station', 'Railway Station', 'The railway reached Chișinău in 1871. The station’s historic building is one of the landmarks of the city centre.'),
]

CATS = [('culture', 'Culture & museums'), ('education', 'Education'), ('offices', 'City & offices'), ('faith', 'Faith & health')]
# (category, then, year, today, year)
LANDMARKS = [
    ('culture', 'Orthodox Clergy’s Bank in Bessarabia', '1911', 'Organ Hall', '1978'),
    ('culture', 'Princess N. Dadiani Girls’ High School', '1900', 'National Museum of Fine Arts', '1991'),
    ('culture', 'Middle school for girls of the Bessarabian Zemstvo', '1882', 'Gallery L', '1991'),
    ('offices', 'City Duma building', '1902', 'Chișinău City Hall', ''),
    ('education', 'Real School', '1886', 'Main block of the State University', ''),
    ('culture', 'Spiritual Seminary', '1902', 'Department of the National Library', ''),
    ('culture', 'Suisse Hotel', '1874', 'B.P. Hasdeu Library', ''),
    ('culture', 'Great Choral Synagogue', '', 'A.P. Chekhov Russian Theatre', ''),
    ('education', 'Financial Administration building', '1903', 'Technical University (UTM), main building', '1964'),
    ('education', 'Military Hospital', '1905', 'Central block of the University of Medicine', '1950'),
    ('education', 'Boys’ High School No. 3', '1905', 'Academy of Music, Theatre and Fine Arts', ''),
    ('culture', 'Boys’ Gymnasium No. 1', '1833', 'National Museum of History and Archaeology', ''),
    ('education', 'Administration of the dedicated monasteries’ estates “Athos Holy Mountain”', '1898', 'M. Koțiubinski Theoretical High School', ''),
    ('faith', 'Chapel of the girls’ gymnasium', '1895', 'St. Teodora de la Sihla Church', '1991'),
    ('faith', 'Gubernia’s Revision Chamber', '1900', 'Dental Polyclinic', ''),
    ('culture', 'V. Calmuțchi Pulmonary Hospital', '1887', 'Management of the National Museum of Ethnography and Natural History', ''),
    ('faith', '“Red Cross of Harbovat” nurses’ community', '1910', 'Building of the Ministry of Health', '1940'),
    ('offices', 'Gubernia Administration of Bessarabia', '1904', 'Research and Technological Design Institute for the Food Industry', '1997'),
    ('offices', 'Peasant Land Bank', '1911', 'Supreme Court of Justice', ''),
    ('culture', 'Hertza House', '1906', 'Part of the National Museum of Fine Arts', ''),
    ('offices', 'Schmidt House', '1894', 'Private house, a protected architectural monument', ''),
    ('offices', 'Catargi House', '1854', 'Office building', ''),
    ('offices', 'Bals Orphanage', '1900', 'Office building', ''),
    ('offices', 'Talmud Torah school', '', 'Office building', ''),
    ('faith', 'Former synagogue', '', 'KEDEM Jewish Center', ''),
    ('offices', 'Boarding school for railway workers’ children', '', 'Chișinău Department of Education, Youth and Sport', ''),
    ('education', 'Urban School No. 2', '', 'Prometeu-Prim High School', ''),
    ('education', 'Home for the elderly', '1897', 'Block 2 of the Academy of Music, Theatre and Fine Arts', ''),
    ('offices', 'Steam Mill', '', 'Office building', ''),
]
LANDMARK_SOURCES = 'Sources: Chișinău Encyclopedia (Museum, 1997), wikipedia.org, oldchisinau.com, monument.sit.md.'

ERAS = [
    ('1436–1739 · A village grows into a market town', [
        ('17 July 1436', 'First documentary mention of Chișinău as a village.'),
        ('1466', 'Second mention, in a property document from the chancery of Stephen the Great (Ștefan cel Mare).'),
        ('1616', 'The village is bought by the great treasurer Constantin Roșca.'),
        ('1641', 'Chișinău becomes an estate of the St. Vineri Monastery in Iași.'),
        ('Late 17th century', 'After the trade routes move, Chișinău becomes a market town.'),
        ('Early 18th century', 'It becomes an important commercial centre of the country.'),
        ('1739', 'The town expands, taking in neighbouring villages such as Buiucani, Visterniceni, Muncești and Malina. It is still more rural than urban.'),
    ]),
    ('19th century · A European city takes shape', [
        ('Early 19th century', 'The town spreads along the right bank of the Bîc and has six churches. The Donici boyar builds the first house with an upper floor.'),
        ('1803', 'The first princely school opens, with two teachers of Moldovan and Greek.'),
        ('1818', 'After the annexation to the Russian Empire, Chișinău is proclaimed the administrative centre of Bessarabia, with a Metropolis, a seminary and a printing house.'),
        ('1830–1836', 'Straight streets appear by European standards, towards today’s Ștefan cel Mare Boulevard. The cathedral is built and the public garden laid out around it.'),
        ('Second half of the century', 'The architect Alexander Bernardazzi changes the face of the city.'),
        ('1871', 'The railway station is built.'),
        ('1889', 'A horse-drawn tram line opens on the main street.'),
    ]),
    ('20th century · From union to independence', [
        ('1918', 'Sfatul Țării (the Country Council) meets in the city; after the union with Romania, Chișinău gradually regains its Romanian character.'),
        ('1934', 'The first academic research institution in Bessarabia is founded here.'),
        ('1940', 'Following the Molotov–Ribbentrop Pact, Chișinău takes on the look of a Soviet capital.'),
        ('1960s–1970s', 'State institutions and new neighbourhoods are built; trolleybus, bus, rail and air links grow.'),
        ('1991', 'After large demonstrations on the Great National Assembly Square, Chișinău becomes the capital of an independent state. Embassies and international organisations open.'),
    ]),
]
NAME_INTRO = 'Chișinău is one of the few cities whose name has not changed through the centuries. Where it comes from is still debated:'
# (word, language, meaning): the same four theories as the client's text
NAME_THEORIES = [
    ('chișeni', 'Ukrainian', 'A pocket: Ukrainian, Armenian, Jewish and Moldovan merchants gathered here to trade and fill their pockets.'),
    ('Cîșla Nouă', 'Romanian', 'The new sheepfold.'),
    ('keșene / keșen', 'Tatar', 'A chapel on a tomb or mausoleum / a hermitage or monastery.'),
    ('Kisjenő (Keszen, Kiszinel)', 'Hungarian', 'A name with a Hungarian suffix, perhaps “little Ieno”.'),
]

PEOPLE = [
    ('f-music', 'Ion & Doina Aldea-Teodorovici', 'Singers who lived in the city, famous for their patriotic songs.'),
    ('f-church', 'Gavriil Bănulescu-Bodoni', 'Bishop of Bessarabia, lived in Chișinău.'),
    ('f-compass', 'Alexander Bernardazzi', 'Architect who lived here and designed buildings in Chișinău.'),
    ('f-music', 'Maria Bieșu', 'World-famous soprano, soloist of the Chișinău Opera and Ballet Theatre.'),
    ('f-school', 'Natalia Dadiani', 'Teacher, lived and taught in Chișinău.'),
    ('f-book', 'Bogdan Petriceicu Hasdeu', 'Writer, linguist and encyclopedist who lived and worked in the capital.'),
    ('f-book', 'Alexei Mateevici', 'Poet and patriot who worked in Chișinău.'),
    ('f-film', 'Lewis Milestone (Lev Milstein)', 'Film director born in Chișinău, Oscar winner.'),
    ('f-book', 'Constantin Negruzzi', 'Writer who lived in Chișinău.'),
    ('f-crown', 'Natalia Obrenović', 'Queen of Serbia, born Keșcu, lived in Chișinău.'),
    ('f-brush', 'Alexandru Plămădeală', 'Painter and sculptor, born and worked in Chișinău.'),
    ('f-book', 'Alexander Pushkin', 'Russian writer who was exiled to Chișinău.'),
    ('f-book', 'Alecu Russo', 'Writer and folklorist born in Chișinău.'),
    ('f-mayor', 'Carol Schmidt', 'Mayor of the city.'),
    ('f-compass', 'Alexey Shchusev', 'Architect born in Chișinău.'),
    ('f-book', 'Grigore Vieru', 'Poet who lived and wrote in Chișinău.'),
]

TOURS = ['chisinau-cojusna', 'chisinau-asconi', 'milestii-mici-wine-cellars-and-private-gallery-by-petru-costin']
