# MICE & sport travel pages: the client's text, word for word.
# Sources (Drive, folder "NEW web sait Enjoy Moldova_for Igor"): "MICE presentation_for IGOR.docx" (11.11.2026)
# and "Football presentation_NEW 2026.docx" (11.11.2026). Rule from Igor (19.11.2026): use it complete, nothing shortened.

# ---- Our services (MICE & Conference Packages)
SERVICES = [
    ('Conference Venue & Meeting Facilities', 'Selection and booking of conference venues, meeting rooms and event spaces.', '/img/unsplash/conference-audience.jpg'),
    ('Audio-Visual & Technical Support', 'Sound systems, microphones, projectors, screens, lighting and technical assistance.', '/img/unsplash/svc-av.jpg'),
    ('Accommodation', 'Hotel reservations and room allocation for conference participants.', '/img/unsplash/svc-hotel-room.jpg'),
    ('Catering Services', 'Coffee breaks, business lunches, buffet receptions and gala dinners.', '/img/unsplash/svc-catering.jpg'),
    ('Transportation & Transfers', 'Airport transfers, hotel-to-venue transportation and group logistics.', '/img/unsplash/svc-transfer.jpg'),
    ('Registration & On-Site Assistance', 'Participant registration, welcome desk, coordination and on-site support.', '/img/unsplash/svc-registration.jpg'),
    ('Interpretation & Translation Services', 'Multilingual interpreters and translation support for international events.', '/img/unsplash/svc-interpreting.jpg'),
    ('Conference Materials & Branding', 'Name badges, printed materials, signage and branded event elements.', '/img/unsplash/svc-materials.jpg'),
    ('Social & Networking Programs', 'Welcome receptions, networking dinners and evening entertainment.', '/img/unsplash/svc-networking.jpg'),
    ('Pre-and Post-Conference Tours', 'Guided city tours, winery visits and cultural experiences across Moldova.', '/img/cricova.jpg'),
]
SERVICES_TAGLINE = 'Flexible Packages | Tailor-Made Solutions | Professional On-Site Coordination'

WHY_US = [
    ('Experience You Can Rely On', 'Established in 2001, we bring extensive experience in tourism, business travel and destination management.'),
    ('Local Expertise & Venue Knowledge', 'We know Moldova\'s event infrastructure and can recommend suitable venues for conferences, seminars, workshops, business meetings and corporate events, tailored to your group\'s size, format and requirements.'),
    ('Reliable Technical Partners', 'Through our network of trusted local suppliers, we coordinate professional audiovisual equipment, sound systems, lighting, presentation technology and other technical requirements to support the smooth delivery of your event.'),
    ('One Partner for All Your Needs', 'From venue selection and accommodation to transportation, catering, technical arrangements and social activities, we bring the essential elements of your event together through one local point of contact.'),
    ('Tailor-Made Travel Solutions', 'Every program is designed around your objectives, schedule, group size and budget and adapted to individual travelers, groups and corporate clients.'),
    ('Quality & Attention to Detail', 'We value reliability, punctuality, clear communication and careful coordination at every stage.'),
    ('Beyond the Business Agenda', 'We enrich corporate programs with wine experiences, gastronomy, cultural discoveries and team-building activities that showcase the best of Moldova.'),
]
WHY_US_CLOSING = ['We help our partners save time, simplify coordination and create rewarding experiences for their clients in Moldova.',
                  'Your objectives. Our local expertise. Every detail coordinated.']

