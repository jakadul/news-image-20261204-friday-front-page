"""What the page says: the stories of Friday 4 December 2026, each with its number and its source.

Badges: CONFIRMED (two or more outlets), REPORTED (one outlet), OFFICIAL (the authority's own word),
CLAIM (one side, unverified), TODAY (scheduled for 4 Dec, outcome pending at render time).
"""

DATE = "Friday 4 December 2026"

# One line under the date: the day at a glance.
DEK = ("US sheds 6,000 jobs · India hikes to 6% · Kyiv mourns 13 · "
       "OpenAI report sinks Kospi 5% · Sara Duterte testifies")

NUMBERS = [
    ("−6,000", "US jobs in November"),
    ("6.00%", "India repo rate, +0.50 pt"),
    ("13", "dead mourned in Kyiv"),
    ("−5.0%", "Kospi close, Seoul"),
    ("5–6 days", "Gaza hospitals' fuel left"),
    ("2,000+", "police outside Manila Senate"),
]

# Panels: (scene, corner tag, region · topic, headline, one line, source, badge, map lon, map lat[, why])
LEAD = [
    ("jobs", "−6,000 JOBS", "UNITED STATES · ECONOMY",
     "US economy loses 6,000 jobs in November",
     "Forecast was +86,000. Jobless rate slips to 4.0% as the labour force shrinks; Sep–Oct cut by 78,000.",
     "BLS · CNBC · MORNINGSTAR", "OFFICIAL", -77.0, 38.9,
     "The Fed sets rates on 9 December."),
    ("rbi", "REPO 6.00%", "INDIA · ECONOMY",
     "India raises interest rates by half a point",
     "RBI lifts its repo rate from 5.5% to 6.0%, more than the quarter-point most expected.",
     "RBI · BUSINESS STANDARD", "OFFICIAL", 72.9, 19.1,
     "Growth forecast is raised to 7.5%."),
    ("mourn", "13 KILLED", "UKRAINE · WAR",
     "Kyiv holds a day of mourning for 13 dead",
     "Flags at half-mast after Russian strikes on 2–3 Dec hit homes and an Obolon mall.",
     "KYIV CITY ADMIN · IRISH TIMES", "CONFIRMED", 30.5, 50.4,
     "Moscow also says talks with Europe are 'hard to imagine'."),
]

PANELS = [
    ("market", "KOSPI −5.0%", "ASIA · MARKETS",
     "OpenAI report sinks Asian chip stocks",
     "Seoul ends a 6-day rally; Nikkei −2.7%, SoftBank −7%.",
     "KOREA TIMES · JOONGANG", "CONFIRMED", 127.0, 37.5),
    ("riyadh", "INTERCEPTED", "SAUDI ARABIA · YEMEN",
     "Saudis down Houthi cruise missile",
     "Shot down over the Riyadh region; no damage reported.",
     "SAUDI COALITION · AA", "OFFICIAL", 46.7, 24.7),
    ("hormuz", "MINE CLAIM", "IRAN · STRAIT OF HORMUZ",
     "Iran says a tanker hit a sea mine",
     "IRGC via Tasnim: ship blew up on the southern route.",
     "TASNIM · AA", "CLAIM", 56.3, 26.6),
    ("gaza", "5–6 DAYS", "GAZA · HEALTH",
     "Gaza hospitals near the end of fuel",
     "WHO fuel halted; storms flood 2,800+ tent shelters.",
     "UN · DEMOCRACY NOW", "REPORTED", 34.4, 31.4),
    ("nato", "5 SITES", "RUSSIA · NATO",
     "Satellites show Russia building up bases",
     "Five sites from Leningrad to the Arctic, near NATO's flank.",
     "REUTERS", "REPORTED", 33.0, 64.0),
    ("court_us", "SENTENCING", "UNITED STATES · JUSTICE",
     "Ex-adviser John Bolton faces sentence",
     "Classified-files plea; US seeks 5 years, defence probation.",
     "CBS · NPR · ABC", "TODAY", -76.9, 39.0),
    ("court_ph", "ON THE STAND", "PHILIPPINES · POLITICS",
     "VP Sara Duterte testifies at her trial",
     "Senate impeachment court; she denies unexplained wealth.",
     "GMA · MANILA TIMES", "CONFIRMED", 121.0, 14.6),
    ("beirut", "DAY OF RAGE", "LEBANON",
     "Hezbollah backers call a 'day of rage'",
     "After 3 days of Beirut clashes; 13 charged over explosives.",
     "DEMOCRACY NOW", "REPORTED", 35.5, 33.9),
    ("ship", "NO DEAL", "GLOBAL · CLIMATE",
     "UN shipping talks fail on a carbon price",
     "IMO pushes any carbon levy to 2029 at the earliest.",
     "REUTERS", "REPORTED", -0.1, 51.5),
    ("chess", "GAME 9", "SWITZERLAND · CHESS",
     "Sindarov leads Gukesh 5–3 in Geneva",
     "World title Game 9 today; first to 7½ points wins.",
     "FIDE · ESPN", "TODAY", 6.1, 46.2),
]

ALSO = [
    ("RUSSIA", "UK, French envoys summoned over 'fake' call", "AA"),
    ("N. KOREA", "Kim back in Pyongyang after China visit", "KCNA"),
    ("POLAND", "Army chief tells NATO it lacks air defence", "REUTERS"),
    ("JAPAN", "Nikkei −2.7%; SoftBank swings to −7%", "MLQ"),
    ("GERMANY", "Job vacancies below 1m, first since 2020", "AA"),
    ("US SENATE", "Nvidia board probe widened after Huang", "AA"),
    ("SYRIA", "US clears path to military aid", "DN"),
    ("GAZA", "Rain floods tents; UN chief 'alarmed'", "UN"),
    ("JORDAN", "2 US soldiers die in vehicle accident", "ARCENT"),
    ("UK", "8 Palestine Action backers guilty, £1m damage", "AA"),
    ("FRANCE", "Police detain scholar Andreas Malm in Paris", "DN"),
    ("S. AFRICA", "122 bodies found in shallow graves", "eNCA"),
    ("DR CONGO", "Kinshasa, Kampala try to ease tensions", "AA"),
    ("URUGUAY", "Mercosur summit in Montevideo", "MERCOPRESS"),
    ("TECH", "8 tech giants back post-quantum guidance", "AA"),
    ("SPAIN", "San Sebastián drops 2030 World Cup bid", "AA"),
]

NOT_TODAY = (
    "Huang's Senate hearing 3 Dec · Sarov nuclear-centre fire 3 Dec · Houthi strike on Syrian officers 3 Dec · "
    "González back in Caracas 3 Dec · Obolon mall strike 3 Dec"
)
