"""Writes index.html. To add an app, add an entry to APPS, an icon in img/ and its colour in style.css.
Add released=True to an app once its repository has a release, to turn on its download button.
Run: python3 build.py"""
import hashlib, pathlib
HERE = pathlib.Path(__file__).parent
ver = lambda f: f + "?v=" + hashlib.sha256((HERE/f).read_bytes()).hexdigest()[:8]  # new styles load as soon as they change
ORG = "madebyghost"
GHOST = '''<svg class="ghost" viewBox="0 0 64 72" aria-hidden="true"><path class="sheet" d="M8 32C8 15 18 4 32 4s24 11 24 28v32c0 4-5 5-7 1.500-2-3.500-6-3.500-8 0s-6 3.500-8.500 0-6.500-3.500-8.500 0-6 3.500-8 0S8 68 8 64Z"/><g class="eyes"><ellipse cx="25" cy="30" rx="3.600" ry="5"/><ellipse cx="41" cy="30" rx="3.600" ry="5"/></g></svg>'''

PULSE = '''
<div class="demo glass pulse-demo">
  <div class="bar" data-level="ok">
    <img src="img/icon-AgentPulse.png" width="44" height="44" alt="">
    <div class="rows">
      <div><span>5h</span><b class="pct">64%</b><i class="track"><i class="fill"></i></i><span>2h 5m</span></div>
      <div><span>Week</span><b>71%</b><i class="track"><i class="fill" style="width:71%"></i></i><span>4d 15h</span></div>
    </div>
  </div>
  <p class="say" role="status">You're fine until the reset.</p>
  <label>Drag to use up your allowance<input type="range" min="0" max="100" value="36" aria-label="Allowance used"></label>
</div>'''
BLOCKS = [("Projects",3,3,0),("Movies",3,2,0),("App caches",2,2,388),("Build data",2,1,199),("Documents",3,2,0),("Pictures",3,1,0),("Packages",2,1,178)]
CLEAN = '<div class="demo glass clean-demo"><div class="map">' + "".join(
    f'<div class="block{" safe" if mb else ""}" style="--w:{w};--h:{h}"><b>{n}</b>{f"<span>{mb} MB</span>" if mb else ""}</div>' for n,w,h,mb in BLOCKS
) + '''</div>
  <div class="act"><p class="say" role="status"><b>765 MB</b> is safe to clean.</p><button type="button">Clean it</button></div>
</div>'''
SSH = '''
<div class="demo glass ssh-demo">
  <div class="repos" role="group" aria-label="Repositories">
    <button type="button" aria-pressed="true" data-as="Work" data-mail="you@company.example" data-key="id_work">company-api</button>
    <button type="button" aria-pressed="false" data-as="Personal" data-mail="you@home.example" data-key="id_personal">weekend-game</button>
    <button type="button" aria-pressed="false" data-as="Client" data-mail="you@client.example" data-key="id_client">client-website</button>
  </div>
  <dl aria-live="polite"><div><dt>Account</dt><dd data-f="as">Work</dd></div><div><dt>Commits as</dt><dd data-f="mail">you@company.example</dd></div><div><dt>SSH key</dt><dd data-f="key">id_work</dd></div></dl>
  <p class="say">Open a repository. Your identity changes with it.</p>
</div>'''
TV = '''
<div class="demo glass tv-demo">
  <div class="set">
    <div class="tv" aria-hidden="true"><i class="tile">Movies</i><i class="tile">Music</i><i class="tile">Photos</i><i class="tile">Games</i></div>
    <div class="pad" tabindex="0" role="application" aria-label="Remote trackpad. Use the left and right arrow keys to move on the TV, and Return to open or close an app."><span>Remote<br><small>Move, then click</small></span></div>
  </div>
  <div class="reads">
    <div><p>CPU <b class="cpu">12%</b></p><svg viewBox="0 0 100 40" preserveAspectRatio="none" aria-hidden="true"><polyline/></svg></div>
    <div><p>Memory <b class="free"></b></p><div class="mem" aria-hidden="true"><i class="use"></i><i class="idle"></i><i class="sys"></i></div><p class="key"><span class="use">In use</span><span class="idle">Idle apps</span><span class="sys">Android</span></p></div>
  </div>
  <ul class="log" role="log" aria-label="Event log"></ul>
  <div class="act"><p class="say">Open Games and see what goes wrong.</p><button type="button">Free idle apps</button></div>
</div>'''

