"""Builds the static pages in docs/. Run from the repository root: python tools/build_pages.py"""
import html
import json
from pathlib import Path

from PIL import Image

DOCS = Path("docs")
BASE = "https://rhoamate.github.io/"
SITE = "https://rhoa.bot/en"
DISCORD = "https://discord.gg/zMukebEG8C"
POLICY = "https://www.pathofexile.com/developer/docs"
MATE_ZIP = f"{SITE}/product/rhoamate/download"
BOT_ZIP = f"{SITE}/product/rhoabot-follow/download"

PAGES = [
    {
        "slug": "", "name": "RhoaMate", "tag": "Free", "logo": "rhoamate",
        "title": "RhoaMate: free PoE 2 map reveal overlay and auto flask",
        "description": "Free Windows overlay for Path of Exile 2: see the whole area map, follow routes to bosses, quests and exits, and let flasks and skills press by your rules.",
        "h1": "A free overlay for Path of Exile 2",
        "lead": "See the whole area map, follow the way to the boss, the quest and the exit, and let flasks and skills press by your rules. You play, RhoaMate covers the routine.",
        "price": "100% free", "price_note": "Every feature, on Atlas maps too. No trial, no time limit, no license.",
        "cta": "Download RhoaMate", "href": MATE_ZIP, "cta_note": "Latest build for Windows, ZIP archive",
        "steps": ["Unpack the archive anywhere and run the app.", "Start Path of Exile 2 and enter the game with your character.", "Leave the town and open the map. The map and flasks already work."],
        "gallery": [
            ("map-reveal", "The Grelwood right after entering: the layout is already on the map, with lines to a reward, a quest target and the exits"),
            ("rhoamate-app", "The app: your character, automation switch and settings"),
            ("skill-bar", "In the game: marks on the skill bar show which skills are pressed for you and when the next press comes"),
            ("nameplates", "Health, energy shield and cast bars above monsters"),
            ("reflexes", "Reflexes: the rules for flasks and skills"),
        ],
        "features": [
            ("Map reveal and routes", "Areas are built anew each time, so you normally have to search for the exit. RhoaMate draws the layout over the game's own map and leads you to bosses, rewards, shrines and exits. Untick the routes you don't need.", "routes"),
            ("The way to your quest", "The target of the current quest is marked on the map with a line to it. Give main objectives, rewards and optional targets their own colours.", "quest-target"),
            ("Flasks press themselves", "Life and mana flasks work from the first launch. A small panel above the flasks turns each one on or off without leaving the game.", "flask-panel"),
            ("Your own conditions", "Choose when to press: by health, mana, energy shield, a buff, distance to the target. The rule shows right away whether it would fire now.", "flask-rule"),
            ("Skills without button spam", "A key is pressed only when the skill is ready and your character can act. You see the cooldown of the rule on the skill itself.", "skill-marks"),
            ("Roll out of danger", "The dodge roll is set up like a flask: at low health or while a buff is active.", "dodge-rule"),
            ("Bars above monsters", "See health, energy shield and casts of normal, rare and unique monsters. Size, colours and contents are up to you.", "nameplate-settings"),
        ],
        "faq": [
            ("Is it really free?", "Yes. All of RhoaMate is free, there is no paid version of it. RhoaBot on the next tabs is a separate app."),
            ("Does it play for me?", "No. You move and choose the fights. RhoaMate only presses the flasks and skills you set up."),
            ("Can I use only the map?", "Yes. Press <b>Insert</b>: flasks and skills turn off, the map stays."),
            ("Does it do anything in town?", "By default no. In towns and hideouts automation waits and the map is hidden."),
            ("How does it update?", f'By itself. What changed is in the <a href="{SITE}/docs/changelogs">patch notes</a>.'),
        ],
        "more": [("Map reveal guide", f"{SITE}/docs/guides/radar"), ("Auto flask guide", f"{SITE}/docs/guides/auto-flask"), ("RhoaMate on rhoa.bot", f"{SITE}/product/rhoamate")],
        "card": "Map reveal, routes, auto flasks and skill rules while you play yourself.",
    },
    {
        "slug": "rhoabot-follow", "name": "RhoaBot Follow", "tag": "Free in acts", "logo": "rhoabot",
        "title": "RhoaBot Follow: a PoE 2 follow bot for your second character",
        "description": "A follow bot for Path of Exile 2: your other characters keep up with you, fight, loot and stash by your rules. Free in the campaign acts.",
        "h1": "A follow bot for your second character",
        "lead": "You play your main hero in Path of Exile 2. The companion keeps up, fights, picks up loot and goes with you into other areas and boss arenas.",
        "price": "Free in the campaign acts", "price_note": f'No time limit there. Atlas maps need a license. Licenses are not on sale yet, ask for a free test key on <a href="{DISCORD}">Discord</a>.',
        "cta": "Download RhoaBot", "href": BOT_ZIP, "cta_note": "Latest build for Windows, ZIP archive",
        "steps": ["Unpack the archive and run the app where the companion will play.", "Enter the game with the companion. Click <b>Set up</b>, choose <b>Follow</b>, then <b>Next</b> and <b>Start</b>.", "Invite it to your party with your main character as the leader and leave town."],
        "gallery": [
            ("formation", "Formation: drag the bot to where it should walk, behind you, beside you or ahead"),
            ("multi-pc", "Characters from several PCs in one window"),
            ("looting", "Looting and stashing"),
            ("loot-filter", "Pickit: rules for what to pick up"),
            ("input-method", "Several ways to send input to the game"),
        ],
        "features": [
            ("As bold as you want", "Passive only follows, which suits a character with auras. Defensive hits what it can reach. Aggressive goes to nearby monsters by itself.", "combat-strategy"),
            ("Takes only what is worth it", "A Pickit rule can look at the market price, for example pick up everything worth at least 0.5 Divine. You decide what stays on the ground.", "price-rule"),
            ("Empties its backpack", "When there is no more room, the companion opens a portal, unloads into the stash and comes back.", "town-trip"),
            ("Stays alive", "It rolls out of danger and keeps its distance. Kiting is experimental.", "dodge-kite"),
            ("Joins your party by itself", "Turn on Auto party and add your character to the list, and the companion accepts the invite after a random delay.", "party"),
            ("Starts from a hotkey", "One key turns automation on and off. The rules for flasks and skills are the same as in RhoaMate.", "hotkey"),
        ],
        "faq": [
            ("What do I need?", "A second Path of Exile 2 account and a second game window, on the same PC or on another one. RhoaBot runs only where the companion plays."),
            ("Why does it stand still?", "In towns and hideouts it waits by default. Outside, check that your main character is the party leader. On Atlas maps it needs a license."),
            ("Why doesn't it attack?", "Flasks work right away, but the attack is up to you. Open <b>Reflexes</b>, click a skill slot and choose <b>Main attack</b> in <b>Load preset…</b>"),
            ("Can I play on the same computer?", "Yes. The companion can work in an inactive game window."),
        ],
        "more": [("Follow bot guide", f"{SITE}/docs/guides/follow-bot"), ("All Follow settings", f"{SITE}/docs/follow/follow"), ("RhoaBot Follow on rhoa.bot", f"{SITE}/product/rhoabot-follow")],
        "card": "Your other characters keep up with you, fight and loot on their own.",
    },
    {
        "slug": "rhoabot-farm", "name": "RhoaBot Farm", "tag": "In development", "logo": "rhoabot",
        "title": "RhoaBot Farm: a PoE 2 farm bot for zones and maps",
        "description": "A farm bot for Path of Exile 2 that clears zones and Atlas maps, prepares waystones, loots by price and shows income per hour. Zone farming is free in the acts.",
        "h1": "A farm bot for zones and maps",
        "lead": "It explores an area in Path of Exile 2, kills monsters, picks up loot, takes it to the stash and starts again. Then it shows how much it has earned.",
        "price": "Zone farming in the acts is free", "price_note": f'No time limit. Atlas maps need a license. Licenses are not on sale yet, ask for a free test key on <a href="{DISCORD}">Discord</a>. Farm is still in development.',
        "cta": "Download RhoaBot", "href": BOT_ZIP, "cta_note": "The same app as Follow, Farm is already in it",
        "steps": ["Unpack the archive, run the app and enter the game.", "Click <b>Set up</b>, choose <b>Farm</b>, then <b>Next</b> and <b>Start</b>. Press <b>Insert</b> to pause while you set it up.", "Pick your attack in <b>Reflexes</b> and a zone in <b>Farm</b>. Press <b>Insert</b> again."],
        "gallery": [
            ("video:farm-fight", "RhoaBot Farm clearing a zone"),
            ("farm-overlay", "Its route, targets and the explored part of the map right in the game"),
            ("income", "Loot by day, income per hour and by map"),
            ("farm-settings", "Farm settings"),
        ],
        "features": [
            ("One zone, again and again", "Choose a campaign zone. When the bot has seen 90% of it, it leaves through a portal and starts a new copy of the same zone.", "farm-zone"),
            ("Runs your waystones", "Set the tiers and what to do with each rarity: run as is, improve or skip. The bot can also skip maps with modifiers that are dangerous for your build.", "waystones"),
            ("Loot by price", "Pickit rules check prices on poe.ninja. At first the bot takes everything, then you keep only what is worth it.", "price-rule"),
            ("Every map and every death", "Open any map to see how long it took, what it earned and what it cost. A death is marked on the route with a screenshot.", "session"),
            ("Ask why it picked that up", "The AI assistant reads your filter and explains which rule applied. You can also ask it to change the filter in plain words.", "ai-assistant"),
            ("Your own logic", "Put a routine together from blocks, or write it in TypeScript with command suggestions.", "blueprint"),
        ],
        "faq": [
            ("Where should I start?", "With zones. It is a good way to check that the character survives and attacks with the right skill. Watch the first couple of rounds yourself."),
            ("What happens if the character dies?", "It comes back to life and goes on. The bot returns to a map while portals are left, then opens the next one."),
            ("Does it fight map bosses?", "Yes. You can make it start with the boss, leave the boss for last or not touch it."),
            ("How is it different from Follow?", "Farm plays alone, Follow leads a second character behind you. A Farm license includes Follow."),
        ],
        "more": [("Farm bot guide", f"{SITE}/docs/guides/farm-bot"), ("Map farming settings", f"{SITE}/docs/farm/maps"), ("RhoaBot Farm on rhoa.bot", f"{SITE}/product/rhoabot-farm")],
        "card": "Clears zones and Atlas maps, loots by price and counts the income.",
    },
    {
        "slug": "rhoaswarm", "name": "RhoaSwarm", "tag": "Closed beta", "logo": "rhoaswarm",
        "title": "RhoaSwarm: PoE 2 graphics tweaks and several game windows",
        "description": "Remove fog, shadows and skill effects in Path of Exile 1 and 2, lower the load of background windows and watch CPU, GPU and memory of each client.",
        "h1": "Lighter graphics for several game windows",
        "lead": "RhoaSwarm removes fog, shadows and skill effects in Path of Exile 1 and 2, and lowers the load of windows you rarely look at.",
        "price": "Closed beta", "price_note": "Settings for regular play are free. Tools for running several windows need a license, which is not on sale yet.",
        "cta": "Join us on Discord", "href": DISCORD, "cta_note": "There is no public download yet",
        "steps": [],
        "gallery": [
            ("swarm-cards", "Each game window has its own card with CPU, GPU and memory. The figures are examples"),
            ("swarm-smoother", "Smoother: what to remove from the picture"),
            ("swarm-effects", "Effect settings and exceptions"),
            ("swarm-full-map", "Full map and a camera that moves further away"),
        ],
        "features": [
            ("Ready presets", "Light and Balanced are for playing yourself: less fog, fewer particles and less glare. Any option can be changed.", "swarm-presets"),
            ("No fog, rain or shadows", "Turn off each of them separately and set the brightness.", "swarm-fog"),
            ("Hide the effects of one skill", "Find a skill by name and remove its effects. For example, hide Comet and keep monster effects visible.", "swarm-comet"),
            ("Presets for background windows", "Minimal removes almost all effects, and Bot turns the game world black.", "swarm-minimal"),
            ("FPS limit", "Set a preset and an FPS limit for a whole profile or for a single window.", "swarm-fps"),
        ],
        "faq": [
            ("Does it work with Path of Exile 1?", "Yes, with both games."),
            ("How much FPS will I gain?", "It depends on the PC and the preset. We have no measurements to promise a number yet."),
            ("How many windows are allowed?", 'A GGG employee <a href="https://www.pathofexile.com/forum/view-thread/3488257">wrote on the forum</a> that no more than two are allowed on one computer.'),
        ],
        "more": [("RhoaSwarm on rhoa.bot", f"{SITE}/product/rhoaswarm"), ("Discord", DISCORD)],
        "card": "Removes fog, shadows and effects, lowers the load of background windows.",
    },
]


