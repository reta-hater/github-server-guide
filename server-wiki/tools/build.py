"""Regenerates the whole site from the data below. Run: python3 tools/build.py"""
import os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "Server Wiki"  # change me
DNT = "https://modrinth.com/datapack/dungeons-and-taverns/gallery"
HB = "https://modrinth.com/datapack/home-brewed"
HBW = "https://app.milanote.com/1WH7sK1gBBalcD?p=FJSlKnrQXw7"
FONT = "https://fonts.googleapis.com/css2?family=Pixelify+Sans:wght@500;700&display=swap"
NAV = [("Home","index.html"),("ME Storage","me-storage/index.html"),("Enchants","enchants/index.html"),("Multiblocks","multiblocks/index.html"),("Potions","potions/index.html")]
e = html.escape
slug = lambda n: re.sub(r"[^a-z0-9]+", "-", n.lower().replace("'", "")).strip("-")
li = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs)

# ---------- data ----------
SW = "Swords, Axes, Tridents, Maces"
# name, description, applies to, max level, incompatible with, other sources
EN = [
("Aerial's Bane","Extra damage to targets that are in the air, whether from knockback, jumping or falling. Also works on Breezes, Vexes and Withers.",SW+", Bows, Crossbows","5",["Damage enchants such as Sharpness and Power"],""),
("Antidote","Negates all damage from the Poison and Wither effects and deals it to the chestplate instead.","Chestplates","1",["Protection enchantments"],""),
("Blowthrough","Works like Piercing, but only for bows.","Bows","4",["Infinity","Tri-shot"],""),
("Curse of Conductivity","Gives a chance to be struck by lightning during a thunderstorm while the item is held or worn.","Any metallic item","1",[],""),
("Ghasted","Arrows turn into ghast fireballs, but crossbows charge more slowly. Higher levels make the explosions bigger.","Crossbows","3",["Multishot","Piercing","Might","Aerial's Bane"],""),
("Gravity","Fires an arrow that pulls in every mob around it when it lands. The arrow is destroyed in the process.","Crossbows","—",[],""),
("Hydro Veil","Happy Ghast healing matches rain or cloud-layer healing, except in the Nether. Also reduces fire and explosion damage per level.","Harnesses","4",[],""),
("Illager's Bane","Extra damage against illagers, ravagers, vexes and witches.",SW,"5",["Damage enchants such as Sharpness"],""),
("Outreach","Increases block interaction range per level, so you can place or break blocks from farther away.","Chestplates","4",[],""),
("Photosynthesis","Restores durability while the user is in direct sunlight, or in block light bright enough to grow crops.","Any item with durability","1",["Mending"],""),
("Might","Boosts arrow damage the way Power does, but for crossbows.","Crossbows","5",["Gravity","Ghasted","Piercing","Multishot"],""),
("Spiteful","At 2.5 hearts or less you deal more damage per level. Whenever a mob hits you, there is a small chance to gain Strength.",SW,"3",[],"Also found in certain Shrines."),
("Swift Soar","Boosts Happy Ghast flying speed while the rider is sprinting.","Harnesses","3",[],""),
("Traveler","Boosts movement speed and step height while sprinting. Slowly drains durability while doing so.","Boots","3",["Soul Speed"],"Also found in random graves inside Dungeons and Taverns structures."),
("Tri-shot","Works like Multishot, but for bows.","Bows","1",["Infinity","Piercing","Multishot"],""),
("Wax Wings","Negates elytra damage from slow gliding, but increases durability drain from firework boosting.","Elytra","1",["Unbreaking"],""),
("Wither Coated","Inflicts Wither on a direct hit. Higher levels hit harder but last shorter, so total Wither damage stays the same and just lands faster. Each attack also costs the item 1 durability.",SW,"3",["Fire Aspect"],""),
]
EN.sort()
TR = [("Desert Ruins",["Outreach"]),("End Castle",["Aerial's Bane","Gravity","Wax Wings"]),("Illager Hideout",["Illager's Bane"]),("Illager Manor",["Illager's Bane"]),("Jungle Ruins",["Photosynthesis"]),("Nether Keep",["Hydro Veil","Swift Soar","Wither Coated"]),("Nether Port",["Swift Soar"]),("Pale Residence",["Spiteful"]),("Piglin Donjon",["Soul Speed"]),("Sealing Halls",["Aerial's Bane","Ghasted","Hydro Veil","Swift Soar","Wither Coated"]),("Lone Citadel",["Wind Burst","Aerial's Bane","Might"]),("Toxic Lair",["Antidote","Blowthrough","Tri-shot"]),("Shrines",["Traveler"]),("Shrine Tower",["Traveler"]),("Bunker",["Traveler"]),("Undead Crypt",["Traveler"]),("Witch Villa",["Curse of Conductivity"])]
TR.sort()
INC = {x[0]: list(x[4]) for x in EN}
for n, inc in list(INC.items()):  # incompatibility goes both ways
    for o in inc:
        if o in INC and n not in INC[o]: INC[o].append(n)
