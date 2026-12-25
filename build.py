"""Writes index.html. To add an app, add an entry to APPS, an icon in img/ and its colour in style.css.
Add released=True to an app once its repository has a release, to turn on its download button.
Run: python3 build.py"""
import hashlib, json, pathlib, re, subprocess
HERE = pathlib.Path(__file__).parent
ver = lambda f: f + "?v=" + hashlib.sha256((HERE/f).read_bytes()).hexdigest()[:8]  # new styles load as soon as they change
ORG = "madebyghost"
# The lazy ghost: its body is behind the header's glass pane and its arms are folded over the front.
def eye(x): return f'''<g clip-path="url(#eye{x})"><ellipse cx="{x}" cy="88" rx="12" ry="16" fill="#0d1838"/><circle class="glint" cx="{x+4}" cy="90" r="4" fill="#fff"/><g class="lid"><path d="M{x-16} 60h32v26q-16 6-32 0Z" fill="#fbfcff"/><path d="M{x-14} 86.500q14 5.500 28 0" fill="none" stroke="#0d1838" stroke-width="3"/></g></g>'''
GHOST = f'''<svg class="ghost" viewBox="0 0 200 210" aria-hidden="true"><defs><radialGradient id="sheet" cx=".38" cy=".2" r=".95"><stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#f1f4ff"/><stop offset="1" stop-color="#b9c5f2"/></radialGradient><clipPath id="eye72"><ellipse cx="72" cy="88" rx="12.500" ry="16.500"/></clipPath><clipPath id="eye126"><ellipse cx="126" cy="88" rx="12.500" ry="16.500"/></clipPath></defs>
<g class="slump"><path fill="url(#sheet)" d="M18 210C8 168 8 122 20 84 32 42 62 14 98 14c40 0 70 28 80 70 10 40 10 84 2 126q-13.500 15-27 0q-13.500 15-27 0q-13.500 15-27 0q-13.500 15-27 0q-13.500 15-27 0q-13.500 15-27 0Z"/>
{eye(72)}{eye(126)}<ellipse cx="50" cy="114" rx="11" ry="7" fill="#ffb7c8" opacity=".75"/><ellipse cx="148" cy="114" rx="11" ry="7" fill="#ffb7c8" opacity=".75"/>
<path class="smile" d="M89 114q10 9 20 0" fill="none" stroke="#0d1838" stroke-width="3.500" stroke-linecap="round"/><ellipse class="yawn" cx="99" cy="119" rx="9" ry="12" fill="#5a2540"/></g>
<g class="zs"><text x="154" y="32">z</text><text x="166" y="10">z</text><text x="180" y="-14">z</text></g></svg>'''
ARMS = '''<svg class="ghost" viewBox="0 0 200 210" aria-hidden="true"><g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M176 150C156 141 130 143 110 151q-9 4-8 12" stroke="#aebbec" stroke-width="31"/><path d="M176 150C156 141 130 143 110 151q-9 4-8 12" stroke="#f3f5ff" stroke-width="27"/><path d="M24 150c20-10 44-8 66 1q11 5 10 14" stroke="#aebbec" stroke-width="31"/><path d="M24 150c20-10 44-8 66 1q11 5 10 14" stroke="#fff" stroke-width="27"/></g></svg>'''