def esc(text):
    return html.escape(text, quote=True)


def picture(name, alt, root, lazy=True):
    width, height = Image.open(DOCS / "images" / f"{name}.webp").size
    loading = ' loading="lazy"' if lazy else ' fetchpriority="high"'
    return f'<img src="{root}images/{name}.webp" width="{width}" height="{height}" alt="{esc(alt)}"{loading}>'


def tag(page):
    return f'<i{" class=free" if page["tag"] == "Free" else ""}>{page["tag"]}</i>'


def link_to(page, root):
    return f'{root}{page["slug"]}/' if page["slug"] else (root or "./")


def gallery(page, root):
    slides, thumbs = [], []
    for index, (name, caption) in enumerate(page["gallery"]):
        video = name.startswith("video:")
        name = name.removeprefix("video:")
        if video:
            media = f'<video src="{root}media/{name}.mp4" poster="{root}images/{name}.webp" width="1280" height="720" muted loop playsinline controls preload="none" aria-label="{esc(caption)}"></video>'
        else:
            media = f'<button class="zoom" type="button" aria-label="Enlarge: {esc(caption)}">{picture(name, caption, root, index > 0)}</button>'
        slides.append(f'<figure class="slide" id="shot-{index + 1}">{media}<figcaption>{esc(caption)}</figcaption></figure>')
        play = '<span class="play" aria-hidden="true"></span>' if video else ""
        thumbs.append(f'<a href="#shot-{index + 1}" aria-label="{esc(caption)}"><img src="{root}images/{name}.webp" width="160" height="100" alt="" loading="lazy">{play}</a>')
    return f'''<section class="gallery" aria-label="Screenshots">
<div class="stage" tabindex="0">{"".join(slides)}</div>
<div class="strip"><div class="thumbs">{"".join(thumbs)}</div>
<div class="arrows"><button type="button" data-step="-1" aria-label="Previous screenshot">‹</button><button type="button" data-step="1" aria-label="Next screenshot">›</button></div></div>
</section>'''


