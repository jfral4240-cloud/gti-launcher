#!/usr/bin/env python3
"""Builds the static pages of the GTI site into the repo folder given as argv[1]."""
import sys, os, html

OUT = sys.argv[1]
GAME = "https://jfral4240-cloud.github.io/grand-theft-india/"
SRC = "https://github.com/jfral4240-cloud/grand-theft-india"
SITE_SRC = "https://github.com/jfral4240-cloud/gti-launcher"
VERSION = "20261211r"

WIKI = [  # file, nav label, one-line summary
    ("index.html", "Wiki home", ""),
    ("story.html", "Story", "Chapter 1, from Bunty's phone call to the boat to Moti Tapu."),
    ("characters.html", "Characters", "Bunty, Salim Chacha, Ramu, Masterji, Tiger and the rest of the crew."),
    ("places.html", "Places", "Dharavi and Govandi, the outskirts, the mainland, the south and the island."),
    ("getting-around.html", "Getting around", "Five metro lines, fare gates, stealing and driving, Scooter Bros."),
    ("money.html", "Making money", "Pickpocketing, Salim's chop shop, Deva's yard, modded cars, BuckMe."),
    ("weapons.html", "Weapons and fighting", "Guns, explosives, C4, witnesses, health and derailing trains."),
    ("academy.html", "Crime Academy", "Courses, exams and Tiger's gym on Moti Tapu."),
    ("controls.html", "Controls", "Keyboard, PS5 controller and touch."),
    ("changelog.html", "Changelog", "What changed in recent updates."),
]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900'
         '&family=Source+Serif+4:ital,opsz,wght@0,8..60,400..700;1,8..60,400'
         '&family=Tiro+Devanagari+Hindi&display=swap">')


def header(p, current):
    items = [("index.html", "Home"), ("wiki/index.html", "Wiki"), ("wiki/places.html", "Places"),
             ("wiki/controls.html", "Controls"), ("wiki/changelog.html", "Changelog")]
    lis = "".join(
        f'<li><a href="{p}{href}"{" aria-current=\"page\"" if current == href else ""}>{label}</a></li>'
        for href, label in items)
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
 <div class="wrap">
  <a class="brand" href="{p}index.html"><img src="{p}assets/favicon.svg" alt="" width="32" height="32">Grand Theft India</a>
  <nav class="nav" aria-label="Main">
   <ul>{lis}<li class="play"><a href="{GAME}">Play now</a></li></ul>
  </nav>
 </div>
</header>'''


def footer(p):
    return f'''<footer class="site-footer">
 <div class="wrap">
  <div class="cols">
   <div>
    <h2>Grand Theft India</h2>
    <p>A free crime game set in Mumbai that runs in the browser. Built in plain HTML, CSS and JavaScript, drawn on a canvas, with no build step and no dependencies.</p>
   </div>
   <div>
    <h2>Game</h2>
    <ul>
     <li><a href="{GAME}">Play in the browser</a></li>
     <li><a href="{SRC}">Source code</a></li>
     <li><a href="{p}wiki/changelog.html">Changelog</a></li>
    </ul>
   </div>
   <div>
    <h2>Wiki</h2>
    <ul>
     <li><a href="{p}wiki/story.html">Story</a></li>
     <li><a href="{p}wiki/places.html">Places</a></li>
     <li><a href="{p}wiki/controls.html">Controls</a></li>
    </ul>
   </div>
  </div>
  <p class="fine">An independent fan project, not affiliated with or endorsed by Rockstar Games. Every place, person and business in the game is fictional or used fictionally. Screenshots are from game version {VERSION}. <a href="{SITE_SRC}">Edit this site on GitHub</a>.</p>
 </div>
</footer>'''


def page(path, title, desc, body, current):
    depth = path.count("/")
    p = "../" * depth
    full_title = "Grand Theft India" if title is None else f"{title} · Grand Theft India wiki"
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{p}assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#33423f">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
{FONTS}
<link rel="stylesheet" href="{p}assets/site.css">
</head>
<body>
{header(p, current)}
{body}
{footer(p)}
</body>
</html>
'''


def wiki_page(file, title, lede, content):
    nav = "".join(
        f'<li><a href="{f}"{" aria-current=\"page\"" if f == file else ""}>{label}</a></li>'
        for f, label, _ in WIKI)
    crumbs = ('<p class="crumbs"><a href="../index.html">Home</a> / <a href="index.html">Wiki</a> / '
              f'{html.escape(title)}</p>') if file != "index.html" else \
             '<p class="crumbs"><a href="../index.html">Home</a> / Wiki</p>'
    body = f'''<div class="wrap wiki">
 <aside class="wiki-nav" aria-label="Wiki">
  <div>
   <details open>
    <summary>Wiki pages</summary>
    <h2>Wiki</h2>
    <ul>{nav}</ul>
   </details>
   <script>if(matchMedia('(max-width: 900px)').matches)document.currentScript.previousElementSibling.open=false</script>
  </div>
 </aside>
 <main id="main" class="article">
  {crumbs}
  <header>
   <h1>{title}</h1>
   <p>{lede}</p>
  </header>
  <div class="prose">
{content}
  </div>
 </main>
</div>'''
    write(f"wiki/{file}", page(f"wiki/{file}", title if file != "index.html" else "Wiki", strip(lede), body, f"wiki/{file}" if file in ("index.html", "places.html", "controls.html", "changelog.html") else "wiki/index.html"))


def strip(s):
    import re
    return re.sub(r"<[^>]+>", "", s)


def write(rel, text):
    full = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(text)


def fig(name, alt, cap, p="../", eager=False):
    return (f'<figure><img src="{p}assets/img/{name}.webp" alt="{html.escape(alt)}" width="1600" height="900"'
            f'{"" if eager else " loading=\"lazy\""} decoding="async"><figcaption>{cap}</figcaption></figure>')


def dot(c):
    return f'<span class="line-dot" style="background:{c}" aria-hidden="true"></span>'


# =====================================================================
# Home
# =====================================================================
CHANGES = [
    ("2026-12-12", "Bikes ride in Appa Heights too, and one bike in three there is modded."),
    ("2026-12-12", "Moti Tapu makeover: a lagoon, a marble courtyard, a pool deck, a helipad and villas for the crew."),
    ("2026-12-12", "Deva's truck yard opens in the outskirts. It buys the stolen trucks and buses Salim won't take."),
    ("2026-12-12", "The Crime Academy rebuilt: a lesson and an exam for each course, and a mini-game on every gym machine."),
    ("2026-12-12", "Every gang member gets a house on Moti Tapu. Call Bunty to fast travel home."),
    ("2026-12-12", "The syndicate car locker and the Scooter Bros delivery app."),
]