MYRA = '''
<div class="demo glass myra-demo">
  <p class="say" role="status"></p>
  <div class="evening" aria-hidden="true"></div>
  <p class="ends" aria-hidden="true"><span>8 PM</span><span>10 PM</span><span>12 AM</span></p>
  <label>Finish by <b class="by"></b><input type="range" min="45" max="240" step="5" value="150" aria-label="Finish time"></label>
</div>'''

APPS = [
 dict(id="agentpulse", name="AgentPulse", repo="agent-pulse", ask="Will Claude or Codex run out before I'm done?",
  what="AgentPulse keeps your Claude and Codex limits in view, beside the Dock or in the menu bar, so you never get cut off by surprise.",
  points=[("See what's left","Your 5-hour and weekly allowance, and the time until each one resets."),
          ("Know before you run out","It watches your pace and warns you if you'll hit the limit early."),
          ("Put it where you look","Beside the Dock, in the menu bar or floating on the desktop.")],
  needs="macOS 13 or later, Apple silicon. Works with Claude Code and Codex. Unofficial, not affiliated with Anthropic or OpenAI.",
  demo=PULSE, shot=("details.png",680,760,"AgentPulse details card with both providers, their limits and pace")),
 dict(id="cleaner", name="Cleaner", repo="cleaner", ask="Where did all my disk space go?",
  what="Cleaner draws your disk as a map, so you can see what's big, and clears the files your apps can make again.",
  points=[("See it as a map","Every folder is a block. The bigger the block, the more space it takes."),
          ("Clear what's safe","Caches and old build data go in one click. Anything else waits for your review."),
          ("Keep what's yours","Your own files only ever go to the Trash, with Undo.")],
  needs="macOS 14 or later, Apple silicon and Intel.", demo=CLEAN, shot=("cleaner-map.png",1200,832,"Cleaner showing a disk map with folders sized by the space they use")),
 dict(id="switchssh", name="SwitchSSH", repo="switchssh", ask="Did I just commit with my work email?",
  what="SwitchSSH gives every Git repository the right SSH key, name and email, so work and personal code stay apart.",
  points=[("One account per repository","Choose it once. Git uses the right key and author from then on."),
          ("Catch mix-ups","It checks your repositories and shows the ones set to the wrong account."),
          ("Keys stay on your Mac","Private keys are never synced. You can lock the app with Touch ID.")],
  needs="macOS 13 or later, Apple silicon.", demo=SSH, shot=None),
 dict(id="tv-monitor", name="TV-Monitor", repo="tv-monitor", ask="What is slowing down my Android TV?",
  what="TV-Monitor debugs and monitors your Android TV from your Mac, with a full remote built in. It was made for Sony BRAVIA first.",
  points=[("Watch it live","CPU, memory, storage, Wi-Fi and every process, explained in plain words."),
          ("Find the fault","An event log of crashes, freezes and app starts, plus health history over time."),
          ("Take control","Use your trackpad and keyboard as the remote, play files on the TV, and free idle apps.")],
  needs="macOS 14 or later, Apple silicon. Tested on Sony BRAVIA, and works with other Android TV and Google TV sets. Turn on network debugging first. Nothing to install on the TV.", demo=TV, shot=None),
 dict(id="myra", name="Myra", url="https://github.com/mehedee/myra/releases/latest", released=True, ask="What can I watch before bed?",
  what="Myra turns the movie and series folders on your own media server into a library you can browse, play and download.",
  points=[("Fit your evening","Say when you want to finish, and Tonight lines up what fits."),
          ("Stop scrolling","Pick for Me suggests one title and tells you why. Not in the mood? Ask for another."),
          ("Play or keep","Stream from your server or save a copy. It remembers where you stopped.")],
  needs="macOS 14 or later, Apple silicon. Reads h5ai, Apache and nginx folder listings. Downloads need aria2. Myra comes with no movies or series.", demo=MYRA, shot=None),
]