# A small picture of what each app does, for the header. Pointing at one plays it.
def pic(inner): return f'<svg class="pic" viewBox="0 0 160 100" aria-hidden="true">{inner}</svg>'
PICS = {
 "agentpulse": pic('<g fill="#fff" fill-opacity=".22"><rect x="18" y="54" width="124" height="10" rx="5"/><rect x="18" y="74" width="124" height="10" rx="5"/></g><rect class="use" x="18" y="54" width="80" height="10" rx="5" fill="#6fe0ae"/><rect class="use" x="18" y="74" width="34" height="10" rx="5" fill="#ffca6b"/><text x="17" y="41" font-size="30">64%</text><text x="91" y="41" font-size="14" fill-opacity=".85">2h left</text>'),
 "cleaner": pic('<g fill="#fff" fill-opacity=".24"><rect x="16" y="14" width="52" height="72" rx="7"/><rect x="72" y="14" width="40" height="40" rx="7"/><rect x="104" y="58" width="40" height="28" rx="7"/></g><g fill="#6fe0ae"><rect class="junk" x="116" y="14" width="28" height="40" rx="7"/><rect class="junk" x="72" y="58" width="28" height="28" rx="7"/></g>'),
 "switchssh": pic('<rect x="20" y="28" width="120" height="44" rx="22" fill="#fff" fill-opacity=".2"/><rect class="knob" x="24" y="32" width="60" height="36" rx="18" fill="#fff"/><text class="work" x="54" y="55" text-anchor="middle" font-size="15">Work</text><text class="home" x="107" y="55" text-anchor="middle" font-size="15">Home</text>'),
 "tvscope": pic('<rect x="22" y="12" width="116" height="66" rx="9" fill="#050b1c" fill-opacity=".6" stroke="#fff" stroke-opacity=".55" stroke-width="3"/><path d="M60 88h40" stroke="#fff" stroke-opacity=".55" stroke-width="4" stroke-linecap="round"/><path class="beat" pathLength="100" d="M32 47h24l7-17 11 34 9-24 5 7h40" fill="none" stroke="#6fe0ae" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'),
 "myra": pic('<rect x="16" y="26" width="128" height="40" rx="10" fill="#050b1c" fill-opacity=".45"/><rect x="20" y="30" width="58" height="32" rx="7" fill="#ffca6b"/><path d="M43 38v16l13-8Z" fill="#0d1838"/><rect class="next" x="82" y="30" width="34" height="32" rx="7" fill="#8cc2ff"/><text x="17" y="86" font-size="13" fill-opacity=".85">8 PM</text><text x="143" y="86" text-anchor="end" font-size="13" fill-opacity=".85">Bedtime</text>'),
}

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

APPLE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.152 6.896c-.948 0-2.415-1.078-3.96-1.04-2.04.027-3.91 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.09 1.013 1.454 2.208 3.09 3.792 3.039 1.52-.065 2.09-.987 3.935-.987 1.831 0 2.35.987 3.96.948 1.637-.026 2.676-1.48 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.22-4.857-.026-3.04 2.48-4.494 2.597-4.559-1.429-2.09-3.623-2.324-4.39-2.376-2-.156-3.675 1.09-4.61 1.09zM15.53 3.83c.843-1.012 1.4-2.427 1.245-3.83-1.207.052-2.662.805-3.532 1.818-.78.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"/></svg>'
WINDOWS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 2h9.500v9.500H2zM12.500 2H22v9.500h-9.500zM2 12.500h9.500V22H2zM12.500 12.500H22V22h-9.500z"/></svg>'
def get(a, key, icon, system):
    if key in a: return f'<a class="get" href="{a[key]}" aria-label="Download for {system}: {a["name"]}">{icon}Download for {system}</a>'
    return f'<p class="get soon" title="Coming soon for {system}">{icon}<span class="sr">{system} version coming </span>Soon</p>'

# repo: where the app is released. The page always links its newest release.
# msi: the Windows installer's address, once there is one.
APPS = [
 dict(id="agentpulse", name="AgentPulse", repo="mehedee/agent-pulse", ask="How much AI usage|do I have left?",
  what="AgentPulse keeps your Claude and|Codex limits in view, so you never|get cut off by surprise.",
  points=[("See what's left","Your 5-hour and weekly limits,|and when each one resets."),
          ("Get a warning","It watches your pace and tells|you if you'll run out early."),
          ("Keep it close","Dock, menu bar, Windows taskbar|or floating on the desktop.")],
  needs="macOS 13 (Apple silicon) or Windows 11.|Not made by Anthropic or OpenAI.",
  demo=PULSE, shot=None),
 dict(id="cleaner", name="Cleaner", brew="cleaner", repo="mehedee/Cleaner", ask="Where did all my|disk space go?",
  what="Cleaner draws your disk as a map,|then clears the files your apps|can make again.",
  points=[("See it as a map","Every folder is a block. Bigger|blocks take more space."),
          ("Clear what's safe","Caches and old build data go in|one click. You review the rest."),
          ("Keep what's yours","Your own files only ever go to|the Trash, and you can undo it.")],
  needs="macOS 14 or later.|Apple silicon and Intel.", demo=CLEAN, shot=("cleaner-map.png",1200,832,"Cleaner showing a disk map with folders sized by the space they use")),
 dict(id="switchssh", name="SwitchSSH", brew="switchssh", mac_only=True, repo="mehedee/SwitchSSH", ask="Did I commit with|my work email?",
  what="SwitchSSH gives each repository|the right key, name and email, so|work and home stay apart.",
  points=[("Choose once","Give a repository its account.|Git uses it from then on."),
          ("Catch mix-ups","It checks your repositories and|shows any on the wrong account."),
          ("Keys stay put","Private keys are never synced.|Touch ID can lock the app.")],
  needs="macOS 13 or later.|Apple silicon.", demo=SSH, shot=None),
 dict(id="tvscope", name="TVScope", brew="tvscope", repo="mehedee/TVScope", ask="What's slowing my|Android TV down?",
  what="TVScope debugs and monitors|your Android TV, with a remote|built in. Made for Sony TVs first.",
  points=[("Watch it live","CPU, memory, storage, Wi-Fi and|processes, in plain words."),
          ("Find the fault","A log of crashes, freezes and|app starts, with past health."),
          ("Take control","Use your trackpad as a remote,|play files and free idle apps.")],
  needs="macOS 14 or later, Apple silicon.|Turn on network debugging on the TV.", demo=TV, shot=None),
 dict(id="myra", name="Myra", repo="mehedee/myra", ask="What can I watch|before bed?",
  what="Myra turns the movie and series|folders on your media server into|a library to browse and play.",
  points=[("Fit your evening","Say when you want to finish.|Tonight lines up what fits."),
          ("Stop scrolling","Pick for Me suggests one title|and says why, or picks another."),
          ("Play or keep","Stream, or save a copy (needs|aria2). Resume where you left off.")],
  needs="macOS 14 or later, Apple silicon.|Reads h5ai, Apache or nginx folders.", demo=MYRA, shot=None),
]