home = f'''<main id="main">
<section class="hero">
 <div class="wrap">
  <div>
   <span class="eyebrow">Free · Plays in your browser</span>
   <h1>A crime game set in Mumbai.</h1>
   <p class="lede">You live in a one-room house in Dharavi. At six in the morning the phone rings: Bunty has a job for the crew, the biggest they have ever tried.</p>
   <div class="btn-row">
    <a class="btn btn-primary" href="{GAME}">Play now</a>
    <a class="btn btn-ghost" href="wiki/index.html">Read the wiki</a>
   </div>
   <p class="meta">No download or account. Keyboard, PS5 controller or touch. Your game saves in the browser.</p>
  </div>
  <figure>
   <img src="assets/img/title.webp" alt="The Grand Theft India title screen: a rusty teal signboard over Dharavi rooftops, with a police car, a taxi and an auto on the road below." width="1600" height="900" fetchpriority="high">
   <figcaption>The title screen. Everything in the game is drawn in code; there are no image files except the city map.</figcaption>
  </figure>
 </div>
</section>

<section class="section">
 <div class="wrap split">
  <div>
   <span class="eyebrow">The story so far</span>
   <h2>It starts with a phone call</h2>
   <p>You wake up in your house in the gullies of Dharavi with nothing but a Glock in a trunk and a red landline that won't stop ringing. Bunty won't say what the job is on the phone. He wants you at Worli Dock, alone.</p>
   <p>Getting there is the first problem. The trains are suspended and Bunty won't let you leave the neighbourhood until you have ₹10,000 saved and a machine pistol from Ramu's back room. How you raise the money is up to you: pick pockets on the train, steal cars and sell them to Salim Chacha in the mangroves, or something louder.</p>
   <p><a href="wiki/story.html">Read the full story of Chapter 1</a> (contains spoilers).</p>
  </div>
  <figure class="transcript" aria-label="The opening phone call">
   <h3>6:00 a.m. · Dharavi</h3>
   <dl>
    <dt>BUNTY</dt><dd>Finally, you picked up! Were you still sleeping?</dd>
    <dt class="you">YOU</dt><dd>It is six in the morning, Bunty. What do you want?</dd>
    <dt>BUNTY</dt><dd>The crew has a job. A big one. The biggest we have ever tried.</dd>
    <dt class="you">YOU</dt><dd>How big?</dd>
    <dt>BUNTY</dt><dd>Big enough that you stop catching rain in buckets. For life.</dd>
   </dl>
  </figure>
 </div>
</section>

<section class="section">
 <div class="wrap">
  <div class="section-head">
   <span class="eyebrow">The city</span>
   <h2>All of Mumbai, street by street</h2>
   <p>Dharavi is built at true scale, and the rest of the city follows the real map: from Appa Heights' glass towers in the north to the Gateway of India in the south, joined by one road network and five underground metro lines.</p>
  </div>
  <div class="shots">
   <figure class="wide"><img src="assets/img/bazaar.webp" alt="Top-down view of a crowded Dharavi bazaar lane with tarpaulin roofs, stalls and people." width="1600" height="900" loading="lazy"><figcaption><strong>Dharavi.</strong> The bazaar gully, where the stalls sell chai, vada pav and junk.</figcaption></figure>
   <figure><img src="assets/img/appa-sm.webp" alt="A palm-lined avenue in Appa Heights with a yellow-and-black taxi." width="800" height="450" loading="lazy"><figcaption><strong>Appa Heights.</strong> The rich end of town.</figcaption></figure>
   <figure><img src="assets/img/platform-sm.webp" alt="A metro platform with a yellow edge line and a MIND THE GAP warning." width="800" height="450" loading="lazy"><figcaption><strong>Dharavi Metro.</strong> Platform 4, Western line.</figcaption></figure>
   <figure><img src="assets/img/worli-sm.webp" alt="The fish auction at Worli Koliwada, crowded with buyers and fish on blue tarps." width="800" height="450" loading="lazy"><figcaption><strong>Worli Koliwada.</strong> The fish auction by the docks.</figcaption></figure>
   <figure><img src="assets/img/academy-sm.webp" alt="The marble lobby of the Crime Academy on Moti Tapu." width="800" height="450" loading="lazy"><figcaption><strong>Moti Tapu.</strong> The Crime Academy lobby.</figcaption></figure>
   <figure><img src="assets/img/salim-sm.webp" alt="Salim Chacha greeting the player in his yard, with the dialogue box open." width="800" height="450" loading="lazy"><figcaption><strong>The outskirts.</strong> Salim Chacha's yard.</figcaption></figure>
  </div>
  <p style="margin-top:var(--space-6)"><a href="wiki/places.html">Explore every district in the wiki</a></p>
 </div>
</section>

<section class="section">
 <div class="wrap">
  <div class="section-head">
   <span class="eyebrow">How it plays</span>
   <h2>Three ways to make your ₹10,000</h2>
  </div>
  <ol class="steps">
   <li><h3>Work the crowds</h3><p>Press E beside anyone to try their pocket, then stop the marker in the green. On a packed train it's much easier, and the coach is full of passengers.</p></li>
   <li><h3>Take a car</h3><p>Step into the road, let a car stop for you, and take it. Salim pays about ₹4,000 a car at his chop shop, and a fortune for a modded one.</p></li>
   <li><h3>Get loud</h3><p>Ramu's back room sells guns. Shoot a car and it burns; anyone who sees it either runs or comes after you. Lose them for 12 seconds and they give up.</p></li>
  </ol>
 </div>
</section>

<section class="section">
 <div class="wrap split">
  <div>
   <span class="eyebrow">Latest updates</span>
   <h2>Recently added</h2>
   <ul class="changes">
    {"".join(f'<li><time datetime="{d}">{d[8:]}.{d[5:7]}.{d[:4]}</time><span>{t}</span></li>' for d, t in CHANGES)}
   </ul>
   <p><a href="wiki/changelog.html">See the full changelog</a></p>
  </div>
  <div>
   <span class="eyebrow">At a glance</span>
   <h2>The game</h2>
   <dl class="facts">
    <div><dt>Genre</dt><dd>Open-world crime, top-down</dd></div>
    <div><dt>Setting</dt><dd>Mumbai, from Dharavi to Colaba, plus the syndicate's island</dd></div>
    <div><dt>Platform</dt><dd>Any modern browser, on a computer, tablet or phone</dd></div>
    <div><dt>Controls</dt><dd>Keyboard and mouse, DualSense controller, or touch</dd></div>
    <div><dt>Price</dt><dd>Free</dd></div>
    <div><dt>Saves</dt><dd>Automatically, in your browser</dd></div>
    <div><dt>Status</dt><dd>Chapter 1 playable; more coming</dd></div>
    <div><dt>Version</dt><dd>{VERSION}</dd></div>
   </dl>
  </div>
 </div>
</section>

<section class="callout">
 <div class="wrap">
  <div>
   <h2>Bunty is waiting at Worli Dock.</h2>
   <p>The game loads in a few seconds. Press Enter on the title screen to start.</p>
  </div>
  <div class="btn-row">
   <a class="btn btn-primary" href="{GAME}">Play now</a>
   <a class="btn btn-ghost" href="wiki/controls.html">See the controls</a>
  </div>
 </div>
</section>
</main>'''

