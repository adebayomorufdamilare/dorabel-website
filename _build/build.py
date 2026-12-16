"""Build the Dorabel static site into ../site.

Each page is written as folder/index.html so clean addresses like /services
work on the client's LiteSpeed host without rewrite rules.
Run: python3 -I build.py
"""
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://dorabel.co.uk"
PHONE_DISPLAY = "07949 937023"
PHONE_LINK = "+447949937023"
EMAIL = "info@dorabel.co.uk"

# Facts the client must confirm before launch. They show highlighted on the page.
def todo(text):
    return f'<span class="todo">{text}</span>'

COMPANY_NO = "16947409"  # Companies House, checked 17 Dec 2026
SUPPORT_EMAIL = "support@dorabel.co.uk"

# Carried over from the old site (dorabel.co.uk), 17 Dec 2026.
TAWK_ID = "6980c0d53c76db1c37e37bfc/1jgff2hf1"   # Tawk.to live chat, same account as before
GA_ID = "G-34FNNN5H9Y"                           # Google Analytics, loads only after the visitor accepts
GOOGLE_REVIEW_URL = "https://share.google/w0WRFdRL3lrR7M5VH"
# Web3Forms emails each form to Dorabel. Paste the access key from the Web3Forms
# account (the old site used one). Left empty, forms open a ready-written email instead.
WEB3FORMS_KEY = ""
FORM_MODE = "web3forms" if WEB3FORMS_KEY else "email"

# Testimonials from the old site. Turn on only once the client confirms these are
# real customers who agreed to be quoted: invented reviews break UK consumer law.
SHOW_TESTIMONIALS = True  # client confirmed 17 Dec 2026: real customers, agreed to be quoted
TESTIMONIALS = [
    ("Dorabel transformed our supply chain. Their coordination is unmatched.", "James Miller", "Operations Director"),
    ("Reliable, efficient, and professional. Dorabel is a partner we can trust.", "Sarah Thompson", "Business Owner"),
    ("Their transport support saved us time and money. Highly recommended.", "Michael Chen", "Logistics Manager"),
]


def form_hidden(subject):
    if not WEB3FORMS_KEY:
        return ""
    return (f'<input type="hidden" name="access_key" value="{WEB3FORMS_KEY}">'
            f'<input type="hidden" name="subject" value="{subject}">'
            '<input type="hidden" name="from_name" value="dorabel.co.uk">'
            '<input type="checkbox" name="botcheck" class="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">')


def head(title, desc, path):
    url = DOMAIN + path
    return f"""<!DOCTYPE html>
<html lang="en-GB" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#3a1c5a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Dorabel International">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/assets/img/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Barlow+Condensed:wght@600;700&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Barlow+Condensed:wght@600;700&display=swap">
<link rel="stylesheet" href="/assets/css/site.css">
<script>document.documentElement.classList.remove('no-js')</script>
</head>
<body>
<a class="skip" href="#main">Skip to the content</a>
"""