# "|" is a line break. Texts that sit in the same row, or repeat in every section, always have the same number of lines.
LINES = dict(ask=2, what=3, needs=2)
# Links never name a version, so a new release needs no change here. A DMG whose name has no version downloads
# directly; for the others the link opens the newest release, and page.js turns it into the file.
def newest_dmg(repo):
    release = json.loads(subprocess.check_output(["gh", "api", f"repos/{repo}/releases/latest"]))
    name = next(x["name"] for x in release["assets"] if x["name"].endswith(".dmg"))
    latest = f"https://github.com/{repo}/releases/latest"
    return latest if re.search(r"\d+\.\d+", name) else f"{latest}/download/{name}"
for a in APPS: a["dmg"] = newest_dmg(a["repo"])

def lines(t): return " ".join(f"<span>{x}</span>" for x in t.split("|"))
for a in APPS:
    for k,n in LINES.items(): assert a[k].count("|")+1==n, (a["name"],k)
    assert all(d.count("|")==1 for _,d in a["points"]), a["name"]

def brew(a): return f'<div class="cmd"><code>brew install --cask {ORG}/tap/{a["brew"]}</code><button type="button" aria-label="Copy the Homebrew command for {a["name"]}">Copy</button></div>'
def gets(a): return get(a, "dmg", APPLE, "Mac") + ("" if a.get("mac_only") else get(a, "msi", WINDOWS, "Windows"))

def section(a):
    pts = "".join(f"<li><h3>{t}</h3><p class=ln>{lines(d)}</p></li>" for t,d in a["points"])
    return f'''
  <section class="desk" id="{a["id"]}" aria-labelledby="h-{a["id"]}">
    <div class="wrap">
      <div class="intro">
        <h2 id="h-{a["id"]}"><img src="img/icon-{a["name"]}.png" width="64" height="64" alt="">{a["name"]}</h2>
        <p class="what ln">{lines(a["what"])}</p>
        <div class="gets">{gets(a)}<a class="get more" href="https://github.com/{a["repo"]}#readme" data-about="{a["id"]}" aria-haspopup="dialog">Details<span class="sr"> and install options for {a["name"]}</span></a></div>
        <p class="needs ln">{lines(a["needs"])}</p>
      </div>
      <div class="show">{a["demo"]}</div>
      <ul class="points">{pts}</ul>
    </div>
  </section>'''

