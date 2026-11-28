"""Generate every page of the site from the data below. No third-party packages.

    python build.py

To show a contact email on the site, set it yourself before building (PowerShell):

    $env:SITE_EMAIL = "you@example.com"

Without it the pages offer LinkedIn and GitHub for contact. CV download buttons appear for the PDFs found in cv/.
Edit the project data here, then rebuild. Every figure comes from the README of the linked repository.
"""
import os
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = "https://abdullahwaheed0112.github.io"
GH = "https://github.com/abdullahwaheed0112/"
EMAIL = os.environ.get("SITE_EMAIL", "").strip()
LINKEDIN = "https://linkedin.com/in/abdullah-waheed-05a5a1416"
CATS = [("analysis", "Data Analysis"), ("science", "Data Science"), ("ml", "AI and ML"), ("software", "Software")]
CVS = [("Data-Analyst-CV", "CV: Data Analyst / BI"), ("Data-Science-CV", "CV: Data Science"), ("Machine-Learning-CV", "CV: Machine Learning")]

PROJECTS = [
    dict(slug="quickbite", repo="quickbite-delivery-analysis", title="QuickBite delivery analysis", cats="analysis science",
         role="Individual course assignment", image="quickbite.png", demo=("quickbite", "Explore the Simpson's paradox"),
         headline="Three budget proposals tested against 192,608 orders. None held up.",
         problem="Leadership wants to triple promo spending, hire 30% more riders in one city and declare an app release a success.",
         solution="Fixed eight data-quality faults, compared like with like inside each city, traced failures to app builds and wrote a two-page board memo.",
         result="Promo orders rate lower within every city, Lahore's delays come from distance, and one Android release raised cancellations from 3.4% to 9.5%.",
         facts=["Eight data-quality faults found, each logged with the rows affected", "City-adjusted rating gap for promos: -0.11 stars (95% CI -0.12 to -0.10)",
                "Recommended fatigue-aware dispatch, staged releases and a randomised promo test"],
         tools=["Python", "pandas", "statsmodels", "Matplotlib"],
         limits="Observational data with no cost or margin figures. Case-study company and course data.",
         figures=[("quickbite-release.png", "Cancellation rate by app build")]),
    dict(slug="heart", repo="heart-disease-prediction", title="Heart disease prediction", cats="science ml",
         role="Personal project", image="heart.png", demo=("heart", "Try the decision threshold"),
         headline="70% of a popular dataset was duplicate rows. Here is the honest score.",
         problem="A widely used copy of the data repeats 723 of its 1,025 rows, so the same patient lands in training and test data and scores look near perfect.",
         solution="Removed duplicates, verified reversed labels against the raw UCI file, then compared three models with cross-validation, a baseline and confidence intervals.",
         result="Logistic regression: 0.91 ROC AUC and 83.6% accuracy on 61 held-out patients (95% CI about 74 to 92%).",
         facts=["302 unique patients after cleaning", "The three models cannot be statistically separated on data this small",
                "Lowering the threshold from 0.5 to 0.3 cuts missed patients from 6 to 2 and doubles false alarms from 4 to 8"],
         tools=["Python", "scikit-learn", "XGBoost", "pandas"],
         limits="One clinic, a small test set and no external validation. A learning project, not a diagnostic tool.",
         figures=[("heart-confusion.png", "Confusion matrices on the 61 test patients")]),
    dict(slug="retail", repo="retail-dw-meshjoin", title="Retail data warehouse", cats="analysis software",
         role="Course project", image="retail.png", demo=None,
         headline="A streaming ETL that loaded 397,884 sales into a star schema without losing one.",
         problem="Sales must reach the warehouse soon after they happen, each needing customer and product details from tables assumed too large for memory.",
         solution="A multi-threaded Python ETL using the MESHJOIN algorithm, parking store batches on disk during overload, with 20 OLAP queries.",
         result="397,884 of 397,884 rows loaded in a clean run. Two cancelled orders were found to inflate revenue by 2.8%.",
         facts=["One fact table and five dimensions in MySQL", "Window functions and ROLLUP across 20 business queries",
                "Store, supplier, category and demographic attributes are generated, as the source lacks them"],
         tools=["Python", "MySQL", "MESHJOIN", "Matplotlib"],
         limits="No unit tests and no throughput comparison with another join method. The tables are small enough to fit in memory.",
         figures=[("retail-heat.png", "Revenue by weekday and hour")]),
    dict(slug="customer", repo="customer-behaviour-analysis", title="Customer shopping behaviour", cats="analysis",
         role="Personal project, synthetic data", image="customer.png", demo=None,
         headline="Does any customer group really spend more? Tested, not eyeballed.",
         problem="Marketing budgets chase groups that look valuable without checking that they spend more per purchase.",
         solution="Cleaned 3,900 purchases in Python, answered ten business questions in MySQL, tested each gap and built a Power BI dashboard.",
         result="Group averages sit within about $3 of each other and no spend gap is significant. Revenue follows customer counts.",
         facts=["Welch's t-test, ANOVA and chi-square with confidence intervals", "Claims in the first report that did not hold were corrected",
                "The dataset is synthetic: its Kaggle author states it was generated with ChatGPT"],
         tools=["Python", "SQL", "Power BI", "SciPy"],
         limits="Synthetic data, so no conclusion transfers to real shoppers.",
         figures=[("customer-spend.png", "Mean purchase amount by group, with 95% intervals")]),
    dict(slug="research", repo="hallucination-attribution-study", title="Where do AI agents go wrong?", cats="science ml",
         role="Co-authored research", image="research.png", demo=None,
         headline="Two blind labellers agreed only weakly on which step failed first.",
         problem="Finding the first wrong step of a multi-agent AI run means reading long logs, and nobody has measured whether a visual view helps.",
         solution="An offline study app with two equal-information views, a balanced item set from a public benchmark, shortcut checks and a blind label check.",
         result="Cohen's kappa 0.261 on 32 items. An 'always step 3' shortcut scored 56.1% on the raw pool; balancing cut it to 20.8%.",
         facts=["82 eligible traces, 34 selected with recorded seeds", "View equivalence checked by 6,439 automated comparisons",
                "I did most of the work; Chaudhary Abdul Moiz is co-author and second screener"],
         tools=["Python", "JavaScript", "statsmodels", "LaTeX"],
         limits="No participants have been recruited, so there is no result about which view helps. The study app is not published here.",
         figures=[("research-balance.png", "Balance of the selected item set")]),
    dict(slug="vectorview", repo="VectorView", title="VectorView", cats="ml science",
         role="Lab project, extended", image="vectorview.png", demo=None,
         headline="98.8% nearest-neighbour accuracy with no trained classifier.",
         problem="Keyword search cannot find images that merely look alike, and labelling every new image by hand does not scale.",
         solution="Turned images and text into CLIP embeddings and searched them by cosine similarity: image to image, KNN voting and text to image.",
         result="494 of 500 correct (leave-one-out); precision@5 of 0.978 against 0.096 for random ranking.",
         facts=["99.0% zero-shot accuracy from ten text prompts", "Two CLIP models compared on ranking metrics",
                "Exact in-memory search; the original lab run used Pinecone"],
         tools=["Python", "PyTorch", "Transformers", "CLIP"],
         limits="A small, easy dataset, so scores sit near the ceiling.",
         figures=[("vectorview-knn.png", "KNN accuracy against K")]),
    dict(slug="unispace", repo="UniSpace", title="UniSpace room booking", cats="software",
         role="Group project of three, extended on my own", image="unispace.png", demo=None,
         headline="A course app hardened with enforced roles, an audit trail and 94 tests.",
         problem="Bookings run on messages and slots get double-booked. The first version also let anyone act as admin.",
         solution="Server-enforced roles, hashed passwords, signed tokens, an approval workflow, database booking rules and a redesigned interface.",
         result="94 automated tests, and MySQL itself guarantees at most one approved booking per slot.",
         facts=["In the original submission I worked from the Flask backend to the frontend", "All work after the submission is mine",
                "Security fixes include plain-text passwords, open admin endpoints and stored XSS"],
         tools=["Flask", "MySQL", "pytest", "JavaScript"],
         limits="Not deployed; no rate limiting or password reset yet.",
         figures=[("unispace-admin.png", "The administrator's request queue")]),
    dict(slug="dustbin", repo="SmartDustbin", title="SmartDustbin", cats="ml software",
         role="Team project: hardware, then later testing", image="dustbin.gif", demo=("dustbin", "Throw trash in the simulator"),
         headline="A simulator showed the robot reacting to itself, and one change fixes it.",
         problem="A camera-guided bin could only be tried with the physical robot, so nobody could measure when its detection fails.",
         solution="Split the script into tested modules and added a software camera, a modelled robot and a 1,200-scene synthetic evaluation.",
         result="Average correct decisions rose from 77.0% to 85.5% once the robot's own body was ignored.",
         facts=["I built and tested the physical robot (ESP32, L298N, DC motors)", "A teammate wrote the original control script",
                "89 automated tests added later"],
         tools=["Python", "OpenCV", "ESP32", "pytest"],
         limits="The new numbers come from synthetic images and were not run on the hardware.",
         figures=[("dustbin-conditions.png", "One example of each evaluation condition")]),
    dict(slug="csv", repo="Parallel-CSV-parser-in-C", title="Parallel CSV parser", cats="software",
         role="Group project: ingester and reporter", image="csv.png", demo=None,
         headline="A pipe-read bug silently dropped half the input. Found and fixed.",
         problem="Aggregate sensor readings with cooperating processes. On a million rows the pipeline lost data and invented devices.",
         solution="Four processes over a FIFO, shared memory, semaphores and signals. The fix reads each message completely.",
         result="486,478 of 1,000,000 records processed before the fix; all of them afterwards, matching an independent check.",
         facts=["I wrote the ingester and the reporter", "The later fix is in a teammate's processor component",
                "About 0.3 to 0.6 s for 24 MB on WSL2; more threads did not make it faster"],
         tools=["C", "C++", "POSIX IPC", "pthreads"],
         limits="No unit tests; one input pattern; Linux only.",
         figures=[("csv-architecture.png", "Pipeline architecture")]),
]
BY_SLUG = {p["slug"]: p for p in PROJECTS}


