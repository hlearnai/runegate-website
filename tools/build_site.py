"""Runegate website, AR edition.
Every panel copies the game's AR glasses (game/ar.gd, game/holo.gd, world/shaders/holo*.gdshader):
glass GLASS fill, a thin edge at 45%, square corner brackets, RG-OS headers, scanlines, a sweep band,
the power-up line of light, cut gems, turn-counter badges, the rank chip and the BATTLE LOG."""
import html, pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "public"

def c(r, g, b):
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))

# RgConsole.EL_COL
EL = {
    "Fire": c(1.0, 0.36, 0.18), "Ice": c(0.4, 0.85, 1.0), "Lightning": c(1.0, 0.82, 0.22),
    "Water": c(0.22, 0.55, 1.0), "Earth": c(0.45, 0.6, 0.22), "Light": c(1.0, 0.94, 0.72),
    "Dark": c(0.66, 0.36, 1.0), "Solar": c(1.0, 0.64, 0.08), "Gravity": c(0.36, 0.34, 0.95),
    "Radiation": c(0.62, 1.0, 0.08),
}
BASE7 = ["Fire", "Ice", "Lightning", "Water", "Earth", "Light", "Dark"]

SPELLS = [
    ("Steal", "Fire", "Fire", "Take a random card from a player's hand."),
    ("Intercept", "Fire", "Ice", "Take the rune waiting in a player's Spell area."),
    ("Attack", "Fire", "Lightning", "Remove one rune of your choice from a rival's portal console."),
    ("Shield", "Ice", "Ice", "Blocks one attack or wipe on your portal console for 3 turns."),
    ("Search", "Ice", "Lightning", "Draw 3 cards, keep 1, then play one more card."),
    ("Wipe", "Lightning", "Lightning", "Remove ALL runes from a rival's portal console. A Shield blocks it."),
    ("Steam", "Water", "Fire", "Burns away a player's Shield, even a fortified one, and every effect on their portal console."),
    ("Flood", "Water", "Water", "Draw 2 extra cards."),
    ("Fortify", "Earth", "Earth", "Your Shield holds one more hit."),
    ("Rockfall", "Lightning", "Earth", "Every opponent loses the rune waiting in their Spell area."),
    ("Reveal", "Ice", "Light", "See an opponent's secret Key until your next turn is over."),
    ("Restore", "Light", "Light", "Put back the last crystal you lost."),
    ("Cloak", "Ice", "Dark", "Your portal console can't be targeted for 3 turns."),
    ("Drain", "Fire", "Dark", "Take a lit crystal from a rival's portal console: a rune you are missing."),
    ("Freeze", "Ice", "Water", "A player can't cast spells for 3 turns."),
    ("Swap", "Lightning", "Water", "You and a player swap one random card from your hands."),
    ("Mire", "Water", "Earth", "A player skips their draw for 3 turns."),
    ("Seal", "Ice", "Earth", "A player's Spell area is sealed for 3 turns: no spells."),
    ("Forge", "Fire", "Earth", "Discard 1 card from your hand, then draw 2."),
    ("Scorch", "Fire", "Light", "A player discards a random card from their hand."),
    ("Foresight", "Lightning", "Light", "Draw 1 card, then look at the next 3 cards of the Main Deck."),
    ("Insight", "Earth", "Light", "See a player's whole hand for a few seconds."),
    ("Cleanse", "Water", "Light", "Removes Freeze, Mire, Blackout, Curse and Seal from you."),
    ("Blackout", "Lightning", "Dark", "For 3 turns, every spell this player casts comes out as a random one."),
    ("Mirror", "Light", "Dark", "The next harmful spell aimed at you hits its caster instead."),
    ("Undertow", "Water", "Dark", "Take the top card of the discard pile into your hand."),
    ("Curse", "Earth", "Dark", "Every rune a player puts on their portal console for 3 turns crumbles."),
    ("Eclipse", "Dark", "Dark", "Puts out every Shield and Cloak on the table, then you draw 1 card."),
]

DLC = [
    ("Solar", 8, "Blaze, Melt, Overload, Daybreak, Sunfall, Sunbeam, Twilight, Supernova"),
    ("Gravity", 9, "Recoil, Stasis, Tug, Linger, Ballast, Lens, Singularity, Event Horizon, Capture"),
    ("Radiation", 10, "Meltdown, Decay, Fallout, Scatter, Burial, Beacon, Contagion, Chain Reaction, Solar Wind, Pulsar"),
]

# main.gd COSMIC_COL
EVENTS = [
    ("ASTEROID FIELD", c(0.95, 0.62, 0.3), "A meteor storm sets the horizon on fire and pounds the castle. Every rune waiting in a Spell area is smashed."),
    ("BLACK HOLE", c(0.55, 0.28, 1.0), "It drags the castle and the islands toward it, then swallows every player's whole hand."),
    ("GRAVITY SURGE", c(0.42, 0.4, 1.0), "Gravity lets go: the castle and the floor float away, then slam back down. Every secret Key is replaced."),
    ("SUN FLARE", c(1.0, 0.78, 0.22), "A second sun bursts and sets the forest ablaze. Every Shield and every effect burns away."),
    ("RADIATION BELTS", c(0.62, 1.0, 0.08), "Green auroras, sick fog and lightning. Every portal console loses a crystal, unless a Shield soaks it."),
]

FEATS = [("SPELLCASTER", "Cast 3 different spells", 300), ("HUNTER", "Hurt your rivals with spells", 600),
         ("UNTOUCHED", "Win without losing a crystal", 1000), ("EFFICIENT", "Win in only a few turns", 1500)]