# The details come from the app's README, which page.js fetches when the dialog opens.
def about(a):
    shot = ""
    if a["shot"]:
        f,w,h,alt = a["shot"]
        shot = f'<img src="img/{f}" width="{w}" height="{h}" loading="lazy" alt="{alt}">'
    return f'''
<dialog class="about" id="about-{a["id"]}" data-repo="{a["repo"]}" aria-labelledby="a-{a["id"]}">
  <header><img src="img/icon-{a["name"]}.png" width="44" height="44" alt=""><h2 id="a-{a["id"]}">{a["name"]}</h2><form method="dialog"><button aria-label="Close">&times;</button></form></header>
  <div class="body" tabindex="0" role="region" aria-label="{a["name"]} details">
    <h3>Install it</h3>
    <div class="gets">{gets(a)}</div>
    {"<p>Or with Homebrew:</p>" + brew(a) if a.get("brew") else "<p>Not on Homebrew yet.</p>"}
    <p class="needs ln">{lines(a["needs"])}</p>{shot}
    <p class="state" role="status"></p><div class="readme"></div>
    <p class="full"><a href="https://github.com/{a["repo"]}#readme">Read the full README on GitHub</a></p>
  </div>
</dialog>'''

asks = "".join(f'<li><a class="{a["id"]}" href="#{a["id"]}">{PICS[a["id"]]}<b class="ln">{lines(a["ask"])}</b><small><img src="img/icon-{a["name"]}.png" width="34" height="34" alt="">{a["name"]}</small></a></li>' for a in APPS)
dock = "".join(f'<a href="#{a["id"]}"><img src="img/icon-{a["name"]}.png" width="56" height="56" alt=""><span>{a["name"]}</span></a>' for a in APPS)
lamps = "".join(f'<i class="lamp {a["id"]}"></i>' for a in APPS)
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#0a1022">
<title>Made by Ghost: free little apps for Mac and Windows</title>
<meta name="description" content="Free little apps for Mac and Windows that each fix one annoyance: AI coding limits, a full disk, mixed-up SSH keys, a slow Android TV and choosing what to watch.">
<meta property="og:title" content="Made by Ghost: free little apps for Mac and Windows">
<meta property="og:description" content="Free little apps for Mac and Windows that each fix one annoyance.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://madebyghost.github.io/">
<meta property="og:image" content="https://madebyghost.github.io/{ver("img/share.png")}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="A sleepy ghost leaning on a row of five small apps">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/ghost.svg">
<link rel="preload" href="fonts/nunito.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{ver("style.css")}">
</head>
<body>
<a class="skip" href="#{APPS[0]["id"]}">Skip to the apps</a>
<div class="light" aria-hidden="true"><i class="lamp"></i>{lamps}</div>
<main>
  <header class="desk hero" id="top">
    <div class="wrap">
      <div>
        <h1>Free little apps, made by Ghost.</h1>
        <p class="what">I'm a lazy ghost. If something annoys me twice, I make an app for it, so I can focus on <s>real work</s> sleeping.</p>
      </div>
      <div class="haunt">{GHOST}</div>
      <ul class="asks glass">{asks}</ul>
      <div class="arms">{ARMS}</div>
    </div>
  </header>{"".join(section(a) for a in APPS)}
  <section class="desk open" id="opening" aria-labelledby="h-open">
    <div class="wrap">
      <h2 id="h-open">Opening an app the first time</h2>
      <p class="what">Apple has checked Cleaner, SwitchSSH and TVScope, so they just open. Not every app here has been checked by Apple or Microsoft, so your computer may stop one once. If you trust the download:</p>
      <div class="os">
        <div><h3>On a Mac</h3><ol>
          <li>Open the app. Close the warning.</li>
          <li>In Settings, open Privacy &amp; Security.</li>
          <li>Choose <b>Open Anyway</b>.</li>
        </ol></div>
        <div><h3>On Windows</h3><ol>
          <li>Open the installer.</li>
          <li>Choose <b>More info</b>.</li>
          <li>Choose <b>Run anyway</b>.</li>
        </ol></div>
      </div>
      <h3>Or let Homebrew do it</h3>
      <p>Even less effort. Paste one of these into Terminal. The other apps aren't on Homebrew yet.</p>
      {"".join(brew(a) for a in APPS if a.get("brew"))}
      <p>Something not working? That's worth getting up for. <a href="https://github.com/{ORG}">Tell Ghost on GitHub</a>.</p>
      <p class="parent">Made by Ghost is part of <b>WorkersLab</b>.</p>
    </div>
  </section>
</main>
<nav class="dock glass" aria-label="Apps">{dock}</nav>
{"".join(about(a) for a in APPS)}
<script src="{ver("page.js")}"></script>
</body>
</html>
'''
pathlib.Path(__file__).with_name("index.html").write_text(page)