write("index.html", page("index.html", None,
      "Grand Theft India is a free crime game set in Mumbai that runs in your browser. Official site and wiki.",
      home, "index.html"))

# =====================================================================
# Wiki home
# =====================================================================
cards = "".join(f'<li><a class="card-title" href="{f}">{label}</a><p>{s}</p></li>'
                for f, label, s in WIKI[1:])
wiki_page("index.html", "The Grand Theft India wiki",
          "A guide to the game: the story, the people, every part of the city, and how everything works.",
f'''<aside class="infobox">
 <h2>Grand Theft India</h2>
 <img src="../assets/img/title-sm.webp" alt="Title screen" width="800" height="450">
 <dl>
  <div><dt>Genre</dt><dd>Open-world crime</dd></div>
  <div><dt>Setting</dt><dd>Mumbai <span class="deva" lang="hi">मुंबई</span></dd></div>
  <div><dt>Platform</dt><dd>Web browser</dd></div>
  <div><dt>Made with</dt><dd>HTML, CSS and JavaScript on a canvas</dd></div>
  <div><dt>Chapters</dt><dd>Chapter 1 playable</dd></div>
  <div><dt>Version</dt><dd>{VERSION}</dd></div>
 </dl>
</aside>
<p><strong>Grand Theft India</strong> is a free, top-down, open-world crime game set in Mumbai. You play a young man from Dharavi who is pulled into a syndicate job by his friend Bunty. The game runs in the browser, needs no download, and saves your progress automatically.</p>
<p>The world is one connected city: Dharavi at true scale, Govandi next door, farmland and mangroves to the north, the mainland towns, and the old city to the south as far as Colaba. You can walk, drive anything you steal, or ride five underground metro lines between twenty stations.</p>
<p>This wiki describes the game as it is in version {VERSION}. Pages about the story contain spoilers.</p>
<h2 style="clear:both">Pages</h2>
<ul class="cards">{cards}</ul>
''')

# =====================================================================
# Story
# =====================================================================
wiki_page("story.html", "Story",
          "Chapter 1: how a call from Bunty takes you from a leaking house in Dharavi to the syndicate's island.",
f'''<p class="note"><strong>Spoilers.</strong> This page describes all of Chapter 1, including its ending.</p>
<nav class="toc" aria-label="On this page"><h2>On this page</h2><ol>
 <li><a href="#call">The call</a></li><li><a href="#leash">Bunty's ₹10,000</a></li><li><a href="#phone">The phone</a></li>
 <li><a href="#dock">Worli Dock</a></li><li><a href="#police">The police at the boat</a></li><li><a href="#island">Moti Tapu</a></li></ol></nav>

<h2 id="call">The call</h2>
{fig("start", "The player's one-room house in Dharavi, seen from above, with the red landline ringing.", "Your house in Dharavi. The landline on the right is ringing.")}
<p>The game opens at six in the morning in your one-room house in Dharavi: a bed, a TV full of static, a trunk and a red landline that is ringing. It's Bunty. The crew has a job, the biggest they have ever tried, and the pay is enough that you <em>stop catching rain in buckets, for life</em>. He won't say more on the phone. Get off at Worli Dock station, come alone, and make sure nobody follows you.</p>
<p>If you let it ring, he calls again, angrier each time.</p>

<h2 id="leash">Bunty's ₹10,000</h2>
<p>Bunty doesn't want you turning up empty-handed. Until you have <strong>₹10,000</strong> saved, the trains are suspended (the gates are chained and the boards say SERVICES SUSPENDED) and Bunty won't let you leave Dharavi, Govandi and the outskirts. Head for the mainland or the south and he drags you back.</p>
<p>He also wants you armed: a <strong>machine pistol</strong> from Ramu's back room, at a dead end in the gullies north-east of your house. Ramu only puts it on sale once you've answered Bunty's call on your new phone (see below).</p>
<p>When you have both, Bunty calls again and tells you to move the ₹10,000 into a <strong>BuckMe savings account</strong>, kept apart from your spending money and locked away for the job. The moment it's in, the trains run again and the leash comes off. Even then he only lets you use the Dharavi metro; he turns you back at Govandi's gates.</p>
<p>For ways to raise the money, see <a href="money.html">Making money</a>.</p>

<h2 id="phone">The phone</h2>
<p>You'll need a smartphone. <strong>New Sai Mobile</strong> in Govandi sells one second-hand for ₹3,500, but it won't turn on until you also buy the one-month prepaid plan. Once it's on, your money only shows in the BuckMe app, and Bunty rings for the first time on the new phone.</p>

<h2 id="dock">Worli Dock</h2>
<p>Take the Western line south to <strong>Worli Dock</strong>. Bunty is waiting outside the station. After a word, he leads you through Worli Koliwada, the fishermen's port, and down the east jetty to the crew's boat, the <em>Jai Malhar</em>. Fall behind and he waits for you, shouting.</p>

<h2 id="police">The police at the boat</h2>
<p>At the end of the jetty, four coast police come down to search you. You choose:</p>
<ul>
 <li><strong>Cooperate.</strong> They "find" contraband, and it costs ₹2,000 to make it go away. If you don't have ₹2,000 on you, they try to take you in, and it's a fight anyway.</li>
 <li><strong>Resist.</strong> A fight against four armed police. Bunty shouts from the boat for you to use the machine pistol. Use it and he yells "THAT'S MY BOY!"; use another gun and it's "I guess that worked."; use an explosive and it's "HOLY SHIT YOU'RE A MENACE!"</li>
</ul>
<p>If you're knocked out, you can try again, and you keep your money.</p>

<h2 id="island">Moti Tapu</h2>
<p>A cutscene follows: the Jai Malhar pulls away from Koliwada, Worli and the Sea Link fall behind into the sunset, and <strong>Moti Tapu</strong> rises out of the sea. The island belongs to the syndicate: one walled compound with a house for every member of the gang, the planning table where the crew sits, guards at the gate, and the Crime Academy in the middle.</p>
<p>Bunty walks you up from the jetty to your own new house and shows you round. He has brought your things over: the guns from the old trunk are in your gun locker now, and your Dharavi house is boarded up with a TO LET sign. From now on you can call Bunty from anywhere and ask him to take you home.</p>
<p>Chapter 1 ends here. Bunty welcomes you to the crew, and the rest of the story is <strong>coming soon</strong>.</p>
''')

