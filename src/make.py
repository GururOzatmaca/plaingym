import hashlib, json, pathlib

SRC = pathlib.Path(__file__).resolve().parent
ROOT = SRC.parent

EX = {
    "incline_db": ("Incline DB Press", "4 x 6-10", "1-2", "30° bench. Deep stretch, 1s pause at bottom.", None),
    "pec_deck": ("Pec Deck / Cable Fly", "4 x 10-15", "1, last set 0", "Arms wide, slow stretch, squeeze at close.", None),
    "oh_tri": ("Overhead Cable Triceps Ext.", "4 x 10-15", "1, last set 0", "Elbows by ears, full stretch behind head.", None),
    "incline_curl": ("Incline DB Curl", "3 x 8-12", "1, last set 0", "Arm hangs behind torso, no swing.", None),
    "pulldown": ("Pull-up / Lat Pulldown", "4 x 8-12", "1", "Full hang at top, drive elbows to hips.", "Weighted pull-ups also fit here."),
    "cs_row": ("Seated Cable Row", "3 x 8-12", "1", "Let shoulders reach forward on stretch, pull to lower ribs, torso still.", None),
    "cable_lat": ("Cable Lateral Raise (standing)", "4 x 12-20", "1, last set 0", "Single arm, cable across body from low pulley. Lead with elbow, stop at shoulder height.", None),
    "rev_pec": ("Reverse Pec Deck", "3 x 12-20", "1, last set 0", "Arms wide, move from shoulder, no shrug.", None),
    "bench": ("Incline Machine Press", "4 x 4-6", "1-2", "Strength anchor. Shoulder blades pinned, deep stretch, no bounce. Log top set.", None),
    "skull": ("Rope Triceps Pushdown", "2 x 10-15", "1, last set 0", "Elbows pinned to sides, spread rope at bottom, full lockout.", None),
    "preacher": ("Preacher Curl", "3 x 8-12", "1, last set 0", "Own the bottom third. Slow lowering.", None),
    "bb_row": ("Plate-Loaded Machine Row", "3 x 5-8", "1-2", "Strength anchor. Chest on pad, full stretch forward, drive elbows back. Log top set.", None),
    "one_arm_pd": ("Cable Pullover", "2 x 10-15", "1, last set 0", "Hinge slightly, arms near straight, reach high for stretch, sweep rope to hips.", None),
    "db_lat": ("DB Lateral Raise", "4 x 12-20", "1, last set 0", "Stop at shoulder height, 2s lowering.", None),
    "hammer": ("Hammer Curl", "2 x 8-12", "1, last set 0", "Neutral grip, elbows pinned, no swing.", None),
    "hl_fly": ("High-to-Low Cable Fly", "3 x 10-15", "1, last set 0", "Pulleys high, hands sweep down and meet at hip height. Mid and lower chest.", None),
    "sa_oh_tri": ("Single-Arm Overhead Cable Ext.", "3 x 8-12", "1, last set 0", "Back to the stack, elbow by ear, full stretch behind head.", None),
    "np_pulldown": ("Neutral Close-Grip Pulldown", "3 x 5-8", "1-2", "Full hang, pull handle to upper chest, elbows to ribs.", None),
    "shrug": ("DB Shrug", "3 x 10-15", "1", "Straight up, 1s squeeze at top, no rolling. Straps if grip fails.", None),
    "cable_lat3": ("Cable Lateral Raise", "3 x 12-20", "1, last set 0", "Single arm, cable across body from low pulley. Lead with elbow, stop at shoulder height.", None),
    "face_pull": ("Face Pull", "3 x 12-20", "1", "Rotate arms outward at the end. Shoulder health.", None),
}

data = {key: {"name": name, "sets": sets, "rir": rir, "cue": cue, "note": note} for key, (name, sets, rir, cue, note) in EX.items()}

body = json.loads((SRC / "body05.json").read_text())

html = (SRC / "app.html").read_text()
html = html.replace("/*EXDATA*/{}", json.dumps(data, ensure_ascii=False)).replace("/*BODYDATA*/{}", json.dumps(body, separators=(",", ":")))
(ROOT / "index.html").write_text(html)

manifest = {
    "name": "Gym Tracker", "short_name": "Gym Tracker", "start_url": "./", "scope": "./", "display": "standalone",
    "orientation": "portrait", "background_color": "#0a0a0b", "theme_color": "#0a0a0b",
    "icons": [
        {"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
        {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}
(ROOT / "manifest.webmanifest").write_text(json.dumps(manifest, indent=2))

assets = ["./", "index.html", "manifest.webmanifest"] + sorted(f"fonts/{p.name}" for p in (ROOT / "fonts").glob("*.woff2")) + sorted(f"icons/{p.name}" for p in (ROOT / "icons").glob("*.png"))
h = hashlib.sha1()
for a in assets:
    f = ROOT / ("index.html" if a == "./" else a)
    h.update(a.encode())
    if f.exists():
        h.update(f.read_bytes())
version = h.hexdigest()[:10]
sw = f"""const CACHE = "upper-{version}";
const ASSETS = {json.dumps(assets)};
self.addEventListener("install", e => {{
  e.waitUntil(caches.open(CACHE).then(c => Promise.all(ASSETS.map(a => fetch(a, {{cache: "reload"}}).then(r => c.put(a, r))))).then(() => self.skipWaiting()));
}});
self.addEventListener("activate", e => {{
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
}});
self.addEventListener("fetch", e => {{
  if (e.request.method !== "GET") return;
  e.respondWith(caches.match(e.request, {{ignoreSearch: true}}).then(r => r || fetch(e.request)));
}});
"""
(ROOT / "sw.js").write_text(sw)
print("built", version, len(assets), "assets")