def build(page):
    root = "../" if page["slug"] else ""
    url = BASE + (page["slug"] + "/" if page["slug"] else "")
    cover = page["gallery"][0][0].removeprefix("video:")
    download = page["href"].endswith("/download")
    data = {
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": page["name"],
        "applicationCategory": "GameApplication", "operatingSystem": "Windows", "url": url,
        "image": f"{BASE}images/{cover}.webp", "description": page["description"],
    }
    if download:
        data["downloadUrl"] = page["href"]
    if page["tag"] == "Free":
        data["offers"] = {"@type": "Offer", "price": "0", "priceCurrency": "USD"}
    tabs = "".join(
        f'<a href="{link_to(other, root)}"{" aria-current=page" if other is page else ""}>'
        f'<img src="{root}images/logo-{other["logo"]}.svg" width="24" height="24" alt=""><span><b>{other["name"]}</b>{tag(other)}</span></a>'
        for other in PAGES)
    features = "".join(
        f'<article><div><h3>{title}</h3><p>{text}</p></div>'
        f'<button class="zoom" type="button" aria-label="Enlarge: {esc(title)}">{picture(image, title, root)}</button></article>'
        for title, text, image in page["features"])
    steps = f'<section class="steps"><h2>How to start</h2><ol>{"".join(f"<li>{step}</li>" for step in page["steps"])}</ol></section>' if page["steps"] else ""
    cards = "".join(
        f'<a class="card" href="{link_to(other, root)}"><img src="{root}images/logo-{other["logo"]}.svg" width="32" height="32" alt="">'
        f'<b>{other["name"]}</b>{tag(other)}<span>{other["card"]}</span></a>'
        for other in PAGES if other is not page)
    more = "".join(f'<li><a href="{link}">{label}</a></li>' for label, link in page["more"])
    faq = "".join(f"<details><summary>{question}</summary><p>{answer}</p></details>" for question, answer in page["faq"])
    started = '<p class="started" role="status" hidden>The download has started. Next: unpack the archive and run the app.</p>' if download else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(page["title"])}</title>