# =====================================================================
# Characters
# =====================================================================
def person(name, role, text):
    return f'<div><h3>{name}</h3><p class="role">{role}</p><p>{text}</p></div>'

wiki_page("characters.html", "Characters",
          "The people you'll meet in Chapter 1, from the crew on Moti Tapu to the shopkeepers who keep it supplied.",
f'''<h2>The crew</h2>
<div class="people">
{person("You", "The player", "Lives alone in a one-room house in Dharavi with a leaking roof, a landline and a Glock in a trunk. Bunty's friend, and the crew's newest member by the end of Chapter 1.")}
{person("Bunty", "Your friend, the crew's fixer", "Wakes you with the call that starts the game, sets the ₹10,000 target, and meets you at Worli Dock to take you to the boat. Impatient on the phone. He has the biggest house on Moti Tapu, and once you've been there you can call him for a ride home from anywhere.")}
{person("Kaka, Pappu and Tiger", "The crew at the planning table", "The three gang members you find round the table on Moti Tapu. Each has a house of his own round the compound. Tiger also coaches in the Academy gym.")}
{person("Shankar, Ballu and Raju", "The guards", "Watch the gate and the watchtower on Moti Tapu. Shankar also sits on reception in the Crime Academy lobby.")}
</div>

<h2>On the island</h2>
<div class="people">
{person("Masterji", "Teacher, Crime Academy", "Runs the classroom. His desk lists the courses; he teaches each lesson and sets a four-question exam at the end. In the hijacking lesson he tells you about Deva.")}
{person("Tiger", "Coach, Academy gym", "Tells you roughly how you're doing on each machine and what to work on next.")}
</div>

<h2>In the city</h2>
<div class="people">
{person("Salim Chacha", "Chop-shop owner, the outskirts", "Bunty's old friend. Runs a chop shop hidden in the mangroves at the far north of the outskirts and buys stolen cars, taxis, autos and bikes. Also keeps the crew's 16-bay car locker next door. His nephews deliver your stored cars through the Scooter Bros app.")}
{person("Ramu", "Gun dealer, Dharavi", "Sells guns from the back room of a key-cutting shop at a dead end in the gullies north-east of your house. Slum quality: every gun has a hidden catch, but none of them jam. The only place to buy the machine pistol Bunty asks for.")}
{person("Deva", "Truck-yard owner, the outskirts", "The only buyer for stolen trucks and buses. His walled yard is on the west side of Checkpoint Road, with an office, a paint shed and a weighbridge.")}
{person("Munna and Khan", "Gun dealers, mainland slums", "Sell guns from back rooms in the Jari Mari and Behrampada slums.")}
{person("Sunanda Tai", "Koliwada Fish Stall, Worli", "Sells bombil fry, surmai thali and dried bombil at the fish stall in Worli Koliwada.")}
</div>
''')

# =====================================================================
# Places
# =====================================================================
wiki_page("places.html", "Places",
          "Grand Theft India's Mumbai is one continuous map. Dharavi sits in the middle; walk out through its gates and the rest of the city follows the real map.",
f'''<nav class="toc" aria-label="On this page"><h2>On this page</h2><ol>
 <li><a href="#dharavi">Dharavi</a></li><li><a href="#govandi">Govandi</a></li><li><a href="#outskirts">The outskirts</a></li>
 <li><a href="#mainland">The mainland</a></li><li><a href="#south">The south</a></li><li><a href="#moti-tapu">Moti Tapu</a></li></ol></nav>

<figure><img src="../assets/img/map.webp" alt="The in-game street map of Mumbai, with shop and station icons." width="1600" height="900" loading="lazy"><figcaption>The in-game map (press N). Zoom in and area names, then road names, then the streets themselves appear.</figcaption></figure>

<h2 id="dharavi">Dharavi <span class="deva" lang="hi">धारावी</span></h2>
<p>Where you start, and the heart of the map. Dharavi is built at true scale: a maze of narrow gullies and houses, a bazaar lane of stalls (chai, vada pav, a chemist, juice, chappals and hardware), a masjid, and <strong>Dharavi Metro</strong>, the interchange between the Western and Central lines. Ramu's gun shop is at a dead end north-east of your house. Gates in Dharavi's north and south walls lead to the mainland and the south.</p>

<h2 id="govandi">Govandi</h2>
<p>Over Dharavi's east wall: housing societies, roads, the Harbour line, Nana-Nani Park, a BEST depot and a BMC school. Its shopping centre has <strong>New Sai Mobile</strong>, where you buy your phone, plus Apna Medical, Gupta Sweets, a xerox shop, Patel Kirana and Style Hair Salon, where a head massage helps your stamina.</p>

<h2 id="outskirts">The outskirts</h2>
<p>North of Govandi and up the coast: a dirt coast road, mud tracks, fields, a village, salt pans, mangroves and the harbour. Hidden in the mangroves at the far north end is <strong>Salim's chop shop</strong> and the crew's car locker. <strong>Deva's truck yard</strong> is on the west side of Checkpoint Road.</p>

<h2 id="mainland">The mainland</h2>
{fig("appa", "An avenue in Appa Heights lined with palm trees, with a taxi driving past.", "Appa Heights, the rich end of the mainland.")}
<p>North of Dharavi through the four gates in its north wall, stretched taller than the real map so there's open country between the towns.</p>
<div class="table-wrap"><table>
 <thead><tr><th scope="col">Place</th><th scope="col">What's there</th></tr></thead>
 <tbody>
  <tr><th scope="row">Appa Heights</th><td>The rich end: glass towers with rooftop pools and helipads, villas, the Appa Club, palm-lined avenues and a walled gate. Sharma Explosives, and boutiques that change your shirt colour. Everything inside is premium.</td></tr>
  <tr><th scope="row">Juhu Beach</th><td>The west coast, with open-air beach stalls.</td></tr>
  <tr><th scope="row">Filmi Nagar</th><td>Housing societies, chawls and the film studios.</td></tr>
  <tr><th scope="row">Little Bengaluru</th><td>A packed middle-class city where the real airport would be: tech parks, the Silk Board flyover, bumper-to-bumper traffic, potholes, a lake that foams, a burning rubbish dump, smog, and darshinis serving dosa.</td></tr>
  <tr><th scope="row">Jari Mari and Behrampada</th><td>Gully-maze slums like Dharavi, each with a bazaar lane and a gun dealer's back room.</td></tr>
  <tr><th scope="row">Himshikhar and Barfi Gaon</th><td>Snowy hills and a village. The Himshikhar Lodge sells a ₹300 trail pass that opens the mountain trail.</td></tr>
  <tr><th scope="row">Udyog Yard</th><td>An industrial yard at the foot of the trail.</td></tr>
  <tr><th scope="row">Roadside towns</th><td>Vile Parle (Parle Arms, on Link Road), Marol, Saki Naka, Goregaon, Ghatkopar and Aarey, with highway dhabas between them.</td></tr>
 </tbody>
</table></div>

<h2 id="south">The south</h2>
{fig("worli", "The fish auction shed at Worli Koliwada, crowded with buyers.", "The fish auction at Worli Koliwada.")}
<p>South of Dharavi through its south gates, or over the Bandra–Worli Sea Link, which swings out over the sea from Link Road.</p>
<div class="table-wrap"><table>
 <thead><tr><th scope="col">Place</th><th scope="col">What's there</th></tr></thead>
 <tbody>
  <tr><th scope="row">Mahim</th><td>A middle-class town laid out round Shivaji Park, a dusty maidan full of gully-cricket games.</td></tr>
  <tr><th scope="row">Worli and Parel</th><td>Housing societies and chawls, Lalbaug Central Mall and Parel General Hospital.</td></tr>
  <tr><th scope="row">Worli Koliwada</th><td>The Koli fishermen's port: the fish auction, an ice factory, bombil drying on racks, four jetties of painted boats, and the Koliwada Fish Stall. Worli Dock station is here, and so is the crew's boat.</td></tr>
  <tr><th scope="row">Antop Hill</th><td>A gully-maze slum with open-air stalls.</td></tr>
  <tr><th scope="row">Dhobi Ghat</th><td>Washing pens and lines of drying clothes.</td></tr>
  <tr><th scope="row">Crawford Market</th><td>The market hall and its stalls.</td></tr>
  <tr><th scope="row">Marine Drive</th><td>The curve along the bay, with palms and lamps on the sea side.</td></tr>
  <tr><th scope="row">Fort and C.S.T.</th><td>The old business district: office blocks, pushcarts, crowds, jammed roads of black-and-yellow taxis and red BEST buses (and no autos). Chor Bazaar Arms, St. George Hospital and C.S.T.'s vaulted hall.</td></tr>
  <tr><th scope="row">Colaba</th><td>The Gateway of India, the sea-front hotel, Colaba Causeway and Sassoon Dock.</td></tr>
 </tbody>
</table></div>

<h2 id="moti-tapu">Moti Tapu</h2>
{fig("academy", "The Crime Academy lobby: a marble floor, a reception desk and potted plants.", "The Crime Academy lobby on Moti Tapu.")}
<p>The syndicate's island, reached by boat from Worli's jetty once you've finished Chapter 1. One walled compound: a turquoise lagoon, a marble courtyard with a red carpet up to the <a href="academy.html">Crime Academy</a>, a pool deck, a helipad with the crew's helicopter, a speedboat at the teak jetty, and a villa for every member of the gang. Yours has a bed that restores your health, a kitchen, a TV, a safe and a gun locker.</p>
''')