where = lambda n: [s for s, l in TR if n in l]
lk = lambda n: f'<a href="{slug(n)}.html">{e(n)}</a>' if n in INC else e(n)

# name, lead, build steps, rules, how to use, image
MB = [
("Chunkloader","A multiblock that keeps chunks loaded.",["Craft a lodestone and place it down. It must be a crafted lodestone.","Throw a nether star onto the top of the lodestone.","The lodestone is now a chunk loader."],[],[],"chunkloader.png"),
("Elevator","Move between floors by standing on wool.",["Place a wool block.","Throw an ender pearl onto the top of it to make an elevator."],["Wool blocks that connect must be the same color and share the same X and Z coordinates."],["Press Shift to go down.","Jump while standing on top of it to go up."],"elevator.png"),
]

POS = [("Absorption","Golden apple"),("Fire Resistance","Magma cream"),("Haste","Glistering melon slice"),("Instant Health","Any overworld mushroom (brown, red or shelf)"),("Invisibility","Soul sand"),("Jump Boost","Golden carrot"),("Night Vision","Glow berries"),("Regeneration","Ghast tear"),("Resistance","Turtle helmet"),("Slow Falling","Phantom membrane"),("Speed","Sugar"),("Strength","Blaze rod"),("Water Breathing","Pufferfish")]
NEG = [("Blindness","Resin clump"),("Darkness","Sculk shrieker"),("Glowing","Glowstone dust"),("Hunger","Rotten flesh"),("Infested","Cracked stone bricks"),("Instant Damage","Any nether fungus (crimson or warped)"),("Levitation","Shulker shell"),("Mining Fatigue","Prismarine shard"),("Nausea","Sulfur spike"),("Oozing","Slime block"),("Poison","Spider eye"),("Slowness","Snow block"),("Weaving","Cobweb"),("Wither","Wither rose")]
ALT = [("Water Breathing","Nautilus shell","Lasts 8 minutes"),("Absorption","Enchanted golden apple","Level 4, 3 minutes"),("Instant Health","Mushroom stew","Level 2"),("Regeneration","Dried ghast","Level 2, 0:22"),("Leaping","Rabbit foot","Level 2, 1:30"),("Nausea","Potent sulfur","Lasts 3 minutes"),("Wither","Wither skull","Level 3, 0:11"),("Bottle o' Enchanting","Sculk","Brews a bottle o' enchanting")]
STEW = [("Blindness","Azure bluet or open eyeblossom"),("Saturation","Golden dandelion or blue orchid"),("Nausea","Closed eyeblossom"),("Jump Boost","Cornflower"),("Poison","Lily of the valley"),("Regeneration","Oxeye daisy"),("Night Vision","Poppy or torch flower"),("Weakness","Any tulip"),("Wither","Wither rose"),("Fire Resistance","Cactus flower"),("Speed","Pink petals or wildflowers"),("Slow Falling","Dandelion or spore blossom"),("Water Breathing","Lily pad"),("Slowness","Lilac"),("Haste","Peony"),("Strength","Rose bush"),("Glowing","Sunflower"),("Hunger","Pitcher pod"),("Resistance","Allium"),("Teleport, 32-block range like a chorus fruit","Chorus flower")]

# ---------- helpers ----------
def write(path, text):
    p = os.path.join(ROOT, path); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(text)

def page(path, title, body, desc="", cls=""):
    up = "../" * path.count("/"); cur = path.split("/")[0]
    nav = "".join(f'<a href="{up}{h}"{" class=on" if h.split("/")[0] == cur else ""}>{n}</a>' for n, h in NAV)
    write(path, f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} - {SITE}</title><meta name="description" content="{e(desc or title)}">