<meta name="description" content="{esc(page["description"])}">
<link rel="canonical" href="{url}">
<link rel="icon" href="{root}images/favicon.png">
<link rel="preload" href="{root}media/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}style.css">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(page["title"])}">
<meta property="og:description" content="{esc(page["description"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}images/{cover}.webp">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>
<script src="{root}page.js" defer></script>
</head>
<body>
<header class="top">
<nav class="tabs" aria-label="Products">{tabs}</nav>
<nav class="links" aria-label="Links"><a href="{SITE}">rhoa.bot</a><a href="{SITE}/docs">Docs</a><a href="{DISCORD}">Discord</a></nav>
</header>
<main>
<section class="hero">
<div class="pitch">
<p class="brand"><img src="{root}images/logo-{page["logo"]}.svg" width="44" height="44" alt="">{page["name"]}</p>
<h1>{page["h1"]}</h1>
<p class="lead">{page["lead"]}</p>
<div class="price{"" if download else " closed"}"><b>{page["price"]}</b><span>{page["price_note"]}</span></div>
<a class="button"{" data-download" if download else ""} href="{page["href"]}">{page["cta"]}</a>
<p class="note">{page["cta_note"]}</p>{started}
</div>
{gallery(page, root)}
</section>
{steps}
<section class="features"><h2>What you get</h2>{features}</section>
<aside class="warn"><b>This is against the game's rules.</b> Programs that work with the game are forbidden by the <a href="{POLICY}">third-party policy</a>, and an account can be closed for using them. Nobody can promise you that it is safe. Decide for yourself.</aside>
<section class="faq"><h2>Questions</h2>{faq}</section>
<section class="next"><div><h2>Learn more</h2><ul>{more}<li><a href="https://github.com/rhoamate/RhoaMate/issues">Report a problem</a></li></ul></div>
<div><h2>Other tools</h2><div class="cards">{cards}</div></div></section>
</main>
<footer>Not affiliated with or endorsed by Grinding Gear Games.</footer>
<dialog class="viewer" aria-label="Screenshot"><button type="button" aria-label="Close">×</button><img alt=""></dialog>
</body>
</html>
'''


for page in PAGES:
    folder = DOCS / page["slug"]
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(build(page), encoding="utf-8", newline="\n")
urls = "".join(f"  <url><loc>{BASE}{page['slug'] + '/' if page['slug'] else ''}</loc></url>\n" for page in PAGES)
(DOCS / "sitemap.xml").write_text(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n',
    encoding="utf-8", newline="\n")