# =====================================================================
# Getting around
# =====================================================================
LINES = [
    ("Western", "#e8452c", "Worli, Dhobi Ghat, Dharavi, Juhu, Appa Heights"),
    ("Central", "#2f7bff", "C.S.T., Crawford Market, Antop Hill, Dharavi, M.G. Road, Filmi Nagar"),
    ("Harbour", "#2ea84a", "C.S.T., Antop Hill, Govandi, Behrampada, Jari Mari"),
    ("Northern", "#19b5d6", "Appa Heights, Filmi Nagar, Jari Mari"),
    ("Coastal", "#f2b705", "C.S.T., Marine Lines, Dhobi Ghat"),
]
lines_rows = "".join(f'<tr><th scope="row">{dot(c)}{n}</th><td>{s}</td></tr>' for n, c, s in LINES)

wiki_page("getting-around.html", "Getting around",
          "Walk, steal something with wheels, or take the metro. Every road is joined into one network, and five lines run underground.",
f'''<nav class="toc" aria-label="On this page"><h2>On this page</h2><ol>
 <li><a href="#metro">The metro</a></li><li><a href="#gates">Fare gates</a></li><li><a href="#steal">Stealing a vehicle</a></li>
 <li><a href="#drive">Driving</a></li><li><a href="#roads">Roads and traffic</a></li><li><a href="#scooter">Scooter Bros</a></li></ol></nav>

<h2 id="metro">The metro</h2>
{fig("platform", "A metro platform at Dharavi with a yellow edge strip, MIND THE GAP markings and the track below.", "Platform 4 at Dharavi Metro, Western line towards Appa Heights.")}
<p>Five lines run underground between the stations that exist. On the street you only see the station entrances. Every station is one building: a booking hall, fare gates, then a platform for each direction of each line, joined by a subway under the tracks.</p>
<div class="table-wrap"><table>
 <caption>Lines and stations</caption>
 <thead><tr><th scope="col">Line</th><th scope="col">Stations</th></tr></thead>
 <tbody>{lines_rows}</tbody>
</table></div>
<p>Interchanges (Dharavi, Appa Heights, Filmi Nagar, Jari Mari, Dhobi Ghat, Antop Hill and C.S.T.) have both lines in the same building; take the subway to the other line's platform. The boards over each platform count down to the next train. Walk in through an open door when it stops, and get off on the platform side while it's stopped.</p>
<p>The coaches are packed, and you can walk around inside: pickpocketing is much easier here, and you can fight or shoot like anywhere else.</p>

<h2 id="gates">Fare gates</h2>
<p>Walk into the gates toward the platforms. <kbd>←</kbd> or <kbd>E</kbd> pays ₹100. <kbd>→</kbd> or <kbd>F</kbd> tries to jump them: press <kbd>Space</kbd> with the marker in the green. Jumping is easier in Dharavi than Govandi, and getting caught costs a ₹250 fine. Walking out is free.</p>

<h2 id="steal">Stealing a vehicle</h2>
<p>Stand in the road ahead of a car, taxi, auto or motorbike and it stops for you. Press <kbd>E</kbd> beside it, then <kbd>Space</kbd> in the green.</p>
<ul>
 <li><strong>Green:</strong> it's yours.</li>
 <li><strong>Yellow:</strong> you get in, but the driver comes after you.</li>
 <li><strong>Red:</strong> he jumps out and fights you, and leaves it standing.</li>
</ul>
<p>Trucks and buses can only be stolen once you've passed the hijacking course at the <a href="academy.html">Crime Academy</a>.</p>

<h2 id="drive">Driving</h2>
<p><kbd>W</kbd>/<kbd>S</kbd> for gas and brake or reverse, <kbd>A</kbd>/<kbd>D</kbd> to steer, <kbd>Space</kbd> for the handbrake, <kbd>E</kbd> to get out (it stays parked). Ramming crumples other vehicles, smashes bazaar stalls and knocks people down. Your own vehicle dents, then smokes, then wrecks. Walls don't break.</p>

<h2 id="roads">Roads and traffic</h2>
<p>Every road joins one network with no dead ends. Drivers keep left, indicate before turning and take corners in a curve. Big roads crossing in the open meet at roundabouts; in town they have traffic lights; small roads have STOP signs at big ones. Drivers stop for you if they see you in time, but step out right in front of one and it'll hit you.</p>

<h2 id="scooter">Scooter Bros</h2>
<p>Once you've met Salim, the Scooter Bros app on your phone lists the cars in the crew's locker. Pick one and one of Salim's nephews drives it to you, then scoots off on a kick scooter. The wait is about 4 seconds plus one for every 25 m from the yard, but never more than 30 seconds. The fee is ₹250 plus about ₹30 for every 50 m. One delivery at a time, and only outdoors.</p>
''')