def section(a):
    pts = "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t,d in a["points"])
    shot = ""
    if a["shot"]:
        f,w,h,alt = a["shot"]
        shot = f'<details><summary>See the real app</summary><img src="img/{f}" width="{w}" height="{h}" loading="lazy" alt="{alt}"></details>'
    get = f'<a class="get" href="{a.get("url") or f"https://github.com/{ORG}/{a["repo"]}/releases/latest"}">Download {a["name"]}</a>' if a.get("released") else '<p class="get soon">Coming soon</p>'
    return f'''
  <section class="desk" id="{a["id"]}" aria-labelledby="h-{a["id"]}">
    <div class="wrap">
      <div class="intro">
        <h2 id="h-{a["id"]}"><img src="img/icon-{a["name"]}.png" width="64" height="64" alt="">{a["name"]}</h2>
        <p class="what">{a["what"]}</p>
        {get}
        <p class="needs">{a["needs"]}</p>
      </div>
      <div class="show">{a["demo"]}{shot}</div>
      <ul class="points">{pts}</ul>
    </div>
  </section>'''

asks = "".join(f'<li><a href="#{a["id"]}"><img src="img/icon-{a["name"]}.png" width="52" height="52" alt=""><span><b>{a["ask"]}</b><small>{a["name"]}</small></span></a></li>' for a in APPS)
dock = "".join(f'<a href="#{a["id"]}"><img src="img/icon-{a["name"]}.png" width="56" height="56" alt=""><span>{a["name"]}</span></a>' for a in APPS)
lamps = "".join(f'<i class="lamp {a["id"]}"></i>' for a in APPS)
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#0a1022">
<title>Made by Ghost: free apps for your Mac</title>
<meta name="description" content="Free Mac apps that each fix one annoyance: AI coding limits, a full disk, mixed-up SSH keys, a slow Android TV and choosing what to watch.">
<meta property="og:title" content="Made by Ghost: free apps for your Mac">
<meta property="og:description" content="Free Mac apps that each fix one annoyance.">
<link rel="icon" href="img/ghost.svg">
<link rel="stylesheet" href="{ver("style.css")}">
</head>
<body>
<a class="skip" href="#{APPS[0]["id"]}">Skip to the apps</a>
<div class="light" aria-hidden="true"><i class="lamp"></i>{lamps}</div>
<main>
  <header class="desk hero" id="top">
    <div class="wrap">
      <div>
        <h1>Free Mac apps, made by Ghost.</h1>
        <p class="what">Each one fixes a single annoyance, then gets out of your way.</p>
      </div>
      <div class="haunt">{GHOST}</div>
      <ul class="asks glass">{asks}</ul>
    </div>
  </header>{"".join(section(a) for a in APPS)}
  <section class="desk open" id="opening" aria-labelledby="h-open">
    <div class="wrap">
      <h2 id="h-open">Opening an app the first time</h2>
      <p class="what">Apple hasn't checked these apps, so your Mac will stop them once. If you trust the download:</p>
      <ol>
        <li>Open the app, then close the warning.</li>
        <li>Go to System Settings, then Privacy &amp; Security.</li>
        <li>Choose <b>Open Anyway</b>.</li>
      </ol>
      <p>Something not working? <a href="https://github.com/{ORG}">Tell Ghost on GitHub</a>.</p>
      <p class="parent">Made by Ghost is part of <b>WorkersLab</b>.</p>
    </div>
  </section>
</main>
<nav class="dock glass" aria-label="Apps"><div class="sitter" aria-hidden="true">{GHOST}</div>{dock}</nav>
<script src="{ver("page.js")}"></script>
</body>
</html>
'''
pathlib.Path(__file__).with_name("index.html").write_text(page)