def header(current):
    def link(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    return f"""<header class="site-header">
  <div class="wrap">
    <a class="logo" href="/" aria-label="Dorabel International, home"><img src="/assets/logo/logo-white-with-text.svg" alt="Dorabel International Limited" width="245" height="51"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav">Menu</button>
    <nav id="nav" class="nav" aria-label="Main">
      {link('/services/', 'Services', 'services')}
      {link('/about/', 'About', 'about')}
      <a class="tel" href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a>
      <a class="btn" href="/quote/"{' aria-current="page"' if current == 'quote' else ''}>Get a price</a>
    </nav>
  </div>
</header>
<main id="main">
"""


FOOTER = f"""</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <img class="foot-logo" src="/assets/logo/logo-white-with-text.svg" alt="Dorabel International Limited" width="245" height="51">
        <p>Same-day couriers, man and van, and home and office moves, from Boroughbridge, North Yorkshire.</p>
      </div>
      <div>
        <h2>Services</h2>
        <ul>
          <li><a href="/services/#home">Residential moves</a></li>
          <li><a href="/services/#office">Office moves</a></li>
          <li><a href="/services/#same-day">Same-day courier</a></li>
          <li><a href="/services/#man-van">Man and van</a></li>
        </ul>
      </div>
      <div>
        <h2>Company</h2>
        <ul>
          <li><a href="/about/">About Dorabel</a></li>
          <li><a href="/quote/">Get a price</a></li>
          <li><a href="/review/">Leave a review</a></li>
          <li><a href="/privacy/">Privacy notice</a></li>
        </ul>
      </div>
      <div>
        <h2>Talk to us</h2>
        <ul>
          <li><a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li><a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a></li>
          <li>8 Kestrel Grove, Boroughbridge,<br>York YO51 9RX</li>
        </ul>
      </div>
    </div>
    <p class="legal">&copy; <span id="year">2026</span> Dorabel International Limited. Registered in England and Wales, company number {COMPANY_NO}. Registered office: 8 Kestrel Grove, Boroughbridge, York YO51 9RX.</p>
  </div>
</footer>
<div class="consent" id="consent" role="region" aria-label="Cookie choice" hidden>
  <p>Can we use Google Analytics to see which pages people use? It sets cookies. The site works the same either way. <a href="/privacy/#cookies">More in the privacy notice</a>.</p>
  <div class="consent-actions"><button class="btn" type="button" data-consent="yes">Accept</button><button class="btn btn-line" type="button" data-consent="no">No thanks</button></div>
</div>
<script>window.DORABEL = {{ ga: "{GA_ID}", tawk: "{TAWK_ID}" }};</script>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
"""


def use(new, old):
    """The new Flow picture once it is saved in site/assets/img, else the current one."""
    return new if (SITE / "assets/img" / new).exists() else old


def img(name, alt, w=1200, h=900, cls="", eager=False):
    # Until the Flow pictures arrive, fall back to the labelled placeholder.
    if not (SITE / "assets/img" / name).exists():
        name = name.rsplit(".", 1)[0] + ".svg"
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="/assets/img/{name}" alt="{alt}" width="{w}" height="{h}" {load} decoding="async">'


SERVICES = [
    ("home", "Residential moves",
     "Flats and houses, loaded, driven and carried in, with your furniture wrapped and protected for the trip.",
     "Good for a first flat, a family move, or a single wardrobe bought on the other side of the country."),
    ("office", "Office moves",
     "Desks, files and equipment moved on a timetable you agree with us, so the team can work the next day.",
     "Good for small offices, clinics and shops moving premises or clearing a floor."),
    ("same-day", "Same-day courier",
     "One van, one job. We collect and drive straight to the delivery address, with no depot stop on the way.",
     "Good for machine parts, signed documents, samples and anything that can’t wait until tomorrow."),
    ("man-van", "Man and van",
     "A van and a driver who helps you load and unload, for jobs too big for a car and too small for a removal crew.",
     "Good for a sofa from an online sale, a few boxes going into storage, or clearing out a room."),
]


def svc_card(key):
    s = next(x for x in SERVICES if x[0] == key)
    return f"""<article class="svc">
          <h4><a href="/services/#{s[0]}">{s[1]}</a></h4>
          <p>{s[2]}</p>
        </article>"""


FAQS = [
    ("Where do you cover?",
     "All of England, Scotland and Wales. We work from Boroughbridge by the A1(M), and for jobs outside the UK we book through partner carriers."),
    ("Can you do same-day?",
     "Yes, for time-critical jobs. Call us as early as you can on the day and we’ll tell you straight away whether a vehicle can make it."),
    ("Who carries my goods?",
     "Vetted carriers that Dorabel books and manages. Every one is insured for goods in transit, and we stay your single point of contact for the whole job."),
    ("How will I know it’s been delivered?",
     "We send updates while it’s on the road and a proof of delivery when it lands, with the name of the person who signed for it."),
    ("How do you price a job?",
     "By distance, size, weight and how soon it has to arrive. You get a fixed price before anything is booked, and that is the price you pay."),
    ("How soon can you start?",
     "Today. Send the details or call, and if it’s a regular run we can set up an account after the first job."),
]


def faq_block():
    items = "\n".join(
        f"""      <details>
        <summary>{q}</summary>
        <p>{a}</p>
      </details>""" for q, a in FAQS)
    return f"""<section class="night" id="questions">
  <div class="wrap faq">
    <div>
      <h2>Questions people ask before booking</h2>
      <p class="muted" style="margin-top:16px">Anything else, call <a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a> and ask a person.</p>
      <p style="margin-top:24px"><a class="btn btn-line arrow" href="/quote/">Get a price</a></p>
    </div>
    <div>
{items}
    </div>
  </div>
</section>
"""


CLOSER = f"""<section class="band-brand closer">
  <div class="wrap">
    <h2>Got something to move this week?</h2>
    <div class="actions">
      <a class="btn" href="/quote/">Get a price</a>
      <a href="tel:{PHONE_LINK}">or call {PHONE_DISPLAY}</a>
    </div>
  </div>
</section>
"""


CHEVRON = '<svg viewBox="0 0 40 40" aria-hidden="true"><path d="M6 4l16 16L6 36M18 4l16 16-16 16" fill="none" stroke="#d97706" stroke-width="6"/></svg>'


def words_band():
    words = ["Home moves", "Office moves", "Same-day courier", "Man and van"]
    cls = ['', ' class="o"']
    one = "".join(f'<span{cls[i % 2]}>{w}</span>{CHEVRON}' for i, w in enumerate(words))
    return f"""<div class="night words" aria-hidden="true">
  <div class="words-track">{one}{one}</div>
</div>
"""


def home():
    cards = {
        "home": (use("res-new-flat.jpg", "home-move.jpg"), "A Dorabel mover setting an armchair down in a new flat while the couple who live there laugh by the window", "50% 50%"),
        "office": (use("office-crates-in.jpg", "office-move.jpg"), "Dorabel movers wheeling purple crates through an open-plan office while the office manager points the way", "45% 50%"),
        "same-day": (use("sameday-motorway.jpg", "hero-van.jpg"), "A white Dorabel van on a UK motorway in early morning light", "50% 50%"),
        "man-van": (use("manvan-strapping.jpg", "man-and-van.jpg"), "A Dorabel driver strapping a wrapped wardrobe and boxes inside the van", "50% 50%"),
    }
    card_html = []
    for key, name, what, good in SERVICES:
        f, alt, pos = cards[key]
        w, h = {"res-new-flat.jpg": (895, 1120), "manvan-strapping.jpg": (895, 1120), "sameday-motorway.jpg": (1344, 756)}.get(f, (1152, 864))
        short = {
            "home": "Flats and houses, wrapped, carried in and set down.",
            "office": "Desks, files and IT, moved on your timetable.",
            "same-day": "Collected and driven straight there, the same day.",
            "man-van": "A van and a driver who helps you load and unload.",
        }[key]
        card_html.append(f"""      <article class="card">
        <img src="/assets/img/{f}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async" style="object-position:{pos}">
        <div class="card-body">
          <h3><a href="/services/#{key}">{name}</a></h3>
          <p>{short}</p>
          <span class="go arrow">See how it works</span>
        </div>
      </article>""")
    return head("Dorabel International | Home and office moves, same-day courier and man and van",
                "Residential and office moves, same-day couriers and man and van jobs across the UK, from Boroughbridge by the A1(M). Fixed price before you book.",
                "/") + header("home") + f"""
<section class="night hero">
  <div class="wrap">
    <h1>Home and office moves.<br><span class="accent">Same-day deliveries.</span></h1>
    <div class="hero-row">
      <p class="lede muted">Dorabel moves homes, offices and anything that has to arrive today, anywhere in the UK. We work from Boroughbridge, beside the A1(M), and you get a fixed price before anything is booked.</p>
      <div class="hero-actions">
        <a class="btn arrow" href="/quote/">Get a price</a>
        <a class="btn btn-line" href="tel:{PHONE_LINK}">Call {PHONE_DISPLAY}</a>
      </div>
    </div>
    <div class="hero-media">
      <figure class="hero-photo">
        <img src="/assets/img/hero-van.jpg" alt="A white Dorabel van at the kerb on a brick high street while the driver, holding a parcel, opens the back doors" width="1152" height="864" fetchpriority="high" decoding="async">
      </figure>
      <form class="quick" action="/quote/" method="get" data-validate novalidate>
        <h2>Where is it going?</h2>
        <div class="quick-grid">
          <div class="field">
            <label for="h-from">Collect from</label>
            <input id="h-from" name="from" data-kind="postcode" autocomplete="postal-code" autocapitalize="characters" placeholder="LS1 4AP" required data-empty="Add the collection postcode.">
            <p class="error" aria-live="polite"></p>
          </div>
          <div class="field">
            <label for="h-to">Deliver to</label>
            <input id="h-to" name="to" data-kind="postcode" autocapitalize="characters" placeholder="EC1A 1BB" required data-empty="Add the delivery postcode.">
            <p class="error" aria-live="polite"></p>
          </div>
        </div>
        <button class="btn arrow" type="submit">Get a price</button>
        <p class="alt">Price first. Nothing is booked until you say yes.</p>
      </form>
    </div>
  </div>
</section>

<section class="night statement">
  <div class="wrap">
    <p class="big">One phone number, one fixed price and a driver we know on every job. <span class="dim">Whether it&rsquo;s a parcel that can&rsquo;t wait or a whole house, you deal with the same people from the first call to the signature at the other end.</span></p>
    <a class="btn btn-line arrow" href="/about/">About Dorabel</a>
  </div>
</section>

<section class="night" id="services" style="padding-top:0">
  <div class="wrap">
    <div class="section-head">
      <h2>What we move</h2>
      <p class="muted">Four services, all run from the same office and the same number.</p>
    </div>
    <div class="cards">
{chr(10).join(card_html)}
    </div>
  </div>
</section>

<section class="night coverage" style="padding-top:0">
  <div class="wrap">
    <div>
      <h2>Beside the A1(M), so most of Britain is a day&rsquo;s drive</h2>
      <p class="lede muted" style="margin-top:20px">Boroughbridge sits at junction 48. Yorkshire and the North East are a morning&rsquo;s run, Scotland and the Midlands are an easy day, and London is a same-day job if we collect early.</p>
    </div>
    <div class="board" role="group" aria-label="Approximate road miles from Boroughbridge">
      <div class="board-top"><strong>From Boroughbridge</strong><span>A1(M) J48</span></div>
      <table>
        <caption>Approximate road miles</caption>
        <tbody>
          <tr><td>York</td><td>17</td></tr>
          <tr><td>Leeds</td><td>26</td></tr>
          <tr><td>Newcastle</td><td>70</td></tr>
          <tr><td>Manchester</td><td>72</td></tr>
          <tr><td>Birmingham</td><td>130</td></tr>
          <tr><td>Edinburgh</td><td>180</td></tr>
          <tr><td>London</td><td>210</td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="how" id="how">
  <div class="wrap how-grid">
    <div>
      <h2>How a job runs</h2>
      <p class="lede muted" style="margin-top:16px">Four steps, and you know the price before the second one.</p>
      <ol class="steps">
        <li><div><h3>Send the details</h3><p class="muted">From, to, what it is and when. Online or on the phone, it takes about two minutes.</p></div></li>
        <li><div><h3>Get a fixed price</h3><p class="muted">We reply with the price and a collection time. Nothing is booked until you say yes.</p></div></li>
        <li><div><h3>We collect</h3><p class="muted">An insured crew arrives at the agreed time, checks the load and wraps anything that needs it.</p></div></li>
        <li><div><h3>Signed at the other end</h3><p class="muted">You get updates on the way and a signed proof of delivery when it arrives.</p></div></li>
      </ol>
    </div>
    <figure class="how-photo">
      <img src="/assets/img/office-move.jpg" alt="Two Dorabel movers with a loaded trolley talking with an office manager by the lift" width="1152" height="864" loading="lazy" decoding="async" style="object-position:38% 50%">
      <p class="badge">The price we quote is the price you pay</p>
    </figure>
  </div>
  <div class="wrap">
    <div class="facts-strip">
      <div><strong>Fixed price</strong><span>agreed before anything is booked</span></div>
      <div><strong>Insured</strong><span>goods in transit cover on every job</span></div>
      <div><strong>Signed proof</strong><span>of delivery, with a name and a time</span></div>
    </div>
  </div>
</section>

<section class="night quote-band" id="price">
  <div class="wrap">
    <figure class="quote-photo">
      <img src="/assets/img/driver-parcel.jpg" alt="A smiling Dorabel driver in a purple polo holding out a parcel" width="923" height="1154" loading="lazy" decoding="async">
    </figure>
    <div class="quote-panel">
      <h2>Get a price today</h2>
      <p class="muted">Tell us the two postcodes and the kind of job. We reply with a fixed price and a collection time.</p>
      <form action="/quote/" method="get" data-validate novalidate>
        <div class="field">
          <label for="p-service">What kind of job?</label>
          <select id="p-service" name="service" required data-empty="Choose the kind of job.">
            <option value="">Choose one</option>
            {''.join(f'<option value="{k}">{n}</option>' for k, n, *_ in SERVICES)}
          </select>
          <p class="error" aria-live="polite"></p>
        </div>
        <div class="row">
          <div class="field">
            <label for="p-from">Collect from</label>
            <input id="p-from" name="from" data-kind="postcode" autocapitalize="characters" placeholder="YO51 9RX" required data-empty="Add the collection postcode.">
            <p class="error" aria-live="polite"></p>
          </div>
          <div class="field">
            <label for="p-to">Deliver to</label>
            <input id="p-to" name="to" data-kind="postcode" autocapitalize="characters" placeholder="M1 1AE" required data-empty="Add the delivery postcode.">
            <p class="error" aria-live="polite"></p>
          </div>
        </div>
        <button class="btn arrow" type="submit">Continue</button>
      </form>
      <p class="muted" style="margin-top:24px">In a hurry? Call <a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a>. For same-day jobs, ringing is quickest.</p>
    </div>
  </div>
</section>

{testimonials_block()}
{faq_block()}
{words_band()}""" + FOOTER


def testimonials_block():
    if not SHOW_TESTIMONIALS:
        return ""
    cards = "".join(f"""
      <figure class="say">
        <blockquote><p>&ldquo;{q}&rdquo;</p></blockquote>
        <figcaption><strong>{n}</strong><span>{r}</span></figcaption>
      </figure>""" for q, n, r in TESTIMONIALS)
    return f"""<section class="testimonials">
  <div class="wrap">
    <div class="section-head"><h2>What customers say</h2><p><a class="btn btn-line arrow" href="/review/">Leave a review</a></p></div>
    <div class="says">{cards}
    </div>
  </div>
</section>"""


def review():
    stars = "".join(f'<input type="radio" id="r{i}" name="rating" value="{i} out of 5"{" required" if i == 5 else ""}><label for="r{i}" title="{i} out of 5"><span class="sr">{i} out of 5</span></label>' for i in range(5, 0, -1))
    return head("Leave a review | Dorabel International",
                "Tell us how your move or delivery went. Your review helps us improve and helps other people choose a carrier.",
                "/review/") + header("review") + f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Leave a review</p>
  <h1>How did we do?</h1>
  <p class="lede muted">Tell us how your move or delivery went. It helps us get better, and it helps other people choose who to trust with their things.</p>
</div></div>
<div class="wrap quote-layout" style="padding-bottom:96px">
  <form data-validate data-mode="{FORM_MODE}" data-subject="Review" novalidate>
    {form_hidden("New review from dorabel.co.uk")}
    <fieldset class="field rating-field" data-empty="Choose a star rating.">
      <legend>Your rating</legend>
      <div class="stars">{stars}</div>
      <p class="error" aria-live="polite"></p>
    </fieldset>
    <div class="form-grid">
      <div class="field"><label for="v-name">Your name</label><input id="v-name" name="name" autocomplete="name" required data-empty="Add your name."><p class="error" aria-live="polite"></p></div>
      <div class="field"><label for="v-role">Company or role (optional)</label><input id="v-role" name="company" autocomplete="organization"><p class="error" aria-live="polite"></p></div>
      <div class="field full"><label for="v-title">Sum it up in a few words</label><input id="v-title" name="title" required data-empty="Add a short title, like &lsquo;Careful with our piano&rsquo;."><p class="error" aria-live="polite"></p></div>
      <div class="field full"><label for="v-text">Your review</label><textarea id="v-text" name="review" required data-empty="Write a line or two about the job."></textarea><p class="error" aria-live="polite"></p></div>
    </div>
    <button class="btn" type="submit" style="margin-top:32px">Send review</button>
    <p class="muted" style="margin-top:16px;font-size:15px">We may show your first name, rating and review on this site. See the <a href="/privacy/">privacy notice</a>.</p>
    <div class="done" id="done" tabindex="-1" hidden style="margin-top:32px">
      {"<h2>Thank you</h2><p>Your review is with us. If you have a minute, a Google review helps us even more.</p>" if WEB3FORMS_KEY else DONE_EMAIL}
    </div>
  </form>
  <aside class="aside-card">
    <h2>Rate us on Google</h2>
    <p>Google reviews help people nearby find us.</p>
    <p><a class="btn arrow" href="{GOOGLE_REVIEW_URL}" rel="noopener">Review us on Google</a></p>
    <p class="muted">Something went wrong on a job? Call <a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a> and we&rsquo;ll put it right.</p>
  </aside>
</div>
""" + FOOTER


def services():
    imgs = {
        "home": (use("res-family-door.jpg", "home-move.jpg"), "Two Dorabel movers carrying a wrapped mattress to a family's front door, with the van parked behind"),
        "office": (use("office-loading-bay.jpg", "office-move.jpg"), "Two Dorabel movers lifting a wrapped desk into the van outside an office building, with purple crates on the pavement"),
        "same-day": (use("sameday-handover.jpg", "van-sameday.jpg"), "A Dorabel courier handing a parcel to a clinic receptionist, who signs for it on his phone"),
        "man-van": (use("manvan-student.jpg", "man-and-van.jpg"), "A Dorabel driver and a student carrying a flat-pack box to the van outside a row of student houses"),
    }
    tell = {
        "home": ["Both addresses, with floor numbers and lift access", "A rough list of the big items", "Your moving date and keys time"],
        "office": ["Both addresses and any building access rules", "Desks, IT and files to move", "When the team needs to be working again"],
        "same-day": ["Collection and delivery postcodes", "What it is and roughly how big", "The latest time it can arrive"],
        "man-van": ["Both addresses, with floor numbers and stairs", "What&rsquo;s going, roughly item by item", "Whether you&rsquo;ll help carry or need two people"],
    }
    blocks = []
    for i, (key, name, what, good) in enumerate(SERVICES):
        f, alt = imgs[key]
        items = "".join(f"<li>{t}</li>" for t in tell[key])
        blocks.append(f"""<div class="wrap svc-detail{' flip' if i % 2 else ''}" id="{key}">
  <div class="svc-media">{img(f, alt, 1152, 864)}</div>
  <div>
    <h2>{name}</h2>
    <p class="lede">{what}</p>
    <p class="muted" style="margin-top:16px">{good}</p>
    <h3 style="margin-top:32px">For a price, tell us</h3>
    <ul>{items}</ul>
    <p style="margin-top:24px"><a class="btn arrow" href="/quote/?service={key}">Get a price for this</a></p>
  </div>
</div>""")
    return head("Services | Dorabel International",
                "Residential moves, office moves, same-day courier and man and van jobs across the UK.",
                "/services/") + header("services") + f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Services</p>
  <h1>What we move, and what we need to know to price it</h1>
  <p class="lede muted">Four services. Each one ends the same way: a fixed price before you book and a signed proof of delivery at the other end.</p>
</div></div>
{chr(10).join(blocks)}
{faq_block()}
{CLOSER}""" + FOOTER


def about():
    return head("About | Dorabel International",
                "Dorabel International Limited is a UK transport company in Boroughbridge, North Yorkshire, started in 2025.",
                "/about/") + header("about") + f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / About</p>
  <h1>A small transport company that picks up the phone</h1>
  <p class="lede muted">Dorabel International Limited started in 2025 in Boroughbridge, North Yorkshire, beside junction 48 of the A1(M).</p>
</div></div>
<section style="padding:0">
  <div class="wrap svc-detail">
    <div class="svc-media">{img('hero-van.jpg', 'A Dorabel van and driver on a delivery', 1152, 864)}</div>
    <div>
      <h2>Why we started</h2>
      <p class="lede">Most people who book a courier have had the same bad day: a price that changed after collection, a parcel that sat in a depot overnight, and nobody to ring when it went wrong.</p>
      <p class="muted" style="margin-top:16px">Dorabel works the other way round. You get the price first and it doesn&rsquo;t move. Your goods go with a driver we know. And the person you spoke to when you booked is the person you call if anything changes.</p>
      <p class="muted">Dorabel was founded by Robert Christian, the company&rsquo;s director, and is run from Boroughbridge.</p>
    </div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="section-head"><h2>What we hold ourselves to</h2></div>
    <div class="values">
      <article><h3>The quoted price is the price</h3><p>If something about the job changes, we tell you before we do it, not on the invoice.</p></article>
      <article><h3>One contact from start to finish</h3><p>Even when a partner carrier drives the job, you deal with Dorabel and we chase it.</p></article>
      <article><h3>Insured on every job</h3><p>Every vehicle carrying your goods is covered for goods in transit.</p></article>
      <article><h3>Safe and legal on the road</h3><p>We follow UK transport rules and DVSA standards, from vehicle checks to drivers&rsquo; hours. Speed never comes before safety.</p></article>
      <article><h3>Planned around your job</h3><p>We ask how your move or your business works before we plan it, instead of fitting you into a standard package.</p></article>
      <article><h3>Proof, not promises</h3><p>A signed proof of delivery on every job, with the time and the name of the person who took it in.</p></article>
    </div>
  </div>
</section>
<section id="company">
  <div class="wrap facts">
    <div><h2>Company details</h2></div>
    <dl>
      <dt>Registered name</dt><dd>Dorabel International Limited</dd>
      <dt>Company number</dt><dd>{COMPANY_NO}</dd>
      <dt>Registered office</dt><dd>8 Kestrel Grove, Boroughbridge, York YO51 9RX</dd>
      <dt>Phone</dt><dd><a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a></dd>
      <dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a></dd>
    </dl>
  </div>
</section>
{CLOSER}""" + FOOTER


DONE_EMAIL = f"""<h2>Your email is ready to send</h2>
      <p>Your email app has opened with the details filled in. Press send and we&rsquo;ll reply. If nothing opened, email <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a>.</p>"""
DONE_SENT = f"""<h2>Thanks, we&rsquo;ve got it</h2>
      <p>We&rsquo;ll reply with a price and a collection time. For anything urgent, call <a href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a>.</p>"""


def quote():
    opts = "".join(f'<option value="{k}">{n}</option>' for k, n, *_ in SERVICES)

    def field(id_, label, inp, full=False, hint=""):
        h = f'<p class="hint" id="{id_}-hint">{hint}</p>' if hint else ""
        return f"""<div class="field{' full' if full else ''}">
          <label for="{id_}">{label}</label>{h}
          {inp}
          <p class="error" aria-live="polite"></p>
        </div>"""
    return head("Get a price | Dorabel International",
                "Send the collection and delivery details and Dorabel replies with a fixed price and a collection time.",
                "/quote/") + header("quote") + f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Get a price</p>
  <h1>Get a fixed price</h1>
  <p class="lede muted">Tell us where it&rsquo;s going and what it is. We reply with a price and a collection time, and nothing is booked until you say yes.</p>
</div></div>
<div class="wrap quote-layout" style="padding-bottom:96px">
  <form data-validate data-mode="{FORM_MODE}" data-subject="Price request" novalidate>
    {form_hidden("New price request from dorabel.co.uk")}
    <fieldset>
      <legend>The job</legend>
      <div class="form-grid">
        {field('q-service', 'Service', f'<select id="q-service" name="service" required><option value="">Choose one</option>{opts}<option value="other">Something else</option></select>', True)}
        {field('q-from', 'Collection postcode', '<input id="q-from" name="from" data-kind="postcode" autocapitalize="characters" placeholder="LS1 4AP" required>')}
        {field('q-to', 'Delivery postcode', '<input id="q-to" name="to" data-kind="postcode" autocapitalize="characters" placeholder="EC1A 1BB" required>')}
        {field('q-date', 'Collection date', '<input id="q-date" name="date" type="date" required>')}
        {field('q-time', 'Latest delivery time (optional)', '<input id="q-time" name="time" type="time">')}
        {field('q-what', 'What are we moving?', '<textarea id="q-what" name="what" required aria-describedby="q-what-hint"></textarea>', True, 'Sizes and weights help. For example: a two-seater sofa, a double bed and about 15 boxes.')}
      </div>
    </fieldset>
    <fieldset>
      <legend>Where we send the price</legend>
      <div class="form-grid">
        {field('q-name', 'Your name', '<input id="q-name" name="name" autocomplete="name" required>')}
        {field('q-company', 'Company (optional)', '<input id="q-company" name="company" autocomplete="organization">')}
        {field('q-email', 'Email', '<input id="q-email" name="email" type="email" autocomplete="email" inputmode="email" required>')}
        {field('q-phone', 'Phone', '<input id="q-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required>')}
      </div>
    </fieldset>
    <button class="btn" type="submit">Send for a price</button>
    <p class="muted" style="margin-top:16px;font-size:15px">We only use these details to price and run your job. See the <a href="/privacy/">privacy notice</a>.</p>
    <div class="done" id="done" tabindex="-1" hidden style="margin-top:32px">
      {DONE_SENT if WEB3FORMS_KEY else DONE_EMAIL}
    </div>
  </form>
  <aside class="aside-card">
    <h2>In a hurry?</h2>
    <p>For same-day jobs, ringing is quickest.</p>
    <p><a class="big" href="tel:{PHONE_LINK}">{PHONE_DISPLAY}</a></p>
    <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
    <p class="muted">8 Kestrel Grove, Boroughbridge, York YO51 9RX</p>
  </aside>
</div>
""" + FOOTER


def privacy():
    return head("Privacy notice | Dorabel International",
                "How Dorabel International Limited uses the details you give us.",
                "/privacy/") + header("privacy") + f"""
<div class="page-head"><div class="wrap">
  <p class="crumbs"><a href="/">Home</a> / Privacy notice</p>
  <h1>Privacy notice</h1>
  <p class="lede muted">How Dorabel International Limited uses the details you give us.</p>
</div></div>
<div class="wrap prose">
  <p>Dorabel International Limited (company number {COMPANY_NO}), 8 Kestrel Grove, Boroughbridge, York YO51 9RX, is responsible for the personal details you give us. Contact us about anything on this page at <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  <h2>What we collect</h2>
  <ul>
    <li>Your name, email, phone number and company, when you ask for a price or book a job.</li>
    <li>Collection and delivery addresses, and the name of the person who signs for a delivery.</li>
    <li>What you tell us about the goods.</li>
  </ul>
  <h2>Why we use it</h2>
  <p>To price your job, arrange and carry it out, send you updates and proof of delivery, and keep the records the law asks a business to keep. Our lawful basis is taking steps to enter into, and then carry out, a contract with you, plus our legal obligations for invoices and accounts.</p>
  <h2>Who we share it with</h2>
  <p>Only the carrier driving your job, who sees the addresses and contact details needed to collect and deliver. We don&rsquo;t sell your details or use them for marketing unless you ask us to.</p>
  <p>Some services handle details for us: Web3Forms delivers the forms on this site to our inbox, and Tawk.to runs the live chat, so it holds what you type in a chat.</p>
  <h2>How long we keep it</h2>
  <p>Job records are kept for six years for tax and accounting. Price requests that don&rsquo;t become a job are deleted after twelve months.</p>
  <h2>Your rights</h2>
  <p>You can ask to see, correct or delete your details, or object to how we use them. Email us and we&rsquo;ll reply within one month. If you&rsquo;re unhappy with our answer, you can complain to the Information Commissioner&rsquo;s Office at <a href="https://ico.org.uk/make-a-complaint/">ico.org.uk</a>.</p>
  <h2 id="cookies">Cookies</h2>
  <p>The live chat (Tawk.to) sets cookies so a conversation carries on as you move between pages. Google Analytics sets cookies to count visits and see which pages people use, and it only runs if you press Accept on the cookie message. Fonts are loaded from Google Fonts, which receives your IP address to send them.</p>
  <p><button class="btn btn-line" type="button" data-consent-reset>Change my cookie choice</button></p>
</div>
""" + FOOTER


def not_found():
    return head("Page not found | Dorabel International",
                "That page isn't here.", "/404") + header("") + f"""
<div class="page-head"><div class="wrap">
  <h1>Wrong turn</h1>
  <p class="lede muted">There&rsquo;s nothing at this address. It may have moved when we rebuilt the site.</p>
  <p style="margin-top:32px;display:flex;gap:16px;flex-wrap:wrap"><a class="btn" href="/quote/">Get a price</a><a class="btn btn-line" href="/">Go to the home page</a></p>
</div></div>
""" + FOOTER


HTACCESS = """# Dorabel: old addresses go to their new homes
ErrorDocument 404 /404.html
Options -Indexes
DirectoryIndex index.html
RewriteEngine On
RewriteRule ^booking/?$ /quote/ [R=301,L]
RewriteRule ^booking\\.html$ /quote/ [R=301,L]
RewriteRule ^contact/?$ /quote/ [R=301,L]
RewriteRule ^contact\\.html$ /quote/ [R=301,L]
RewriteRule ^leave-review/?$ /review/ [R=301,L]
RewriteRule ^leave-review\\.html$ /review/ [R=301,L]
RewriteRule ^(about|services)\\.html$ /$1/ [R=301,L]
"""

SITEMAP_PATHS = ["/", "/services/", "/about/", "/quote/", "/review/", "/privacy/"]


def main():
    pages = {
        "index.html": home(),
        "services/index.html": services(),
        "about/index.html": about(),
        "quote/index.html": quote(),
        "review/index.html": review(),
        "privacy/index.html": privacy(),
        "404.html": not_found(),
    }
    for rel, html in pages.items():
        p = SITE / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(html, encoding="utf-8")
    (SITE / ".htaccess").write_text(HTACCESS)
    # The same old addresses for Netlify, which ignores .htaccess
    (SITE / "_redirects").write_text(
        "/booking        /quote/   301\n/booking.html   /quote/   301\n"
        "/contact        /quote/   301\n/contact.html   /quote/   301\n"
        "/leave-review   /review/  301\n/leave-review.html /review/ 301\n"
        "/about.html     /about/   301\n/services.html  /services/ 301\n")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    urls = "".join(f"  <url><loc>{DOMAIN}{u}</loc></url>\n" for u in SITEMAP_PATHS)
    (SITE / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    print("built", len(pages), "pages into", SITE)


if __name__ == "__main__":
    main()