# =====================================================================
# Money
# =====================================================================
wiki_page("money.html", "Making money",
          "Bunty wants ₹10,000 before he'll see you. These are the ways to get it, and what everything is worth.",
f'''<nav class="toc" aria-label="On this page"><h2>On this page</h2><ol>
 <li><a href="#buckme">BuckMe</a></li><li><a href="#pickpocket">Pickpocketing</a></li><li><a href="#salim">Salim's chop shop</a></li>
 <li><a href="#modded">Modded cars and bikes</a></li><li><a href="#deva">Deva's truck yard</a></li><li><a href="#locker">The car locker</a></li></ol></nav>

<h2 id="buckme">BuckMe</h2>
<p>BuckMe is the wallet app on your phone. Once your phone is on, your money only shows there. It also holds the savings account Bunty asks you to lock the ₹10,000 into, and you can send money to your contacts. You keep your money when you're knocked out.</p>

<h2 id="pickpocket">Pickpocketing</h2>
<p>Press <kbd>E</kbd> next to someone, then <kbd>Space</kbd> with the marker in the tiny green zone.</p>
<ul>
 <li><strong>Green:</strong> you get the cash and walk away.</li>
 <li><strong>Yellow:</strong> you get the cash, but he fights you.</li>
 <li><strong>Red:</strong> nothing, and he fights you.</li>
</ul>
<p>On a packed train the green zone is much wider and the marker slower.</p>

<h2 id="salim">Salim's chop shop</h2>
{fig("salim", "Salim Chacha in his yard, greeting the player.", "Meeting Salim Chacha for the first time.")}
<p>Drive a stolen vehicle in through the roller shutter in the mangroves, park it on the empty lift (yellow lines) and press <kbd>E</kbd>. The money goes into BuckMe. Prices drop with damage, and a wreck is worth nothing.</p>
<div class="table-wrap"><table>
 <caption>What Salim pays, in good shape</caption>
 <thead><tr><th scope="col">Vehicle</th><th scope="col" class="num">Price</th></tr></thead>
 <tbody>
  <tr><th scope="row">Car</th><td class="num">about ₹4,000</td></tr>
  <tr><th scope="row">Taxi</th><td class="num">about ₹3,000</td></tr>
  <tr><th scope="row">Motorbike</th><td class="num">about ₹2,500</td></tr>
  <tr><th scope="row">Auto</th><td class="num">about ₹1,800</td></tr>
  <tr><th scope="row">Modded car</th><td class="num">₹60,000 – ₹1,20,000</td></tr>
  <tr><th scope="row">Modded bike</th><td class="num">₹30,000 – ₹60,000</td></tr>
 </tbody>
</table></div>
<p>His mechanics strip your car on the lift and haul it away about a minute later; with both lifts busy, come back in a bit. Salim's old bike waits outside for your ride back. It's his, so he won't buy it.</p>

<h2 id="modded">Modded cars and bikes</h2>
<p>Now and then a vehicle in traffic is someone's modded pride and joy: about one car in thirty and one bike in twelve. In rich <strong>Appa Heights</strong> it's one car and one bike in three. They're unmissable (wild paint, stripes, spoilers, fat exhausts, neon underglow) and faster than anything else on the road.</p>
<div class="table-wrap"><table>
 <thead><tr><th scope="col">Type</th><th scope="col">Styles</th></tr></thead>
 <tbody>
  <tr><th scope="row">Cars</th><td>Street Racer, Drift King, Turbo Tiger, Midnight, and the rare Chrome Baby</td></tr>
  <tr><th scope="row">Bikes</th><td>Nitro Ninja, Red Devil, Ghost Rider, Gold Rush</td></tr>
 </tbody>
</table></div>

<h2 id="deva">Deva's truck yard</h2>
<p>The only buyer for stolen trucks and buses. Drive in through the east gate, stop on the weighbridge and press <kbd>E</kbd>: about <strong>₹12,000</strong> for a truck and <strong>₹9,000</strong> for a bus, less for dents. Its map marker appears once you've started the hijacking course.</p>

<h2 id="locker">The car locker</h2>
<p>Next to Salim's shutter, a green one marked SYNDICATE LOCKER opens onto the crew's own garage with 16 numbered bays. Drive in any car, taxi, auto or bike, stop in a bay and press <kbd>E</kbd>: it's kept in your save, damage and mods included, until you drive it out or have it delivered with <a href="getting-around.html#scooter">Scooter Bros</a>.</p>
''')