def contact_buttons():
    mail = f'<a class="btn primary" href="mailto:{escape(EMAIL)}">Email me</a>' if EMAIL else ""
    primary = "" if EMAIL else " primary"
    return f'{mail}<a class="btn{primary}" href="{LINKEDIN}">LinkedIn</a><a class="btn" href="{GH.rstrip("/")}">GitHub</a>'


def cv_buttons(up=""):
    found = [(f, label) for f, label in CVS if (ROOT / "cv" / f"Abdullah-Waheed-{f}.pdf").exists()]
    return "".join(f'<a class="btn" href="{up}cv/Abdullah-Waheed-{f}.pdf" download>{label}</a>' for f, label in found)


def cv_section(heading_up=""):
    buttons = cv_buttons(heading_up)
    return f'<h2>Download my CV</h2><div class="actions">{buttons}</div>' if buttons else ""


def page(path, title, description, body, current="", scripts=()):
    depth = path.count("/")
    up = "../" * depth
    nav = [("Home", "index.html", "home"), ("Projects", "projects.html", "projects"), ("Demos", "demos.html", "demos"),
           ("About", "about.html", "about"), ("Contact", "about.html#contact", "contact")]
    links = "".join(f'<a href="{up}{href}"{" aria-current=" + chr(34) + "page" + chr(34) if key == current else ""}>{name}</a>' for name, href, key in nav)
    tags = "".join(f'<script src="{up}{s}"></script>' for s in ("assets/site.js",) + tuple(scripts))
    full = f"{title} | Abdullah Waheed" if current != "home" else title
    url = f"{SITE}/{'' if path == 'index.html' else path}"
    mail = f'<a href="mailto:{escape(EMAIL)}">{escape(EMAIL)}</a> · ' if EMAIL else ""
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full)}</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{escape(full)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{up}assets/style.css">
<script>try{{var t=localStorage.getItem("theme");if(t)document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap"><a class="brand" href="{up}index.html">Abdullah Waheed</a>
<nav aria-label="Main">{links}<button type="button" class="theme">Dark mode</button></nav></div></header>
<main id="main" class="wrap">
{body}
</main>
<footer><div class="wrap">Open to remote internships in data analysis, data science and AI/ML.
{mail}<a href="{LINKEDIN}">LinkedIn</a> · <a href="{GH.rstrip('/')}">GitHub</a></div></footer>
{tags}
</body>
</html>
'''
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8", newline="\n")


def card(p, up=""):
    demo = f' · <a href="{up}demos/{p["demo"][0]}.html">Live demo</a>' if p["demo"] else ""
    tags = "".join(f'<span class="tag">{escape(t)}</span>' for t in p["tools"])
    return f'''<article class="card" data-cats="{p["cats"]}">
<a class="shot" href="{up}projects/{p["slug"]}.html" tabindex="-1" aria-hidden="true"><img src="{up}assets/img/{p["image"]}" alt="" loading="lazy"></a>
<div class="body"><h3><a href="{up}projects/{p["slug"]}.html">{escape(p["title"])}</a></h3>
<p>{escape(p["headline"])}</p><p class="role">{escape(p["role"])}</p>
<p><a href="{up}projects/{p["slug"]}.html">Read more</a>{demo}</p><div class="tags">{tags}</div></div></article>'''


def home():
    stats = [("192,608", "delivery orders analysed", "quickbite"), ("397,884", "sales rows loaded, none lost", "retail"),
             ("70%", "duplicate rows caught", "heart"), ("94", "automated tests on a booking app", "unispace")]
    s = "".join(f'<a class="stat" href="projects/{slug}.html"><b>{v}</b><span>{t}</span></a>' for v, t, slug in stats)
    featured = "".join(card(BY_SLUG[k]) for k in ("quickbite", "heart", "retail", "vectorview", "research", "unispace"))
    mail = f'<a class="btn" href="mailto:{escape(EMAIL)}">Email me</a>' if EMAIL else f'<a class="btn" href="{LINKEDIN}">Contact on LinkedIn</a>'
    body = f'''<section class="hero">
<p class="eyebrow">BS Data Science · FAST NUCES, Islamabad · expected June 2028</p>
<h1>I check whether the data really supports the decision.</h1>
<p class="lead">I am looking for remote internships in data analysis and data science, then AI/ML and software. These projects show how I work: clean the data, test the claim, and say what it does not show.</p>
<div class="actions"><a class="btn primary" href="projects.html">See my projects</a><a class="btn" href="demos.html">Try the demos</a>{mail}</div>
<div class="stats">{s}</div></section>
<h2>Featured projects</h2><div class="grid">{featured}</div>
<p><a href="projects.html">All nine projects</a></p>
{cv_section()}'''
    page("index.html", "Abdullah Waheed: Data Science and Analytics", "BS Data Science student seeking remote internships. Projects in data analysis, data science, machine learning and software.", body, "home")


def projects_pages():
    chips = '<button type="button" class="chip" data-filter="all" aria-pressed="true">All</button>' + "".join(
        f'<button type="button" class="chip" data-filter="{k}" aria-pressed="false">{n}</button>' for k, n in CATS)
    body = f'<h1>Projects</h1><p class="lead">Each one states the problem, what was done, the result and my role.</p><div class="filters" role="group" aria-label="Filter projects">{chips}</div><div class="grid">{"".join(card(p) for p in PROJECTS)}</div>'
    page("projects.html", "Projects", "Nine projects in data analysis, data science, machine learning and software.", body, "projects")
    for p in PROJECTS:
        demo = f'<a class="btn primary" href="../demos/{p["demo"][0]}.html">{p["demo"][1]}</a>' if p["demo"] else ""
        psr = "".join(f"<div><h3>{h}</h3><p>{escape(p[k])}</p></div>" for h, k in [("Problem", "problem"), ("What was done", "solution"), ("Result", "result")])
        facts = "".join(f"<li>{escape(f)}</li>" for f in p["facts"])
        figs = "".join(f'<figure><img src="../assets/img/{f}" alt="{escape(c)}" loading="lazy"><figcaption>{escape(c)}</figcaption></figure>'
                       for f, c in [(p["image"], p["title"])] + p["figures"])
        body = f'''<p><a href="../projects.html">&larr; All projects</a></p>
<p class="eyebrow">{escape(p["role"])}</p><h1>{escape(p["title"])}</h1><p class="lead">{escape(p["headline"])}</p>
<div class="actions">{demo}<a class="btn" href="{GH}{p["repo"]}">Code and full write-up on GitHub</a></div>
<div class="psr">{psr}</div><h2>Details</h2><ul>{facts}</ul><p><strong>Tools:</strong> {escape(", ".join(p["tools"]))}</p>
<p class="note"><strong>Limitations.</strong> {escape(p["limits"])}</p>{figs}'''
        page(f"projects/{p['slug']}.html", p["title"], p["headline"], body, "projects")


def demos():
    items = [("quickbite", "Simpson's paradox, one click at a time", "See a discount look good nationally and reverse inside every city, then compare app builds week by week.", "quickbite.png"),
             ("heart", "Where should the threshold go?", "Move the decision threshold and watch missed patients trade against false alarms. A learning exercise, not medical advice.", "heart.png"),
             ("dustbin", "Throw trash at a robot bin", "Click to drop an object and watch the bin's fixed movement plan, including how far it misses.", "dustbin.gif")]
    cards = "".join(f'<article class="card"><a class="shot" href="demos/{k}.html" tabindex="-1" aria-hidden="true"><img src="assets/img/{img}" alt=""></a><div class="body"><h3><a href="demos/{k}.html">{t}</a></h3><p>{d}</p><p><a href="demos/{k}.html">Open demo</a></p></div></article>' for k, t, d, img in items)
    page("demos.html", "Demos", "Interactive demos that run in your browser.", f'<h1>Demos</h1><p class="lead">These run entirely in your browser. Nothing you do is sent anywhere.</p><div class="grid">{cards}</div>', "demos")

    page("demos/quickbite.html", "Demo: promo ratings", "An interactive view of Simpson's paradox in delivery ratings.", '''<p><a href="../demos.html">&larr; Demos</a></p>
<h1>Do discounts make customers happier?</h1><p class="lead">Average star rating of delivered orders, with and without a promo. Case-study data from a course assignment.</p>
<div class="panel"><div class="filters" role="group" aria-label="View"><button type="button" class="chip" data-view="national">1. National</button><button type="button" class="chip" data-view="city">2. Split by city</button><button type="button" class="chip" data-view="mix">3. Why it flips</button></div>
<div class="legend"><span><i style="background:var(--s3)"></i>No promo</span><span><i style="background:var(--s2)"></i>Promo</span></div>
<svg id="promo-chart" class="chart" role="img" aria-label="Dot plot of mean rating with and without promo; the table below has the same numbers"></svg>
<p id="promo-say" aria-live="polite"></p></div>
<h2>The numbers</h2><div class="scroll"><table id="promo-table"></table></div>
<h2>Was the app release a success?</h2><p>Share of orders cancelled each week, by app build. Tick builds on and off.</p>
<div class="panel"><div id="release-boxes" class="controls"></div><svg id="release-chart" class="chart" role="img" aria-label="Weekly cancellation rate by app build; Android 5.0.0 rises well above the others"></svg></div>
<p><a href="../projects/quickbite.html">About this project</a></p>''', "demos", ("assets/data/quickbite.js", "assets/demo-quickbite.js"))

    page("demos/heart.html", "Demo: decision threshold", "Explore the trade-off between missed cases and false alarms.", '''<p><a href="../demos.html">&larr; Demos</a></p>
<h1>Where should the threshold go?</h1><p class="note"><strong>Not medical advice.</strong> A learning exercise on 61 held-out patients from one clinic. It cannot assess anyone's health.</p>
<div class="panel"><div class="controls"><label>Model <select id="model"></select></label><label>Threshold <input type="range" id="threshold" min="0.05" max="0.95" step="0.01" value="0.5"> <output id="threshold-value"></output></label></div>
<div class="matrix"><div></div><div class="h">Flagged</div><div class="h">Not flagged</div>
<div class="h">Has disease</div><div class="c ok"><b id="tp"></b>caught</div><div class="c no"><b id="fn"></b>missed</div>
<div class="h">No disease</div><div class="c no"><b id="fp"></b>false alarms</div><div class="c ok"><b id="tn"></b>correctly cleared</div></div>
<div class="metrics"><div><b id="sens"></b><span>Sensitivity</span></div><div><b id="spec"></b><span>Specificity</span></div><div><b id="prec"></b><span>Precision</span></div><div><b id="acc"></b><span>Accuracy</span></div></div>
<p id="summary" aria-live="polite"></p><svg id="strip" class="chart" role="img" aria-label="Predicted probability for each test patient; hollow circles are wrong at the chosen threshold"></svg>
<p>Each dot is a patient. Hollow dots are wrong at the chosen threshold.</p></div>
<p><a href="../projects/heart.html">About this project</a></p>''', "demos", ("assets/data/heart.js", "assets/demo-heart.js"))

    page("demos/dustbin.html", "Demo: robot bin simulator", "Click to throw an object and watch a vision-guided bin's movement plan.", '''<p><a href="../demos.html">&larr; Demos</a></p>
<h1>Throw trash at a robot bin</h1><p class="lead">Click anywhere in the room. The bin picks a zone and runs a fixed, timed movement.</p>
<div class="panel"><div class="controls"><button type="button" class="chip" data-throw="351,41">Throw front</button><button type="button" class="chip" data-throw="113,176">Throw left</button><button type="button" class="chip" data-throw="573,176">Throw right</button><button type="button" class="chip" data-throw="228,447">Throw back</button><button type="button" class="chip" data-throw="320,240">Throw outside the zones</button>
<label>Assumed speed <input type="range" id="speed" min="80" max="320" step="10" value="200"> <output id="speed-value"></output> px/s</label></div>
<canvas id="room" width="640" height="480" aria-label="Top view of the room with four zones; use the buttons above to throw an object"></canvas>
<p id="dustbin-status" aria-live="polite">Choose a spot.</p></div>
<p class="note">This is a browser re-implementation of the project's zone rules and movement plans, not the Python program and not a recording of the robot. The real forward speed is unknown, so you can change it.</p>
<p><a href="../projects/dustbin.html">About this project</a></p>''', "demos", ("assets/demo-dustbin.js",))


def about():
    skills = [("Languages", "Python, SQL, C++, C, JavaScript"),
              ("Analysis and statistics", "pandas, NumPy, SciPy, statsmodels, hypothesis testing, confidence intervals"),
              ("Machine learning", "scikit-learn, XGBoost, PyTorch, Transformers, CLIP, cross-validation"),
              ("Data and visualisation", "MySQL, star schema, ETL, OLAP, Power BI, Matplotlib, Seaborn, Plotly"),
              ("Software", "Flask, REST APIs, pytest, Git, OpenCV")]
    rows = "".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k, v in skills)
    quickest = "The quickest way to reach me is email." if EMAIL else "The quickest way to reach me is LinkedIn."
    body = f'''<h1>About</h1>
<p class="lead">I am a BS Data Science student at FAST NUCES in Islamabad, Pakistan, expected to graduate in June 2028.</p>
<p>I like questions where the obvious answer might be wrong: a dataset with hidden duplicates, a discount that only looks effective, a program that quietly drops half its input. I am looking for remote internships in data analysis and data science first, then AI/ML and software.</p>
<h2>How I work</h2><div class="psr"><div><h3>Check the data first</h3><p>Duplicates, wrong units and reversed labels change answers more than model choice does.</p></div>
<div><h3>Show the uncertainty</h3><p>Confidence intervals and baselines sit next to the headline number.</p></div>
<div><h3>Say what is not proven</h3><p>Each project lists its limitations, including synthetic data and group roles.</p></div></div>
<h2>Skills shown in my projects</h2><div class="scroll"><table>{rows}</table></div>
<h2>Coursework</h2><p>Statistical inference, probability theory, linear algebra, data structures and algorithms, database systems, data warehousing and business intelligence, fundamentals of software engineering, object-oriented programming.</p>
<h2 id="contact">Contact</h2><p>I am based in Islamabad (UTC+5). {quickest}</p>
<div class="actions">{contact_buttons()}</div>
{cv_section()}'''
    page("about.html", "About and contact", "About Abdullah Waheed: education, skills, coursework and contact.", body, "about")


def main():
    home()
    projects_pages()
    demos()
    about()
    page("404.html", "Page not found", "This page does not exist.", f'<h1>Page not found</h1><p><a href="{SITE}/">Go to the home page</a></p>')
    # 404 pages are served from any depth, so its assets need absolute paths
    f = ROOT / "404.html"
    f.write_text(f.read_text(encoding="utf-8").replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/'), encoding="utf-8", newline="\n")
    urls = ["", "projects.html", "demos.html", "about.html"] + [f"projects/{p['slug']}.html" for p in PROJECTS] + [f"demos/{d}.html" for d in ("quickbite", "heart", "dustbin")]
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
                                      "".join(f"<url><loc>{SITE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8", newline="\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8", newline="\n")
    print(f"built {len(urls) + 1} pages; contact email {'included' if EMAIL else 'not set'}; CV files found: {sum((ROOT / 'cv' / f'Abdullah-Waheed-{f}.pdf').exists() for f, _ in CVS)}")


if __name__ == "__main__":
    main()