e = lambda s: html.escape(s, quote=True)

def gem(col, lit=True, size=14):
    """ar.gd _gem: a tall cut hexagon; lit = filled + white facet + glow; unlit = dim outline."""
    s = 10
    pts = [(0, -1.25), (0.62, -0.45), (0.62, 0.5), (0, 1.1), (-0.62, 0.5), (-0.62, -0.45)]
    P = " ".join("%.2f,%.2f" % (x * s + 10, y * s + 13) for x, y in pts)
    facet = "10,0.5 16.2,8.5 10,12"
    h = round(size * 26 / 20)
    if lit:
        return (f'<svg class="gem lit" style="--g:{col}" width="{size}" height="{h}" viewBox="0 0 20 26" aria-hidden="true">'
                f'<polygon points="{P}" fill="{col}" fill-opacity=".95" stroke="#fff" stroke-opacity=".55" stroke-width="1"/>'
                f'<polygon points="{facet}" fill="#fff" fill-opacity=".55"/></svg>')
    return (f'<svg class="gem" width="{size}" height="{h}" viewBox="0 0 20 26" aria-hidden="true">'
            f'<polygon points="{P}" fill="none" stroke="{col}" stroke-opacity=".6" stroke-width="1.2"/></svg>')

def win(inner, edge="var(--cyan)", head=None, right="RG-OS", cls="", tag="div", extra=""):
    """An AR glass window (ar.gd _glass + _brackets), optional ◆ header with the RG-OS mark and a rule."""
    hd = ""
    if head:
        hd = (f'<div class="hd"><span class="ht">{head}</span><span class="hr">{right}</span></div>')
    return f'<{tag} class="win pw {cls}" style="--edge:{edge}" {extra}><i class="bk"></i>{hd}{inner}</{tag}>'

def badge(n, col, edge="var(--cyan)", full=3):
    """ar.gd effect counter: filled disc, a ring, an arc for turns left, the number."""
    frac = max(0.0, min(1.0, n / full)) if isinstance(n, (int, float)) else 1.0
    return (f'<span class="badge" style="--f:{col};--e:{edge};--p:{frac * 100:.0f}%"><b>{n}</b></span>')

# ---------------------------------------------------------------- page parts
cards_fan = "".join(
    f'<img class="card" style="--i:{i - 3};--a:{abs(i - 3)}" src="img/card_{n.lower()}.webp" alt="{n} rune card" width="160" height="264" loading="eager">'
    for i, n in enumerate(BASE7))

steps = [
    ("PICK YOUR SECRET KEY", "Draw a card from the Main Deck. Its rune is your Key, hidden from everyone else."),
    ("LIGHT YOUR CONSOLE", "Place runes on your portal console. Each rune lights a crystal. Light every crystal in play to activate it."),
    ("CAST SPELLS", "Put two runes in your Spell area to cast one of 28 spells: attack, steal, shield, spy and more."),
    ("UNLOCK THE PORTAL", "With your console active and a card matching your Key in hand, unlock the Portal. First one through wins."),
]
step_rows = "".join(
    f'<div class="row">{badge(i + 1, "var(--cyan)")}<div><div class="rn">{t}</div><div class="rw">{d}</div></div></div>'
    for i, (t, d) in enumerate(steps))

rune_cards = "".join(
    f'<figure class="rc" style="--g:{EL[n]}"><img src="img/card_{n.lower()}.webp" alt="{n} rune card" width="160" height="264" loading="lazy">'
    f'<figcaption>{gem(EL[n])} {n.upper()}</figcaption></figure>' for n in BASE7)

world = [
    ("SPELLS HIT THE WORLD", "Big spells tear the clouds apart, flood the stone floor with light and make the ground lift and shake."),
    ("EFFECTS YOU CAN SEE", "Freeze crusts your console with ice and brings snow. Mire brings rain and mud, Curse brings ash, Blackout brings a storm."),
    ("A LIVING SKY", "Day turns to night with bright stars and shooting stars. Light and Dark spells pull the sky toward noon or midnight."),
    ("THE PORTAL FOLLOWS YOU", "Every crystal you light shines on the great Portal. Lose one and it goes dark. Activate yours and the arch blazes."),
]
world_wins = "".join(win(f'<div class="wt">{t}</div><p>{d}</p>', cls="mini") for t, d in world)

# status windows: YOU / CPU 1 / CPU 2, like _world_tags
def status(name, col, lit, rows, turn=False):
    gems = "".join(gem(EL[n], n in lit, 12) for n in ["Fire", "Ice", "Lightning", "Water", "Earth"])
    rr = "".join(
        f'<div class="frow">{badge(t, fc, "var(--cyan)" if good else "var(--warn-soft)")}'
        f'<b style="color:{fc}">{nm}</b><span class="{"good" if good else "bad"}">{what}</span></div>'
        for nm, what, t, fc, good in rows)
    arrows = '<i class="ta l"></i><i class="ta r"></i>' if turn else ""
    return win(f'{arrows}<div class="sn" style="color:{col}">{name}</div><div class="gems">{gems}</div>'
               + (f'<div class="fx">{rr}</div>' if rows else ""), edge=col, cls="status" + (" turn" if turn else ""))

status_demo = (
    status("YOU", "#5fd0ff", ["Fire", "Ice", "Water"], [("SHIELD", "blocks the next attack", 3, c(0.35, 1.0, 0.6), True)], turn=True)
    + status("CPU 1", "#ff9a3d", ["Fire", "Lightning", "Water", "Earth"], [("FROZEN", "can't cast spells", 2, c(0.5, 0.85, 1.0), False),
                                                                          ("CURSED", "every rune placed crumbles", 1, c(0.55, 1.0, 0.4), False)])
    + status("CPU 2", "#ff6bb0", ["Ice"], [("CLOAK", "can't be targeted or looked at", 3, c(0.75, 0.42, 1.0), True)])
)