<link rel="stylesheet" href="{FONT}"><link rel="stylesheet" href="{up}assets/style.css"></head>
<body><header><a class="brand" href="{up}index.html">{SITE}</a><nav>{nav}</nav></header>
<main class="{cls}">{body}</main><footer>Unofficial player guide for the server.</footer></body></html>''')

def shot(name, alt):
    return (f'<div class="shot"><img src="../assets/img/{name}" alt="{e(alt)}" onload="this.parentNode.className+=\' ok\'" '
            f'onerror="this.parentNode.className+=\' empty\';this.remove()"><span>Image goes here: <code>assets/img/{name}</code></span></div>')

def table(head, rows):
    th = "".join(f"<th>{h}</th>" for h in head)
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="wrap"><table><tr>{th}</tr>{tr}</table></div>'
tt = lambda head, rows: table(head, [[e(c) for c in r] for r in rows])

def rows(items):
    return '<div class="rows">' + "".join(f'<a href="{h}"><b>{e(t)}</b><span>{e(d)}</span></a>' for t, h, d in items) + "</div>"

# ---------- pages ----------
page("index.html", "Home", f'<h1>{SITE}</h1><p class="lead">How the server\'s custom systems work: storage, enchantments, multiblocks and brewing.</p>' + rows([
 ("ME Storage", "me-storage/index.html", "Networked storage with autocrafting."),
 ("Custom enchants", "enchants/index.html", f"{len(EN)} enchantments and the structures that trade them."),
 ("Custom multiblocks", "multiblocks/index.html", f"{len(MB)} structures you make by throwing an item onto a block."),
 ("Potion guide", "potions/index.html", "Brewing with the Home Brewed datapack."),
]), "Player guide for the server's custom systems")

# slug, title, lead, body paragraphs, image
ME = [
("patterns","Encoded patterns","Save a recipe once and let the network craft it.",["Recipes are saved as encoded patterns. Normal crafting recipes are crafted virtually by the network, so no machine is needed for them."],"me-patterns.png"),
("pattern-providers","Pattern providers","Send ingredients to machines for recipes the network cannot craft itself.",["Recipes that need a machine go through pattern providers, which push the ingredients into the machine.","Crafts are handed to machines round robin. Providers that hold the same pattern share the workload when there is nothing else to craft."],"me-providers.png"),
("furnace-patterns","Furnace patterns","Smelting patterns that work with any fuel.",["Furnace patterns accept any fuel, including carpets, dried kelp blocks and other unusual fuels."],""),
("processing-subnets","Processing subnets","Reach machines that are far from your main network.",["A subnet extends the range of pattern providers.","For example, two far-away furnaces can be connected through a subnet."],"me-subnet.png"),
("processing-port","Processing port","The processing port block is a composter.",[],"me-port.png"),
("bedrock","Bedrock players","Using ME Storage when you join through Geyser.",["The screens work with plain taps.","The pattern encoder layout can look shifted or scrambled on Bedrock because its slots are laid out differently from Java's."],""),
("commands","Commands","Everything in one book.",["Run /mestorage help in game to get a book that covers everything in the plugin."],""),
]
page("me-storage/index.html", "ME Storage", '<h1>ME Storage</h1><p class="lead">An AE2-style storage network for the server. Store items on a network and autocraft from encoded patterns.</p>' + shot("me-network.png", "An ME Storage network") + rows([(t, s + ".html", lead) for s, t, lead, _, _ in ME]), "ME Storage guide")
for s, t, lead, body, img in ME:
    b = f'<p><a href="index.html">All ME Storage pages</a></p><h1>{e(t)}</h1><p class="lead">{e(lead)}</p>' + (shot(img, t) if img else "") + "".join(f"<p>{e(x)}</p>" for x in body)
    page(f"me-storage/{s}.html", t, b.replace("/mestorage help", "<code>/mestorage help</code>"), lead)

en_rows = [[lk(x[0]), x[3], e(x[2]), e(", ".join(where(x[0])))] for x in EN]
tr_rows = [[e(s), ", ".join(lk(x) for x in l)] for s, l in TR]
page("enchants/index.html", "Custom enchants", f'''<h1>Custom enchants</h1>
<p class="lead">Every custom enchantment is sold by the secret librarian in specific structures from <a href="{DNT}">Dungeons and Taverns</a>.</p>
{table(["Enchant", "Max level", "Applies to", "Secret librarian in"], en_rows)}
<h2>Secret librarian trades by structure</h2>
{table(["Structure", "Enchants"], tr_rows)}
<p>Soul Speed and Wind Burst are vanilla enchantments, so they have no page here.</p>''', "Custom enchantments and where to find them")

for n, d, it, m, _, ex in EN:
    inc = ", ".join(lk(x) for x in INC[n]) or "None"
    obtain = "Secret librarian trade in " + ", ".join(where(n)) + "." + (" " + ex if ex else "")
    page(f"enchants/{slug(n)}.html", n, f'''<p><a href="index.html">All enchants</a></p><h1>{e(n)}</h1><p class="lead">{e(d)}</p>