# ---- Hotels & venues: the client's list, word for word ("MICE_VENUES.docx", 10.12.2026). No links to venue websites (client rule).
# Radisson is shown with 5 stars (the document says 4; Igor, 10.12.2026). maib park has no accommodation row in the document, so none is shown.
VENUES_INTRO = 'From modern conference facilities to distinctive wineries and inspiring countryside locations, Moldova offers a variety of settings for business events, corporate gatherings and incentive experiences.'
VENUES_SHORT = 'Discover selected venues for your meetings, conferences and corporate events in Moldova.'
# (photo, name, location, venue type, capacity, facilities, suitable for, accommodation, filter types)
VENUES = [
    ('radisson', 'Radisson Blu Leogrand hotel 5★', 'Chișinău', 'Hotel, convention center', 'Max 1000 pax theatre style',
     '6 conference rooms, 3 meeting rooms, banquet hall', 'Meetings, conferences', 'On-site (143 rooms)', 'hotel centre'),
    ('courtyard', 'Courtyard by Marriott 4★', 'Chișinău', 'Hotel, conference venue', 'Max. 180 pax – theatre style',
     '4 event rooms, AV equipment, business services', 'Meetings, conferences, corporate events', 'On-site (118 rooms)', 'hotel'),
    ('mercure', 'Mercure Chisinau Center Jazz Hotel 4★', 'Chișinău', 'Hotel, conference venue', 'Max. 130 pax – theatre style',
     '3 meeting rooms, screens, projectors, business corner', 'Meetings, conferences, seminars', 'On-site (74 rooms)', 'hotel'),
    ('ibis', 'ibis Styles 4★', 'Chișinău', 'Hotel, conference venue', 'Max. 100 pax theater style',
     '3 meeting rooms, high-speed Wi-Fi', 'Meetings, conferences, seminars', 'On-site (78 rooms)', 'hotel'),
    ('berds', 'BERD’S Hotel 5★', 'Chișinău', 'Luxury boutique hotel, conference venue', 'Up to 70 pax – theatre style',
     '1 conference room, integrated sound system, natural daylight', 'Business meetings, conferences, training sessions, networking events', 'On-site (33 rooms)', 'hotel'),
    ('mimi', 'MIMI Hotel 4★', 'Chișinău', 'Hotel, business and conference centre', 'Max. 150 pax theater style',
     '6 conference rooms, AV equipment, catering, coffee breaks', 'Meetings, conferences, seminars, corporate events', 'On-site (108 rooms)', 'hotel centre'),
    ('bristol', 'Bristol Central Park Hotel 4★', 'Chișinău', 'Hotel, conference venue', 'Max. 150 pax – theatre style',
     '3 conference halls, projector, audio system', 'Meetings, conferences, seminars', 'On-site (119 rooms)', 'hotel'),
    ('vispas', 'VisPas Hotel 4★', 'Chișinău', 'Hotel, conference and banquet venue', 'Max. 220 pax – theatre style',
     '4 conference rooms, banquet facilities', 'Meetings, conferences, banquets', 'On-site (39 rooms)', 'hotel'),
    ('urban', 'URBAN Business Center', 'Chișinău', 'Business and conference centre', 'Max. 200 pax theatre style',
     '5 conference rooms, AV equipment, restaurant, underground parking', 'Conferences, meetings, workshops, corporate events', 'Not available on-site', 'centre'),
    ('summit', 'Summit Events & Conference Centre', 'Chișinău', 'Conference and event centre', 'Max. 270 pax theatre style',
     '4 conference rooms, AV equipment, technical support, catering', 'Conferences, forums, seminars, corporate events', 'Nearby / associated boutique hotel', 'centre'),
    ('artcor', 'ARTCOR Creative Hub', 'Chișinău', 'Creative hub, event, conference and cultural centre', 'Max. 70 pax theatre style',
     'Main hall, concert hall, small event spaces, LED wall, projector, sound system', 'Workshops, conferences, presentations, creative events', 'Not available on-site', 'centre'),
    ('maibpark', 'maib park', 'Chișinău', 'Business centre, conference and event venue', 'Max 220 pax theater style',
     '2 conference rooms, sound system, coffee-break area, AV technical support', 'Conferences, presentations, corporate events, business meetings', '', 'centre'),
    ('castelmimi', 'Castel Mimi Wine Resort', 'Bulboaca village, Anenii Noi', 'Winery, event and conference venue', 'Max. 350 pax',
     'Indoor and outdoor event spaces, tasting rooms, restaurant', 'Corporate events, conferences, gala dinners, incentives', 'On-site (7 lodges, 21 hotel rooms)', 'winery'),
    ('cricova', 'Cricova Winery', 'Cricova village', 'Winery, event and conference venue', 'Max. 120 pax',
     'Tasting halls, conference rooms, restaurant', 'Corporate events, meetings, presentations, wine experiences', 'Not available on-site', 'winery'),
    ('cojusna', 'Chateau Cojușna winery', 'Cojușna, Strășeni District', 'Winery, hotel and conference venue', 'Up to 70 pax – fixed boardroom setup',
     'LCD screens, professional audio system, speaker lectern', 'Business meetings, conferences, seminars, corporate events', 'On-site (18 rooms)', 'winery hotel'),
    ('codru', 'Codru Tourist Complex', 'Burcuta village, Orhei', 'Hotel, conference and banquet venue', 'Max. 250 pax',
     '5 conference and event spaces, AV equipment, terraces', 'Conferences, corporate events, team building, private events', 'On-site (41 rooms)', 'hotel'),
    ('nortek', 'NORTEK Innovation and Technology Transfer Centre', 'Bălți', 'Innovation centre, conference and coworking space', 'Max. 120 pax – theater style',
     '2 Conference halls, 3 meeting rooms, LED screen, audio system', 'Conferences, meetings, workshops, presentations', 'Not available on-site', 'centre'),
    ('soroca', 'Central Hotel 3★', 'Soroca', 'Hotel and conference venue', 'Max. 50 pax – theatre style',
     '1 conference room, restaurant', 'Meetings, small corporate gatherings', 'On-site (15 rooms)', 'hotel'),
    ('russia', 'Hotel Russia 4★', 'Tiraspol', 'Hotel and conference venue', 'Max. 200 pax – theatre style',
     '2 conference rooms, restaurant, event facilities', 'Corporate gatherings, business meetings', 'On-site (59 rooms)', 'hotel'),
]
# the "Suitable for" filter groups the document's wording into four choices
VENUE_SUITS = [
    ('conferences', 'Conferences & forums', ('conferences', 'forums')),
    ('meetings', 'Business meetings', ('meetings', 'business meetings', 'small corporate gatherings', 'corporate gatherings')),
    ('training', 'Seminars, workshops & presentations', ('seminars', 'training sessions', 'workshops', 'presentations')),
    ('events', 'Corporate events, dinners & incentives', ('corporate events', 'gala dinners', 'banquets', 'networking events', 'creative events', 'private events', 'incentives', 'team building', 'wine experiences')),
]