modes = [
    ("PLAY VS CPU", "1 to 3 CPU rivals, each with its own playing style every game. 3 to 7 runes in play, or up to 10 with the Cosmic DLC."),
    ("MULTIPLAYER", "2 to 4 players on the same home network. One hosts, the others join; the host picks the runes and Cosmic Events."),
    ("WATCH DEMO", "Sit back and watch the CPUs play a full game, to see the rules and the spells in action."),
]
mode_btns = "".join(f'<div class="hbtn"><b>{t}</b><span>{d}</span></div>' for t, d in modes)

def spell_card(nm, a, b, d):
    col = EL[a] if a != "Light" else EL[b] if b != "Light" else EL["Light"]
    return (f'<article class="sc" style="--s:{col}"><div class="sn2">{nm.upper()}</div>'
            f'<div class="rec">{gem(EL[a], True, 11)} {a.upper()} + {gem(EL[b], True, 11)} {b.upper()}</div>'
            f'<p>{e(d)}</p><div class="ready">READY &nbsp;·&nbsp; click to cast</div></article>')
spell_grid = "".join(spell_card(*s) for s in SPELLS)

def offer(n, cnt, lst):
    col = EL[n]
    rays = "".join(f'<i style="--r:{i * 360 / 14}deg"></i>' for i in range(14))
    return win(f'<div class="of"><div class="ofg"><div class="rays">{rays}</div><img src="img/card_{n.lower()}.webp" alt="{n} rune card" width="120" height="198"></div>'
               f'<div class="oft"><div class="ofh">NEW CRYSTAL</div><div class="ofn" style="color:{col}">{n.upper()} CRYSTAL</div>'
               f'<div class="ofs">{cnt} new spells</div><p>{lst}</p></div></div>', edge=col, cls="offer")
offers = "".join(offer(*d) for d in DLC)

def notice(t, col, d):
    return win(f'<div class="nb">{t}</div><p>{e(d)}</p>', edge=col, head="⚠ COSMIC EVENT", cls="notice")
notices = "".join(notice(*ev) for ev in EVENTS)

feat_line = "   ".join(f'◆ {n}' for n, _, _ in FEATS)
feat_rows = "".join(f'<div class="frow">{badge("◆", "var(--gold)", "var(--gold)", 1)}<b style="color:var(--gold)">{n}</b><span class="good">{d}</span><em>+{x:,} ORBS</em></div>'
                    for n, d, x in FEATS)

log_lines = [
    ("You placed a Fire rune on your console", c(1.0, 0.36, 0.18)),
    ("CPU 1 cast FREEZE on you", c(0.5, 0.85, 1.0)),
    ("Your SHIELD blocked CPU 2's ATTACK", c(0.35, 1.0, 0.6)),
    ("You cast DRAIN on CPU 1: Earth taken", c(0.66, 0.36, 1.0)),
    ("COSMIC EVENT: SUN FLARE", c(1.0, 0.78, 0.22)),
    ("Your portal console is ACTIVE!", c(1.0, 0.8, 0.3)),
]
log_html = "".join(f'<div class="ll" style="--c:{col};--a:{0.4 + 0.6 * (i + 1) / 6:.2f}">›&nbsp; {e(t)}</div>' for i, (t, col) in enumerate(log_lines))

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Runegate: The Last Portal</title>
<meta name="description" content="Runegate: The Last Portal is a 3D fantasy card game of runes, spells and secret Keys. Light every crystal on your console, then unlock the Portal before your rivals do. Coming soon on Steam.">
<meta property="og:title" content="Runegate: The Last Portal">
<meta property="og:description" content="Light every crystal on your console. Unlock the Portal with your secret Key. Stop your rivals with 28 spells.">
<meta property="og:type" content="website">
<meta property="og:image" content="https://runegate.us/img/card_back_runegate.webp">
<meta name="theme-color" content="#010b13">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<canvas id="stars" aria-hidden="true"></canvas>
<div class="scan" aria-hidden="true"></div>

<header class="top">
  {win('<a class="brand" href="#top">◆ RUNEGATE</a><nav><a href="#how">HOW TO PLAY</a><a href="#world">WORLD</a><a href="#modes">MODES</a><a href="#spells">SPELLS</a><a href="#dlc">COSMIC DLC</a><a href="#rewards">REWARDS</a></nav><span class="link"><i></i>RG-OS LINK</span>', cls="navwin")}
</header>