<dl class="facts"><dt>Applies to</dt><dd>{e(it)}</dd><dt>Max level</dt><dd>{m}</dd><dt>Incompatible with</dt><dd>{inc}</dd><dt>Where to get it</dt><dd>{e(obtain)}</dd></dl>
<p class="note">Structures come from <a href="{DNT}">Dungeons and Taverns</a>.</p>''', d, "glint")

page("multiblocks/index.html", "Custom multiblocks", "<h1>Custom multiblocks</h1><p class=\"lead\">Build these by throwing an item onto a block.</p>" + rows([(x[0], slug(x[0]) + ".html", x[1]) for x in MB]), "Custom multiblocks")
for n, lead, build, rules, use, img in MB:
    b = f'<p><a href="index.html">All multiblocks</a></p><h1>{e(n)}</h1><p class="lead">{e(lead)}</p>{shot(img, n + " multiblock")}<h2>How to build</h2><ol>{li(build)}</ol>'
    if rules: b += f"<h2>Rules</h2><ul>{li(rules)}</ul>"
    if use: b += f"<h2>How to use</h2><ul>{li(use)}</ul>"
    page(f"multiblocks/{slug(n)}.html", n, b, lead)

SUB = '<p class="sub"><a href="index.html">Basics</a><a href="effects.html">Effects</a><a href="stews.html">Stews</a></p>'
page("potions/index.html", "Potion guide", f'''{SUB}<h1>Potion guide</h1>
<p class="lead">The server uses the <a href="{HB}">Home Brewed</a> datapack. Brewing starts early, and the strongest potions need materials from every dimension.</p>
<p class="note">If you install Home Brewed yourself as a datapack, also put its zip in your resource packs folder and enable it. Otherwise potion names show up untranslated. The pack's own <a href="{HBW}">info page</a> has more detail.</p>
{shot("potion-brewing.png", "A brewing stand")}
<h2>The basics</h2>
<ul><li>Put a water bottle in the brewing stand and add the ingredient for the effect you want. Awkward potions are no longer a required step.</li>
<li>Potions and water bottles stack to 8, and stews stack to 16.</li>
<li>Potions are drunk faster but have a cooldown after use.</li>
<li>Splash potions need gunpowder. Turn a splash potion into a lingering one with a wind charge.</li></ul>
<h2>Brewing fuel</h2>
<p>A brew takes 20 seconds by default.</p>
{tt(["Fuel", "Charges", "Time per brew"], [("Coal", "8", "26.7 s"), ("Charcoal", "8", "26.7 s"), ("Lava bucket", "80", "20 s"), ("Blaze powder", "8", "13.3 s"), ("Fire charge", "10", "10 s")])}
<h2>Stronger potions</h2>
{tt(["Ingredient", "Upgrade"], [("Amethyst shard", "Level 1 to 2"), ("Nether wart", "Level 2 to 3"), ("Dragon breath", "Level 3 to 4")])}
<h2>Longer potions</h2>
{tt(["Ingredient", "Most potions", "Short potions"], [("Redstone dust", "3:00 to 8:00", "0:45 to 1:30"), ("Eye of ender", "8:00 to 16:00", "1:30 to 3:00"), ("Nether star", "16:00 to 32:00", "3:00 to 8:00")])}
<p>You can do both, but every strength upgrade shortens the duration. For example, Speed 4 lasts 3 minutes, while Jump Boost 2 can last 16 minutes.</p>
<h2>Prepared bases</h2>
<p>Mundane, awkward and thick potions let you prepare a strength level ahead of time and add any effect ingredient later.</p>
{tt(["Recipe", "Result", "Use it for"], [("Water bottle + amethyst shard", "Mundane potion", "Any level 2 potion"), ("Mundane potion + nether wart", "Awkward potion", "Any level 3 potion"), ("Awkward potion + dragon breath", "Thick potion", "Any level 4 potion")])}''', "Home Brewed potion basics")

page("potions/effects.html", "Potion effects", f'''{SUB}<h1>Potion effects</h1>
<p class="lead">The ingredient that creates each effect from a water bottle.</p>
<h2>Positive effects</h2>{tt(["Effect", "Ingredient"], POS)}
<h2>Negative effects</h2>{tt(["Effect", "Ingredient"], NEG)}
<h2>Stronger alternatives</h2>{tt(["Effect", "Ingredient", "Result"], ALT)}
<p>Turtle Master potions no longer exist, and Resistance now uses the turtle helmet. The datapack notes the Slowness ingredient may change in a future update. Source: <a href="{HB}">Home Brewed</a>.</p>''', "Potion effect ingredients")

page("potions/stews.html", "Suspicious stews", f'''{SUB}<h1>Suspicious stews</h1>
<p class="lead">Stews stack to 16 and carry a small potion effect with you. Brew one with the flower below.</p>
{tt(["Stew effect", "Flower"], STEW)}''', "Suspicious stew flowers")

write("assets/style.css", """:root{--bg:#f6f5fa;--fg:#231f2e;--mut:#615b72;--panel:#ebe8f4;--line:#cfc9e0;--ac:#6a37b3}
@media(prefers-color-scheme:dark){:root{--bg:#16131e;--fg:#ebe7f5;--mut:#a59fb8;--panel:#201c2c;--line:#383250;--ac:#b794f2}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.65 system-ui,-apple-system,"Segoe UI",sans-serif}
h1,h2,.brand{font-family:"Pixelify Sans",ui-monospace,monospace;line-height:1.2}
header{display:flex;flex-wrap:wrap;align-items:center;gap:.4rem 1.6rem;padding:.9rem 1.4rem;border-bottom:3px solid var(--ac)}
.brand{font-size:1.3rem;font-weight:700;color:var(--fg);text-decoration:none}
nav{display:flex;flex-wrap:wrap;gap:.2rem 1.2rem}
nav a{color:var(--mut);text-decoration:none;border-bottom:2px solid transparent}
nav a:hover,nav a.on{color:var(--fg);border-color:var(--ac)}
main{max-width:52rem;margin:0 auto;padding:2rem 1.4rem 4rem}
h1{font-size:2.4rem;margin:.3rem 0 .8rem}h2{font-size:1.5rem;margin:2.4rem 0 .7rem}
a{color:var(--ac)}a:focus-visible{outline:2px solid var(--ac);outline-offset:2px}
.lead{font-size:1.15rem;color:var(--mut);max-width:40rem}
.rows a{display:block;padding:1rem 0;border-top:2px solid var(--line);text-decoration:none;color:var(--fg)}
.rows a:last-child{border-bottom:2px solid var(--line)}
.rows b{font:700 1.4rem "Pixelify Sans",ui-monospace,monospace;color:var(--ac)}
.rows span{display:block;color:var(--mut)}.rows a:hover b{text-decoration:underline}
.facts{display:grid;grid-template-columns:max-content 1fr;gap:.5rem 1.4rem;margin:1.4rem 0}
.facts dt{color:var(--mut)}.facts dd{margin:0}
.glint h1{border-left:8px solid var(--ac);padding-left:.8rem}
.wrap{overflow-x:auto;margin:1rem 0}table{border-collapse:collapse;width:100%}
th,td{text-align:left;padding:.5rem .8rem;border-bottom:1px solid var(--line);vertical-align:top}
th{background:var(--panel);font-weight:600}
.shot{border:2px dashed var(--line);min-height:170px;display:flex;align-items:center;justify-content:center;margin:1.4rem 0;color:var(--mut);background:var(--panel)}
.shot.ok{border:0;background:none;min-height:0}.shot img{max-width:100%;display:block}
.shot span{display:none}.shot.empty span{display:block;padding:1rem;text-align:center}
.note{background:var(--panel);border-left:4px solid var(--ac);padding:.7rem 1rem}
.sub{display:flex;gap:1.2rem;margin:0 0 1rem}
footer{color:var(--mut);padding:2rem 1.4rem;text-align:center;font-size:.9rem}
@media(max-width:560px){.facts{grid-template-columns:1fr}.facts dd{margin-bottom:.6rem}}
""")

# ---------- link check ----------
pages = bad = 0
for dp, _, fs in os.walk(ROOT):
    for f in fs:
        if f.endswith(".html"):
            pages += 1
            for h in re.findall(r'href="([^"#:]+)"', open(os.path.join(dp, f), encoding="utf-8").read()):
                if not os.path.exists(os.path.normpath(os.path.join(dp, h))): bad += 1; print("broken:", f, h)
print("pages:", pages, "broken links:", bad)