# =====================================================================
# Weapons
# =====================================================================
wiki_page("weapons.html", "Weapons and fighting",
          "Nobody minds a weapon until you use it. After that, everyone who sees it has an opinion.",
f'''<nav class="toc" aria-label="On this page"><h2>On this page</h2><ol>
 <li><a href="#guns">Guns</a></li><li><a href="#explosives">Explosives</a></li><li><a href="#c4">C4 and Bomb Broz</a></li>
 <li><a href="#witnesses">Witnesses</a></li><li><a href="#health">Health</a></li><li><a href="#derail">Derailing a train</a></li></ol></nav>

<h2 id="guns">Guns</h2>
<p>You start with a <strong>Glock 19</strong> in the trunk at home. Click or tap where to aim; <kbd>F</kbd> punches or swings straight ahead. <kbd>Q</kbd> opens the weapon wheel.</p>
<div class="table-wrap"><table>
 <caption>Guns from Ramu's back room</caption>
 <thead><tr><th scope="col">Gun</th><th scope="col">How it handles</th></tr></thead>
 <tbody>
  <tr><th scope="row">Desi katta</th><td>Home-made, single shot, hits hard. Reload after every shot.</td></tr>
  <tr><th scope="row">.32 revolver</th><td>Old, but it shoots straight and reaches far.</td></tr>
  <tr><th scope="row">Sawn-off</th><td>A spray of seven pellets: brutal up close, useless far away.</td></tr>
  <tr><th scope="row">Machine pistol</th><td>Hold to keep firing. Only on sale once you've answered Bunty's call.</td></tr>
 </tbody>
</table></div>
<p>Parle Arms in Vile Parle is a licensed shop with glass cases and rifle racks. There's also Chor Bazaar Arms in the Fort, and Munna and Khan have back rooms in the mainland slums. Shoot a vehicle and it catches fire and blows up (a Glock takes three shots), throwing wreckage, knocking people down and setting off the cars next to it.</p>
<p>One weapon wheel holds your fists and seven more. The <a href="academy.html">Packing Heat</a> course adds a second wheel of eight.</p>

<h2 id="explosives">Explosives</h2>
<p><strong>Sharma Explosives</strong> in Appa Heights sells six kinds, and you can carry 16 of each. Pick one in the weapon wheel and click where to throw it, or press <kbd>F</kbd> to throw it ahead of you. Each has its own blast radius and colour, and the big ones will reach you if you don't throw far or run.</p>
<div class="table-wrap"><table>
 <thead><tr><th scope="col">Explosive</th><th scope="col">Notes</th></tr></thead>
 <tbody>
  <tr><th scope="row">Sutli bomb</th><td>Too small to stop a train.</td></tr>
  <tr><th scope="row">Pipe bomb</th><td>Too small to stop a train.</td></tr>
  <tr><th scope="row">Hand grenade</th><td>Big enough to derail a train.</td></tr>
  <tr><th scope="row">Gelatin sticks</th><td>Big enough to derail a train.</td></tr>
  <tr><th scope="row">Plastic explosive</th><td>Big enough to derail a train.</td></tr>
  <tr><th scope="row">Sticky bomb</th><td>Sticks to the first car it hits, even a moving one, rides along with it and always takes it out. Does nothing to trains.</td></tr>
 </tbody>
</table></div>

<h2 id="c4">C4 and Bomb Broz</h2>
<p><strong>Parle Arms</strong> on Link Road sells C4 for ₹4,500. It has a radio detonator, so you need a working phone to buy it. Throw it like any explosive and it stays where it lands with its green light blinking; it never goes off by itself. Your first C4 installs the <strong>Bomb Broz</strong> app, which lists every charge you've planted (how far, which way, or stuck to a car) with DETONATE ALL or a BOOM button for each. It only works outdoors, and planted C4 survives a reload.</p>

<h2 id="witnesses">Witnesses</h2>
<ul>
 <li>Once you've fired a shot or hit someone, anyone who sees you with a weapon out for the next 20 seconds comes for you, even people on your side. Switch to fists to put it away.</li>
 <li>People who see you attack someone either come to help the victim or run.</li>
 <li>Bystanders who missed how a fight started side with whoever is backing off. Run from someone chasing you and they may fight him for you (blue dot). A red dot means they're after you.</li>
 <li>Anyone after you gives up if 12 seconds pass without either of you landing a hit, or if you get far enough away.</li>
</ul>

<h2 id="health">Health</h2>
<p>Health comes back on its own, 2 points a second, once you're out of combat: nobody chasing you, not hit for 8 seconds and not attacking for 5. Food poisoning from the stalls has to wear off first. The bed in your Moti Tapu house restores you to full.</p>

<h2 id="derail">Derailing a train</h2>
<p>Set off a hand grenade, gelatin sticks or plastic explosive inside a train and it comes off the rails. You're thrown out next to the burning coaches, which burst up out of the tunnel into a crater in the street, and the line closes for 3 minutes. Every board on it reads CLOSED · DERAILMENT with a countdown.</p>
''')

# =====================================================================
# Academy
# =====================================================================
wiki_page("academy.html", "Crime Academy",
          "The big building in the middle of the syndicate compound on Moti Tapu. Classes are free; passing them isn't automatic.",
f'''<aside class="infobox">
 <h2>Crime Academy</h2>
 <img src="../assets/img/academy-sm.webp" alt="The Academy lobby" width="800" height="450">
 <dl>
  <div><dt>Location</dt><dd>Moti Tapu</dd></div>
  <div><dt>Reception</dt><dd>Shankar</dd></div>
  <div><dt>Teacher</dt><dd>Masterji</dd></div>
  <div><dt>Coach</dt><dd>Tiger</dd></div>
  <div><dt>Fees</dt><dd>Free</dd></div>
 </dl>
</aside>
<p>The Academy has a marble lobby with Shankar on reception, Masterji's classroom and a study corner on the left, and Tiger's gym on the right.</p>

<h2>Courses</h2>
<p>Press <kbd>E</kbd> at Masterji's desk to see the courses. Each one has a lesson you sit through at a desk, then a four-question exam. Get at least three right to pass; fail, and you sit the lesson again.</p>
<div class="table-wrap" style="clear:both"><table>
 <thead><tr><th scope="col">Course</th><th scope="col">What passing gets you</th></tr></thead>
 <tbody>
  <tr><th scope="row">Hijacking: trucks and buses</th><td>Steal trucks and buses out of traffic. Salim won't buy them and the locker won't take them, but <a href="money.html#deva">Deva</a> will.</td></tr>
  <tr><th scope="row">Packing Heat</th><td>A second weapon wheel with room for 8 more guns and explosives. <kbd>←</kbd> and <kbd>→</kbd> switch wheels.</td></tr>
 </tbody>
</table></div>

<h2>The gym</h2>
<p>Every machine is its own mini-game: tap <kbd>E</kbd> at the right moment. How well you play decides what a set is worth. Each machine works one muscle group, which tires for a couple of minutes, so rotate. The water cooler refills your stamina.</p>
<div class="table-wrap"><table>
 <thead><tr><th scope="col">Machine</th><th scope="col">The game</th><th scope="col">What it builds</th></tr></thead>
 <tbody>
  <tr><th scope="row">Bench press</th><td>Stop the needle in the green</td><td rowspan="3">Strength: fists and melee hit up to 50% harder</td></tr>
  <tr><th scope="row">Squat rack</th><td>Tap to sink, tap again at parallel</td></tr>
  <tr><th scope="row">Dumbbells</th><td>Curl on the metronome's beat</td></tr>
  <tr><th scope="row">Heavy bag</th><td>Punch as each ring closes</td><td>Punches up to 30% quicker</td></tr>
  <tr><th scope="row">Treadmill</th><td>Keep your pace in the moving band</td><td>Sprinting uses up to 35% less stamina</td></tr>
 </tbody>
</table></div>
<p>There are seven hidden fitness levels, each adding 15 to your maximum health. Stay away from the gym too long and they slip back down. Tiger tells you roughly how you're doing and what to work on.</p>
''')