<main id="top">
  <section class="hero">
    <img class="vortex" src="img/vortex.webp" alt="" aria-hidden="true" width="900" height="900">
    <div class="title">
      <div class="rule"></div>
      <h1>RUNEGATE</h1>
      <div class="sub">THE &nbsp;LAST &nbsp;PORTAL</div>
      <div class="rule"></div>
    </div>
    {win('<span class="tag">NEXT</span><span class="type" data-text="Light every crystal on your console. Unlock the Portal with your secret Key."></span><i class="caret"></i>', cls="next")}
    <div class="fan">{cards_fan}</div>
    <div class="start">COMING &nbsp;SOON &nbsp;ON &nbsp;STEAM</div>
  </section>

  <section id="how" class="block">
    {win(f'<p class="lead">A 3D fantasy card game of runes, spells and secret Keys, played in a living world of floating islands.</p><div class="rows">{step_rows}</div>', head="◆ HOW TO PLAY", cls="big")}
    {win(f'<div class="rcards">{rune_cards}</div><p class="note">You start with Fire, Ice and Lightning. Unlock Water, Earth, Light and Dark in order with the Orbs you earn by playing. Every new rune adds a crystal to your portal console and new spells to the game.</p>', head="◆ SEVEN RUNES", right="7 / 7", cls="big")}
  </section>

  <section id="world" class="block">
    {win('<p class="lead">Every game is played in a full 3D world: floating islands, an ancient castle, mountains in the mist and a giant Portal that glows brighter as you light your crystals. You see it all through your AR glasses.</p>', head="◆ A WORLD THAT FIGHTS BACK", cls="big")}
    <div class="grid4">{world_wins}</div>
    <div class="cap">YOUR AR GLASSES · every player's crystals and effects, live</div>
    <div class="statuses">{status_demo}</div>
  </section>

  <section id="modes" class="block">
    {win(f'<div class="hbtns">{mode_btns}</div>', head="◆ WAYS TO PLAY", cls="big")}
  </section>

  <section id="spells" class="block">
    {win(f'<p class="lead">Every pair of runes makes exactly one spell.</p><div class="spells">{spell_grid}</div>', head="◆ SPELLS LIST", right="28 SPELLS", cls="big")}
  </section>

  <section id="dlc" class="block">
    {win('<p class="lead"><b class="gold">$9.99</b>: three new runes, unlocked right away, 27 new spells, Cosmic Events, a bonus of 25,000 Orbs and 30 cosmetic picks.</p>', head="◆ COSMIC DLC", right="EXPANSION", cls="big", edge="var(--gold)")}
    <div class="offers">{offers}</div>
    <div class="cap">COSMIC EVENTS · switch them on in any game: every few rounds the sky itself attacks, and the whole world shakes</div>
    <div class="notices">{notices}</div>
  </section>

  <section id="rewards" class="block">
    <div class="rwrow">
      {win('<div class="lbl">RANK 1</div><div class="rk">CADET</div><div class="bar"><i></i></div><div class="orbs">1,600 ORBS</div><p>24 ranks. Every Orb you earn counts. Climb from Cadet to Last Portal Keeper.</p>', edge="var(--gold)", cls="chip")}
      {win(f'<div class="fx">{feat_rows}</div>', head="◆ FEATS · HOW YOU WON", right="RANK REPORT", edge="var(--gold)", cls="feats")}
    </div>
    <div class="grid2">
      {win('<p>The whole base game unlocks with Orbs you earn by playing. Real money never buys Orbs or runes. Only the Cosmic DLC is paid.</p>', head="◆ FAIR TO PLAY", cls="mid")}
      {win("<p>Six shelves to make the game yours: Card Backs, Card Trails, Key Glows, Victory shows, Sky Themes and Ambient effects like fireflies, petals and embers. Get them with picks (2 for $0.99, 10 for $2.99, 30 for $6.99), all at once with the Collector&#x27;s Vault, or with the Deluxe Edition ($24.99, includes the Cosmic DLC). Looks only, never power.</p>", head="◆ COSMETICS", right="STORE", cls="mid", edge="var(--gold)")}
    </div>
  </section>

  <section class="block">
    <div class="grid2">
      {win(f'<div class="lbl">BATTLE LOG</div><div class="log">{log_html}</div>', cls="logwin")}
      {win('<div class="rows"><div class="row">' + badge("AR", "var(--cyan)") + '<div><div class="rn">AR GUIDE</div><div class="rw">Status windows over every console show each player&#x27;s crystals, Shield and effects, with the turns left. Hover one to have it explained.</div></div></div><div class="row">' + badge("◆", "var(--cyan)") + '<div><div class="rn">SPELLS LIST + BATTLE LOG</div><div class="rw">See what your selected card can cast, and every move as it happens.</div></div></div><div class="row">' + badge("3D", "var(--cyan)") + '<div><div class="rn">A 3D ANIMATION FOR EVERY SPELL</div><div class="rw">Built from the elements of its two runes.</div></div></div></div>', head="◆ ALSO INSIDE", cls="mid")}
    </div>
  </section>
</main>

<footer>{win('<span class="link"><i></i>RG-OS LINK</span><span>RUNEGATE: THE LAST PORTAL &copy; 2026</span><span class="dim">runegate.us</span>', cls="navwin")}</footer>