# ---- Sport travel (Football presentation, 2026)
SPORT_LEAD = 'Your team. Your game. Our responsibility.'
SPORT_WHO = [
    'Enjoy Moldova by Solei Tourism is a Moldovan destination management company (DMC) specializing in sports travel, team logistics and hospitality services for international sports delegations visiting Moldova.',
    'Since 2009, we have been providing comprehensive travel and logistical support for professional football clubs, national teams, youth football teams competing in UEFA youth competitions, beach volleyball teams and other sports delegations.',
    'Our expertise combines accommodation, catering, transportation, airport assistance, training facility arrangements and on-site coordination, all tailored to the specific requirements of each team.',
    'Whether organizing a football team\'s away-match visit, accommodating a youth delegation or assisting sports teams participating in competitions in Chișinău and other parts of Moldova, we provide reliable local support from arrival to departure.',
    'We understand the specific requirements of professional football teams and the importance of precision, flexibility and timely coordination.',
]
SPORT_TEAMS_INTRO = 'Over the years, we have had the privilege of welcoming and assisting football associations, national teams and clubs from across Europe and beyond.'
SPORT_SERVED = [
    ('Professional Football Teams', 'Clubs and national teams visiting Moldova for international competitions and UEFA away matches.'),
    ('Youth Football Teams', 'Accommodation and logistical services for youth teams participating in UEFA youth competitions.'),
    ('Beach Volleyball Teams', 'Team accommodation and logistical support for beach volleyball delegations in Chișinău.'),
    ('Other Sports Delegations', 'Tailor-made arrangements for teams and delegations representing different sports.'),
]
# (title, subtitle, paragraphs before the list, list, paragraphs after the list, photo)
SPORT_SECTIONS = [
    ('Complete Team Travel & Logistics', 'One Local Partner. Every Detail Taken Care Of.',
     ['We provide comprehensive ground-handling and logistical services for international football teams visiting Moldova.', 'Our services include:'],
     ['Airport meet-and-greet and arrival coordination.', 'Express Lounge arrangements at Chișinău International Airport, subject to an extra charge.', 'Hotel accommodation and rooming coordination.',
      'Full-board catering and individually tailored meal arrangements.', 'Dedicated transportation for teams and delegations.', 'Training facilities and stadium arrangements.',
      'Match-day logistics and on-site coordination.', '24/7 assistance throughout the team\'s stay.'],
     ['From arrival to departure, we coordinate the essential elements of the team\'s visit through one dedicated local partner.'], '/img/unsplash/sport-team-travel.jpg'),
    ('Accommodation & Catering', 'Accommodation across Moldova - tailored to the team\'s needs and schedule.',
     ['We offer accommodation solutions in Chișinău and beyond the capital, selecting suitable hotels and accommodation facilities according to each team\'s sporting schedule, training locations, competition venues and specific requirements.',
      'Whether a team needs to stay in Chișinău or closer to a training facility or competition venue elsewhere in Moldova, we help identify and coordinate the most suitable accommodation options.',
      'Our catering arrangements go beyond standard hotel meal services.', 'We organize full-board catering and adapt meals to the team\'s preferences, dietary requirements and sporting schedule.',
      'Our catering services include:'],
     ['Full-board meals throughout the team\'s stay.', 'Individually tailored menus and dietary arrangements.', 'Meals served at the hotel.', 'Packed meals for away trips and excursions.',
      'Pizza, sandwiches and other convenient meal options when required.', 'Food delivery to stadiums and training facilities after training sessions.'],
     ['We make sure that players receive their meals wherever their schedule requires.'], '/img/unsplash/sport-catering.jpg'),
    ('Professional Transportation Services', 'Safe, Comfortable and Precisely Coordinated',
     ['Our dedicated travel and logistics team takes responsibility for organizing and coordinating transportation services for football teams and their delegations.',
      'We cooperate with reliable transportation companies and carefully selected professional drivers experienced in handling transfers for international football events.'],
     ['Modern, comfortable and fully air-conditioned vehicles.', 'Experienced, professional and responsible drivers.', 'Personal airport meet-and-greet.',
      'Dedicated transportation for players, coaching staff and management.', 'Transfers between the airport, hotel, stadiums and training facilities.', 'Transportation coordinated according to the team\'s schedule.'],
     ['Every transfer is carefully planned to ensure punctuality, comfort and smooth movement throughout the team\'s stay.', 'We take care of the journey, so the team can focus on the game.'], '/img/unsplash/svc-transfer.jpg'),
    ('Training Facilities & Stadium Arrangements', 'The Right Facilities for Effective Match Preparation',
     ['We assist international football teams with arranging and booking suitable training pitches, football grounds and stadiums for additional training sessions ahead of their matches in Moldova.',
      'To help teams make informed decisions, we also provide a comprehensive overview of available facilities, presenting the available options and relevant information about each venue.'],
     ['Booking of training pitches and stadiums.', 'Overview and presentation of available training facilities.', 'Assistance in selecting suitable venues according to the team\'s requirements.',
      'Coordination of training schedules and venue arrangements.'],
     ['Our local knowledge and direct coordination help teams find suitable facilities for their preparation.'], '/img/unsplash/sport-training.jpg'),
    ('Dedicated Coordination & 24/7 Support', 'Personal attention throughout the entire stay',
     ['At Enjoy Moldova by Solei Tourism, we understand that professional football teams require much more than standard travel arrangements. Every detail must be carefully planned, coordinated and adapted to the team\'s sporting schedule and specific requirements.',
      'We provide comprehensive operational support, including:'],
     ['Dedicated football team logistics coordinator.', 'Personal assistance from arrival to departure.', 'Continuous communication with team representatives.', 'On-site coordination of services.',
      '24/7 availability and support.', 'Overnight presence in Tiraspol when required.'],
     ['We believe that reliable service means being there whenever the team needs us.'], '/img/unsplash/sport-coordination.jpg'),
    ('Our Experience in Tiraspol', 'Reliable Local Support Beyond Chișinău',
     ['Our operational experience extends beyond the capital. We have successfully organized comprehensive ground-handling services for international football clubs travelling to Tiraspol for their away matches.',
      'Among the teams we have assisted over the last years are:'],
     ['Maccabi Tel Aviv FC & Maccabi Haifa – Israel', 'FC St. Gallen – Switzerland', 'Shakhtar Donetsk - Ukraine', 'Dundalk FC – Ireland', 'IF Elfsborg – Sweden',
      'NK Olimpija Ljubljana – Slovenia', 'Zira FC – Azerbaijan', 'FK Klaksvik and many others'],
     ['Our services included accommodation, transportation, catering, match-related logistics and dedicated on-site assistance.',
      'Understanding the specific logistical requirements of teams playing in Tiraspol, we ensure continuous coordination and personal support throughout their stay. When required, our coordinator accompanies the delegation and remains overnight in Tiraspol.'],
     '/img/commons/tiraspol-suvorov-square.jpg'),
]
SPORT_WHY_SUB = 'One Partner. Complete Coordination. Peace of Mind.'
SPORT_WHY = [
    ('Football Logistics Experience', 'Extensive practical experience in assisting international football teams and delegations.'),
    ('Individual Approach', 'Tailor-made arrangements adapted to each team\'s requirements and schedule.'),
    ('One Point of Contact', 'All essential local services coordinated through one dedicated partner.'),
    ('Carefully Selected Providers', 'Reliable hotels, transportation companies and service partners.'),
    ('Flexible Catering Solutions', 'Meals organized according to the team\'s schedule, preferences and dietary needs.'),
    ('Training Facility Coordination', 'Assistance with selecting and booking suitable training venues.'),
    ('Local Expertise', 'Operational knowledge of Chișinău, Orhei, Tiraspol and other destinations in Moldova.'),
    ('24/7 Assistance', 'Continuous support throughout the team\'s stay.'),
]
SPORT_CLOSING = ('Let\'s Work Together', 'Your Team Deserves Reliable Local Support.',
                 ['Whether you are planning a short away-match visit or a more complex football delegation program, Enjoy Moldova Team is ready to assist.',
                  'We take care of the arrangements on the ground, so your players and coaching staff can concentrate on what matters most — the game.'],
                 'Your Reliable Football Logistics Partner in Moldova.')