# =====================================================================
# Controls
# =====================================================================
def rows(items):
    return "".join(f'<tr><th scope="row">{a}</th><td>{b}</td></tr>' for a, b in items)

KEYS = [
    ("Walk", "<kbd>W</kbd><kbd>A</kbd><kbd>S</kbd><kbd>D</kbd> or arrow keys"),
    ("Sprint", "Hold <kbd>Shift</kbd>"),
    ("Interact, steal, get in or out", "<kbd>E</kbd> or <kbd>Enter</kbd>"),
    ("Shoot or throw", "Click where to aim"),
    ("Punch, swing, throw ahead", "<kbd>F</kbd>"),
    ("Weapon wheel", "<kbd>Q</kbd> or <kbd>Tab</kbd>"),
    ("Timing bars (pickpocket, steal, gates)", "<kbd>Space</kbd>"),
    ("Phone", "<kbd>M</kbd> (mutes the sound before you have a phone)"),
    ("Map", "<kbd>N</kbd>; <kbd>Tab</kbd> switches between Dharavi and Mumbai"),
    ("Next line of dialogue", "<kbd>Enter</kbd> or <kbd>Space</kbd>"),
    ("Skip a call or cutscene", "<kbd>X</kbd>"),
    ("Pause", "<kbd>Esc</kbd> or <kbd>P</kbd>"),
]
DRIVE = [
    ("Gas", "<kbd>W</kbd>"), ("Brake or reverse", "<kbd>S</kbd>"), ("Steer", "<kbd>A</kbd> <kbd>D</kbd>"),
    ("Handbrake", "<kbd>Space</kbd>"), ("Get out", "<kbd>E</kbd>"),
]
PAD = [
    ("Walk or steer", "Left stick"), ("Aim", "Right stick"), ("Shoot or gas", "R2 (hold for automatic)"),
    ("Brake", "L2"), ("Sprint", "Hold ✕"), ("Handbrake", "R1"), ("Interact, get in or out", "△"),
    ("Melee", "▢"), ("Weapon wheel", "L1"), ("Phone", "D-pad ↑"), ("Map", "Touchpad"),
    ("Pause", "Options"), ("Skip", "Create"), ("Menus", "D-pad to move, ✕ to select, ◯ to go back"),
]
wiki_page("controls.html", "Controls",
          "The game plays with a keyboard and mouse, a PS5 DualSense controller, or a touch screen.",
f'''<h2>Keyboard and mouse</h2>
<div class="table-wrap"><table><thead><tr><th scope="col">Action</th><th scope="col">Keys</th></tr></thead><tbody>{rows(KEYS)}</tbody></table></div>
<h3>Driving</h3>
<div class="table-wrap"><table><thead><tr><th scope="col">Action</th><th scope="col">Keys</th></tr></thead><tbody>{rows(DRIVE)}</tbody></table></div>

<h2>PS5 controller</h2>
<p>Plug in or pair a DualSense. It works best in Chrome or Edge. The full list is also in the pause menu under CONTROLLER.</p>
<div class="table-wrap"><table><thead><tr><th scope="col">Action</th><th scope="col">Button</th></tr></thead><tbody>{rows(PAD)}</tbody></table></div>

<h2>Touch screens</h2>
<p>Every touch control is off by default. Turn them on in <strong>Pause menu → Touch controls</strong>:</p>
<ul>
 <li><strong>Joystick:</strong> drag in the bottom-left corner; push all the way to sprint.</li>
 <li><strong>Tap to interact:</strong> tap the phone, the trunk, stalls and dialogue.</li>
 <li><strong>Tap yourself:</strong> opens the weapon wheel.</li>
 <li><strong>Tap the minimap:</strong> opens the map.</li>
</ul>

<h2>Starting over</h2>
<p>Pause menu → <strong>Reset game</strong>, then <strong>Yes, erase my game</strong>. This wipes all progress (your touch settings stay) and returns to the title screen.</p>
''')

# =====================================================================
# Changelog
# =====================================================================
LOG = [
 ("2026-12-12", ["Bikes ride in Appa Heights too",
   "Modded bikes are more common, with brighter underglow and a rider in a matching jacket and striped helmet",
   "About one car in three in Appa Heights is modded",
   "Off-screen traffic is replaced with fresh vehicles, and off-screen jams are cleared",
   "In trucks and buses the camera sits out past the cab, so you can see the road ahead",
   "Moti Tapu makeover: lagoon, lawns, marble courtyard, red carpet, pool deck, helipad, speedboat, villas and lights",
   "Deva's truck yard buys stolen trucks and buses",
   "The Crime Academy rebuilt: lessons and exams, a mini-game per gym machine, muscle fatigue, and Tiger the coach",
   "Bunty walks you to your Moti Tapu house and shows you round; your guns move to its gun locker",
   "Every gang member has a house on Moti Tapu; call Bunty to fast travel home",
   "The syndicate car locker, the Scooter Bros delivery app, and Salim's greeting in his yard",
   "Modded cars and bikes in traffic, worth a fortune at Salim's",
   "The second-hand smartphone now costs ₹3,500",
   "The police at the boat, the trip to Moti Tapu, and the syndicate's island",
   "The roads are joined up, with no more dead ends"]),
 ("2026-12-11", ["C4 at Parle Arms, set off from the Bomb Broz phone app",
   "You keep your money when you're knocked out",
   "Mahim, a middle-class town round Shivaji Park",
   "Bunty meets you outside Worli Dock station and leads you to the boat",
   "Worli Dock becomes Worli Koliwada, a fishermen's port with jetties, a fish auction and a fish stall",
   "Fort and C.S.T. are bustling: a packed town, jammed taxi-and-BEST traffic and commuter crowds",
   "The south of the city: the Sea Link, Worli, Parel, Antop Hill, Dhobi Ghat, Crawford Market, Marine Drive, Fort and C.S.T., Colaba and the Coastal line",
   "A road network with roundabouts, traffic lights and stop signs, and new vehicle models",
   "The metro lines go underground"]),
 ("2026-12-10", ["Corner shops all over the city, a zooming street map, and sticky bombs",
   "The dhabas and Govandi's shops get insides"]),
 ("2026-12-08", ["Appa Heights' gun shop now sells explosives",
   "Big explosives derail trains and close the line"]),
]
log_html = "".join(
    f'<h2 id="d{d}"><time datetime="{d}">{int(d[8:])} December {d[:4]}</time></h2><ul>' +
    "".join(f"<li>{x}</li>" for x in items) + "</ul>" for d, items in LOG)
wiki_page("changelog.html", "Changelog",
          f"Recent changes to the game, newest first. The current version is {VERSION}.",
          log_html + f'<p>Every change is in the <a href="{SRC}/commits/main">game\'s commit history</a>.</p>')

print("built")