<script src="ar.js" defer></script>
</body>
</html>
"""

css = r"""/* Runegate website: the game's AR glasses (game/ar.gd, game/holo.gd, holo shaders) */
:root{
  --cyan:#73ebff;            /* RgAR.CYAN 0.45,0.92,1.0 */
  --dim:rgba(77,184,224,.6); /* RgAR.DIM */
  --label:rgba(173,235,255,.95);
  --glass:rgba(1,11,19,.72); /* RgAR.GLASS */
  --text:#dbf7ff;            /* RgAR.TEXT */
  --soft:#b3e6ff;            /* RgHolo.TEXT_SOFT */
  --gold:#ffcc4d;            /* RgAR.GOLD */
  --warn:#ff6b57;            /* RgAR.WARN */
  --warn-soft:#ff8073;
  --green:#73ffbf;           /* READY */
  --ol:rgba(0,13,23,.85);    /* the text outline */
  --font:"Bahnschrift","Barlow Semi Condensed","Segoe UI",Arial,sans-serif;
}
*{box-sizing:border-box;margin:0;padding:0}
html{background:#010b13;scroll-behavior:smooth}
body{color:var(--text);font:500 17px/1.5 var(--font);letter-spacing:.01em;min-height:100vh;
  background:radial-gradient(1200px 700px at 50% -5%,rgba(40,120,160,.35),transparent 70%),linear-gradient(180deg,#03141f,#010b13 60%)}
#stars{position:fixed;inset:0;width:100%;height:100%;z-index:-2}
.scan{position:fixed;inset:0;pointer-events:none;z-index:50;
  background:repeating-linear-gradient(0deg,rgba(115,235,255,.035) 0 1px,transparent 1px 3px)}
.scan::after{content:"";position:absolute;left:0;right:0;height:16vh;top:-16vh;
  background:linear-gradient(180deg,transparent,rgba(115,235,255,.06),transparent);animation:sweep 5.5s linear infinite}
@keyframes sweep{to{top:100vh}}
a{color:inherit;text-decoration:none}
/* every text gets the game's dark outline (_txt: draw_string_outline) */
.win,.title,.start,.cap,.hb{text-shadow:0 0 2px var(--ol),0 0 3px var(--ol),1px 1px 0 var(--ol),-1px -1px 0 var(--ol)}

/* ---------------- the AR window (ar.gd _glass + _brackets) ---------------- */
.win{position:relative;background:var(--glass);padding:22px 24px;
  border:1.4px solid color-mix(in srgb,var(--edge) 45%,transparent);
  box-shadow:0 0 22px color-mix(in srgb,var(--edge) 12%,transparent),inset 0 0 40px color-mix(in srgb,var(--edge) 5%,transparent)}
.win::before{content:"";position:absolute;inset:0;pointer-events:none;
  background:repeating-linear-gradient(0deg,color-mix(in srgb,var(--edge) 7%,transparent) 0 1px,transparent 1px 4px)}
.bk,.bk::before,.bk::after{position:absolute;pointer-events:none}
.bk{inset:-1.5px}
.win>.bk{background:
  linear-gradient(var(--edge),var(--edge)) left top/18px 3px no-repeat,
  linear-gradient(var(--edge),var(--edge)) left top/3px 18px no-repeat,
  linear-gradient(var(--edge),var(--edge)) right top/18px 3px no-repeat,
  linear-gradient(var(--edge),var(--edge)) right top/3px 18px no-repeat,
  linear-gradient(var(--edge),var(--edge)) left bottom/18px 3px no-repeat,
  linear-gradient(var(--edge),var(--edge)) left bottom/3px 18px no-repeat,
  linear-gradient(var(--edge),var(--edge)) right bottom/18px 3px no-repeat,
  linear-gradient(var(--edge),var(--edge)) right bottom/3px 18px no-repeat}
/* header: "◆ TITLE ... RG-OS" + rule with ticks (HoloFrame / _end_panel / _notice) */
.hd{display:flex;justify-content:space-between;align-items:baseline;margin:-4px 0 16px;padding-bottom:10px;position:relative;
  border-bottom:1px solid color-mix(in srgb,var(--edge) 45%,transparent)}
.hd::after{content:"";position:absolute;left:0;right:0;bottom:-6px;height:5px;
  background:repeating-linear-gradient(90deg,var(--dim) 0 1px,transparent 1px 16px)}
.ht{color:var(--edge);font-weight:600;font-size:20px;letter-spacing:.06em}
.hr{color:var(--dim);font-size:14px;letter-spacing:.12em}
.lbl{color:var(--label);font-size:13px;letter-spacing:.12em;margin-bottom:4px}

/* power up (ar.gd _pw_begin): a line of light widens, then the window opens out of it, stuttering */
.pw{--pw:1}
.js .pw:not(.on){opacity:0}
.js .pw.on{animation:pwopen .75s cubic-bezier(.2,.8,.2,1) both}
.js .pw.on::after{content:"";position:absolute;left:50%;top:50%;height:3px;width:100%;transform:translate(-50%,-50%) scaleX(0);
  background:#ccffff;box-shadow:0 0 12px 4px rgba(115,235,255,.45);animation:pwline .75s ease-out both;pointer-events:none}
@keyframes pwopen{0%,38%{transform:scaleY(.02);opacity:0}40%{opacity:1}52%{opacity:.3}58%{opacity:1}64%{opacity:.5}70%{opacity:1}100%{transform:scaleY(1);opacity:1}}
@keyframes pwline{0%{transform:translate(-50%,-50%) scaleX(0);opacity:1}45%{transform:translate(-50%,-50%) scaleX(1);opacity:1}100%{transform:translate(-50%,-50%) scaleX(1);opacity:0}}

/* ---------------- top bar ---------------- */
.top{position:sticky;top:0;z-index:40;padding:10px 16px 0}
.navwin{display:flex;align-items:center;justify-content:space-between;gap:18px;padding:12px 22px;--edge:var(--cyan)}
.brand{color:var(--gold);font-weight:700;font-size:20px;letter-spacing:.1em}
.navwin nav{display:flex;gap:22px;flex-wrap:wrap}
.navwin nav a{color:var(--label);font-size:14px;letter-spacing:.12em}
.navwin nav a:hover{color:#fff;text-shadow:0 0 8px var(--cyan)}
.link{display:flex;align-items:center;gap:8px;color:var(--dim);font-size:13px;letter-spacing:.14em;white-space:nowrap}
.link i{width:10px;height:10px;border-radius:50%;background:rgb(102,255,179);box-shadow:0 0 8px rgb(102,255,179);animation:blink 1s steps(1) infinite}
@keyframes blink{50%{opacity:.35}}

/* ---------------- hero: the TITLE screen (ar.gd _title) + NEXT strip + your hand ---------------- */
.hero{position:relative;isolation:isolate;min-height:calc(100vh - 70px);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;padding:40px 16px 60px;overflow:hidden;text-align:center}
.vortex{position:absolute;left:50%;top:44%;width:min(980px,130vw);height:auto;transform:translate(-50%,-50%);z-index:-1;opacity:.5;
  animation:spin 70s linear infinite;
  -webkit-mask:radial-gradient(circle,#000 30%,transparent 70%);mask:radial-gradient(circle,#000 30%,transparent 70%)}
@keyframes spin{to{transform:translate(-50%,-50%) rotate(360deg)}}
.title{width:min(760px,92vw)}
.rule{height:2px;background:color-mix(in srgb,var(--cyan) 60%,transparent);margin:0 auto;animation:ruleout 1.2s ease-out both}
@keyframes ruleout{from{width:0}to{width:100%}}
h1{font-family:var(--font);font-weight:700;color:var(--gold);font-size:clamp(64px,13vw,150px);line-height:1;letter-spacing:.04em;margin:18px 0 6px;
  text-shadow:0 0 3px var(--ol),0 0 6px var(--ol),2px 2px 0 var(--ol),-2px -2px 0 var(--ol),0 0 40px rgba(255,204,77,.45);animation:glow 3.9s ease-in-out infinite}
@keyframes glow{50%{color:#f2bd45;text-shadow:0 0 3px var(--ol),0 0 6px var(--ol),2px 2px 0 var(--ol),-2px -2px 0 var(--ol),0 0 24px rgba(255,204,77,.3)}}
.title .sub{color:var(--text);font-size:clamp(20px,3.4vw,34px);letter-spacing:.2em;margin-bottom:18px}
.next{display:flex;align-items:center;gap:14px;padding:10px 18px 10px 10px;max-width:min(860px,94vw);text-align:left}
.tag{background:rgba(115,235,255,.18);color:var(--cyan);font-weight:700;font-size:16px;letter-spacing:.1em;padding:6px 16px}
.type{color:var(--text);font-size:clamp(16px,2.1vw,22px)}
.caret{width:2px;height:1.1em;background:rgba(115,235,255,.8);animation:blink .8s steps(1) infinite}
.fan{position:relative;height:300px;width:min(760px,96vw);margin:4px 0 10px}
.card{position:absolute;left:50%;top:0;width:150px;height:auto;border-radius:10px;transform-origin:50% 100%;
  transform:translateX(calc(-50% + var(--i)*62px)) translateY(calc(var(--a)*var(--a)*4px)) rotate(calc(var(--i)*6deg));
  box-shadow:0 10px 26px rgba(0,0,0,.6);transition:transform .25s}
.card:hover{transform:translateX(calc(-50% + var(--i)*62px)) translateY(-22px) rotate(calc(var(--i)*6deg)) scale(1.08);z-index:5;box-shadow:0 0 0 2px var(--gold),0 0 26px rgba(255,204,77,.6)}
.platforms{display:flex;flex-wrap:wrap;gap:12px;justify-content:center}
/* hologram buttons (main.gd: RgHolo.box(0.1,0.4,0.5,0.12 / CYAN_DIM) -> hover CYAN) */
.hb{color:var(--text);font-weight:600;font-size:15px;letter-spacing:.1em;padding:10px 18px;border-radius:4px;
  background:rgba(26,102,128,.12);border:2px solid rgba(77,179,217,.55);transition:.15s}
.hb:hover{background:rgba(51,153,191,.3);border-color:var(--cyan)}
.start{color:var(--cyan);font-size:clamp(20px,2.6vw,30px);letter-spacing:.2em;animation:pulse 1.4s ease-in-out infinite}
@keyframes pulse{50%{opacity:.45}}

/* ---------------- sections ---------------- */
.block{max-width:1180px;margin:0 auto;padding:40px 18px;display:grid;gap:22px}
.big{--edge:var(--cyan)}
.lead{color:var(--soft);font-size:18px;margin-bottom:16px}
.note{color:var(--soft);margin-top:18px}
.gold{color:var(--gold)}
p{color:var(--soft)}
.cap{color:var(--label);font-size:14px;letter-spacing:.14em;text-align:center;margin-top:6px}
.rows{display:grid;gap:14px}
.row{display:grid;grid-template-columns:auto 1fr;gap:14px;align-items:center}
.rn{color:var(--cyan);font-weight:600;letter-spacing:.06em;font-size:18px}
.rw{color:var(--soft);font-size:16px}
/* the effect counter (ar.gd): disc in its colour, a ring, an arc = turns left, the number */
.badge{position:relative;display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;flex:none;
  background:color-mix(in srgb,var(--f) 35%,transparent);box-shadow:0 0 0 1.5px var(--e)}
.badge::before{content:"";position:absolute;inset:-5px;border-radius:50%;
  background:conic-gradient(var(--f) var(--p),transparent 0);-webkit-mask:radial-gradient(circle,transparent 18px,#000 18.5px 20px,transparent 20.5px);mask:radial-gradient(circle,transparent 18px,#000 18.5px 20px,transparent 20.5px)}
.badge b{color:#fff;font-size:13px;font-weight:700}
.gem.lit{filter:drop-shadow(0 0 5px var(--g));animation:gb 2.6s ease-in-out infinite}
@keyframes gb{50%{filter:drop-shadow(0 0 2px var(--g))}}
.rcards{display:grid;grid-template-columns:repeat(7,1fr);gap:12px}
.rc img{width:100%;height:auto;border-radius:8px;box-shadow:0 0 0 1px color-mix(in srgb,var(--g) 50%,transparent),0 8px 18px rgba(0,0,0,.5);transition:.2s}
.rc img:hover{transform:translateY(-6px);box-shadow:0 0 0 2px var(--g),0 0 22px var(--g)}
.rc figcaption{display:flex;align-items:center;justify-content:center;gap:6px;color:var(--g);font-weight:600;letter-spacing:.08em;margin-top:8px;font-size:14px}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:22px}
.mini{--edge:var(--cyan);padding:18px}
.wt{color:var(--cyan);font-weight:600;letter-spacing:.06em;margin-bottom:6px}
.mid{--edge:var(--cyan)}

/* status windows YOU / CPU n (ar.gd _world_tags) */
.statuses{display:flex;flex-wrap:wrap;justify-content:center;gap:28px;align-items:flex-end}
.status{min-width:250px;padding:12px 14px 12px;text-align:center}
.status.turn{border-color:var(--edge)}
.sn{font-weight:700;font-size:22px;letter-spacing:.06em;filter:brightness(1.25)}
.gems{display:flex;gap:6px;justify-content:center;margin:4px 0 2px}
.fx{border-top:1px solid color-mix(in srgb,var(--edge) 30%,transparent);margin-top:8px;padding-top:8px;display:grid;gap:6px;text-align:left}
.frow{display:flex;align-items:center;gap:8px;font-size:14px;flex-wrap:wrap}
.frow .badge{width:22px;height:22px}
.frow .badge::before{inset:-4px;-webkit-mask:radial-gradient(circle,transparent 13.5px,#000 14px 15.3px,transparent 15.8px);mask:radial-gradient(circle,transparent 13.5px,#000 14px 15.3px,transparent 15.8px)}
.frow .badge b{font-size:11px}
.frow b{letter-spacing:.05em;filter:brightness(1.15)}
.frow .good{color:#c6f6ff;font-size:12.5px}
.frow .bad{color:#ffc3bd;font-size:12.5px}
.frow em{font-style:normal;margin-left:auto;color:var(--gold);font-weight:600}
.ta{position:absolute;top:12px;width:0;height:0;border-top:8px solid transparent;border-bottom:8px solid transparent;animation:arw .5s ease-in-out infinite alternate}
.ta.l{left:-22px;border-left:12px solid var(--edge)}
.ta.r{right:-22px;border-right:12px solid var(--edge)}
@keyframes arw{from{opacity:1;translate:0}to{opacity:.4;translate:0}}
.ta.l{animation-name:arl}.ta.r{animation-name:arr}
@keyframes arl{from{transform:translateX(0);opacity:1}to{transform:translateX(-4px);opacity:.45}}
@keyframes arr{from{transform:translateX(0);opacity:1}to{transform:translateX(4px);opacity:.45}}

/* modes: big hologram buttons */
.hbtns{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.hbtn{padding:18px;border-radius:4px;background:rgba(26,102,128,.12);border:2px solid rgba(77,179,217,.55);transition:.15s}
.hbtn:hover{background:rgba(51,153,191,.3);border-color:var(--cyan)}
.hbtn b{display:block;color:var(--text);font-size:20px;letter-spacing:.1em;margin-bottom:6px}
.hbtn span{color:var(--soft);font-size:15.5px}

/* spells: the Free Spell window cards (main.gd: box(col .07, col .55, 2, 6) -> hover col .22) */
.spells{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.sc{padding:14px 14px 12px;border-radius:6px;background:color-mix(in srgb,var(--s) 7%,transparent);border:2px solid color-mix(in srgb,var(--s) 55%,transparent);transition:.15s}
.sc:hover{background:color-mix(in srgb,var(--s) 22%,transparent);border:3px solid color-mix(in srgb,var(--s) 70%,#fff);padding:13px 13px 11px}
.sn2{color:color-mix(in srgb,var(--s) 55%,#fff);font-weight:700;font-size:20px;letter-spacing:.04em}
.rec{display:flex;align-items:center;gap:4px;color:rgba(204,235,255,.75);font-size:12.5px;letter-spacing:.06em;margin:2px 0 6px}
.sc p{font-size:14.5px}
.ready{color:var(--green);font-size:12.5px;letter-spacing:.06em;margin-top:8px;opacity:0;transition:.15s}
.sc:hover .ready{opacity:1}

/* DLC: the NEW CRYSTAL offer (ar.gd _offer_panel) */
.offers{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.offer{padding:18px}
.of{display:grid;grid-template-columns:120px 1fr;gap:16px;align-items:center}
.ofg{position:relative;display:grid;place-items:center}
.ofg img{position:relative;width:110px;height:auto;border-radius:7px;box-shadow:0 0 0 2px var(--edge),0 0 22px var(--edge);animation:float 4s ease-in-out infinite}
@keyframes float{50%{transform:translateY(-5px)}}
.rays{position:absolute;inset:-30px;animation:spin2 18s linear infinite}
@keyframes spin2{to{transform:rotate(360deg)}}
.rays i{position:absolute;left:50%;top:50%;width:3px;height:90px;margin-left:-1.5px;transform-origin:50% 0;transform:rotate(var(--r));
  background:linear-gradient(180deg,color-mix(in srgb,var(--edge) 40%,transparent),transparent)}
.ofh{color:var(--gold);font-size:14px;letter-spacing:.14em;animation:pulse 1s ease-in-out infinite}
.ofn{font-size:28px;font-weight:700;letter-spacing:.03em;line-height:1.1;filter:brightness(1.3)}
.ofs{color:var(--text);font-weight:600;margin:4px 0}
.offer p{font-size:14px}
/* Cosmic Events: notices (ar.gd _notice) */
.notices{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}
.notice{padding:16px}
.notice .hd{margin-bottom:12px}
.notice .ht{font-size:13px}
.notice .hr{font-size:11px}
.nb{color:color-mix(in srgb,var(--edge) 70%,#fff);font-weight:700;font-size:20px;letter-spacing:.04em;margin-bottom:6px}
.notice p{font-size:14px}

/* rewards: the rank chip (ar.gd _rank_chip) and the feats */
.rwrow{display:grid;grid-template-columns:330px 1fr;gap:22px;align-items:start}
.chip{padding:16px}
.rk{color:#ffdd88;font-size:28px;font-weight:700;letter-spacing:.04em;line-height:1}
.bar{height:6px;background:rgba(255,204,77,.18);margin:10px 0 6px}
.bar i{display:block;height:100%;width:62%;background:var(--gold);box-shadow:0 0 8px var(--gold);animation:fill 2.2s ease-out both}
@keyframes fill{from{width:0}}
.orbs{position:absolute;right:16px;top:16px;color:#ffe199;font-size:13px;letter-spacing:.1em}
.chip p{font-size:14.5px;margin-top:6px}
.feats .frow{font-size:16px;padding:4px 0}
.feats .frow .good{font-size:15px}

/* battle log (ar.gd _log_panel) */
.logwin{--edge:var(--cyan);align-self:start}
.log{display:grid;gap:4px;margin-top:6px}
.ll{color:var(--c);opacity:var(--a);font-size:16px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ll:last-child{animation:flash 1.2s ease-out}
@keyframes flash{from{color:#fff}}

footer{padding:20px 16px 30px;max-width:1180px;margin:0 auto}
footer .navwin{font-size:14px;letter-spacing:.1em;color:var(--label)}
footer .dim{color:var(--dim)}

@media (max-width:1000px){
  .spells{grid-template-columns:repeat(2,1fr)} .grid4{grid-template-columns:repeat(2,1fr)}
  .notices{grid-template-columns:repeat(2,1fr)} .offers{grid-template-columns:1fr} .rcards{grid-template-columns:repeat(4,1fr)}
  .rwrow,.grid2,.hbtns{grid-template-columns:1fr}
}
@media (max-width:640px){
  .navwin nav{display:none}
  .spells,.grid4,.notices{grid-template-columns:1fr}
  .rcards{grid-template-columns:repeat(3,1fr)}
  .card{width:84px;transform:translateX(calc(-50% + var(--i)*36px)) translateY(calc(var(--a)*var(--a)*2px)) rotate(calc(var(--i)*6deg))}.fan{height:170px}
  .of{grid-template-columns:96px 1fr}.ofg img{width:90px}
  .status{min-width:0;width:100%}
}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.js .pw{opacity:1!important}}
"""

js = r"""// Runegate website: stars, typing, and AR windows powering up as they come into view (ar.gd _pw_begin)
document.documentElement.classList.add('js');
(() => {
  const c = document.getElementById('stars'), x = c.getContext('2d'); let s = [], w, h;
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  function size(){ w = c.width = innerWidth * devicePixelRatio; h = c.height = innerHeight * devicePixelRatio;
    s = Array.from({length: Math.round(w * h / 11000)}, () => ({x: Math.random()*w, y: Math.random()*h, r: Math.random()*1.3+.3, p: Math.random()*6.28, v: Math.random()*.02+.004})); }
  function draw(){ x.clearRect(0,0,w,h); for (const t of s){ t.p += t.v; x.globalAlpha = .25 + .55*Math.abs(Math.sin(t.p));
    x.fillStyle = '#cfefff'; x.beginPath(); x.arc(t.x, t.y, t.r*devicePixelRatio, 0, 6.28); x.fill(); } if (!still) requestAnimationFrame(draw); }
  addEventListener('resize', size); size(); draw();
})();
(() => {
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting){ e.target.classList.add('on'); io.unobserve(e.target); } }), {threshold: .12});
  document.querySelectorAll('.pw').forEach((el, i) => { el.style.animationDelay = (el.closest('.statuses,.notices,.offers,.grid4') ? (Array.from(el.parentNode.children).indexOf(el) * 0.12) : 0) + 's'; io.observe(el); });
  // the NEXT strip types itself in (ar.gd _guide: 95 letters a second)
  const t = document.querySelector('.type'); if (t){ const full = t.dataset.text; let n = 0;
    const step = () => { t.textContent = full.slice(0, ++n); if (n < full.length) setTimeout(step, 1000/95); };
    setTimeout(step, 700); }
})();
"""

notfound = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Lost in the void | Runegate</title><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link href="https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css"></head>
<body><canvas id="stars" aria-hidden="true"></canvas><div class="scan"></div>
<main class="hero"><div class="win pw notice" style="--edge:var(--warn);max-width:560px;width:92vw;text-align:left"><i class="bk"></i>
<div class="hd"><span class="ht">⚠ WARNING</span><span class="hr">RG-OS</span></div>
<div class="nb" style="font-size:34px">LOST IN THE VOID</div><p>This portal leads nowhere.</p>
<p style="margin-top:14px"><a class="hb" href="/">RETURN TO RUNEGATE</a></p></div></main>
<script src="/ar.js" defer></script></body></html>
"""

(OUT / "index.html").write_text(page, encoding="utf-8")
(OUT / "style.css").write_text(css, encoding="utf-8")
(OUT / "ar.js").write_text(js, encoding="utf-8")
(OUT / "404.html").write_text(notfound, encoding="utf-8")
(OUT / "stars.js").unlink(missing_ok=True)
print("ok")
