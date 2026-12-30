"""Keeps the cozy room up to date: banner by Vietnam time and season, a cat that
eats the contribution graph, and the fish bowl that visitors fill by opening issues."""
import json, os, re, urllib.request, datetime as dt
from xml.sax.saxutils import escape

VN = dt.timezone(dt.timedelta(hours=7))
REPO = os.environ.get("GITHUB_REPOSITORY", "owastudio147/owastudio147")
OWNER = REPO.split("/")[0]
TOKEN = os.environ.get("GITHUB_TOKEN")

def api(path, data=None, method=None):
    req = urllib.request.Request("https://api.github.com" + path,
        data=json.dumps(data).encode() if data is not None else None, method=method,
        headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read() or b"null")

# ---------- pixel art ----------
FONT = {k: v.split() for k, v in {'!': '00100 00100 00100 00100 00100 00000 00100', '.': '00000 00000 00000 00000 00000 01100 01100', '0': '01110 10001 10011 10101 11001 10001 01110', '1': '00100 01100 00100 00100 00100 00100 01110', '2': '01110 10001 00001 00010 00100 01000 11111', '4': '00010 00110 01010 10010 11111 00010 00010', '7': '11111 00001 00010 00100 01000 01000 01000', ':': '00000 01100 01100 00000 01100 01100 00000', 'A': '01110 10001 10001 11111 10001 10001 10001', 'C': '01110 10001 10000 10000 10000 10001 01110', 'D': '11110 10001 10001 10001 10001 10001 11110', 'E': '11111 10000 10000 11110 10000 10000 11111', 'F': '11111 10000 10000 11110 10000 10000 10000', 'H': '10001 10001 10001 11111 10001 10001 10001', 'I': '11111 00100 00100 00100 00100 00100 11111', 'K': '10001 10010 10100 11000 10100 10010 10001', 'M': '10001 11011 10101 10101 10001 10001 10001', 'N': '10001 11001 11001 10101 10011 10011 10001', 'S': '01111 10000 10000 01110 00001 00001 11110', 'T': '11111 00100 00100 00100 00100 00100 00100', 'a': '00000 00000 01110 00001 01111 10001 01111', 'b': '10000 10000 11110 10001 10001 10001 11110', 'd': '00001 00001 01111 10001 10001 10001 01111', 'e': '00000 00000 01110 10001 11111 10000 01110', 'f': '00110 01001 01000 11100 01000 01000 01000', 'h': '10000 10000 11110 10001 10001 10001 10001', 'i': '00100 00000 01100 00100 00100 00100 01110', 'l': '01100 00100 00100 00100 00100 00100 01110', 'n': '00000 00000 11110 10001 10001 10001 10001', 'o': '00000 00000 01110 10001 10001 10001 01110', 'p': '00000 00000 11110 10001 11110 10000 10000', 'r': '00000 00000 10110 11001 10000 10000 10000', 's': '00000 00000 01111 10000 01110 00001 11110', 't': '01000 01000 11100 01000 01000 01001 00110', 'v': '00000 00000 10001 10001 10001 01010 00100', 'w': '00000 00000 10001 10001 10101 10101 01010', 'y': '00000 00000 10001 10001 01111 00001 01110'}.items()}
FONT.update({k: v.split() for k, v in {'3': '11110 00001 00001 01110 00001 00001 11110', '5': '11111 10000 11110 00001 00001 10001 01110', '6': '00110 01000 10000 11110 10001 10001 01110', '8': '01110 10001 10001 01110 10001 10001 01110', '9': '01110 10001 10001 01111 00001 00010 01100'}.items()})
NARROW = {'i': (1, 4), 'l': (1, 4), '.': (1, 3), ':': (1, 3), '!': (1, 4)}
WALK = ['..............k....k..', '.kk..........kwk..kwk.', 'kwwk.........kwwkkwwk.', 'kwk..........kswwwwsk.', 'kwk..........kwkwwkwk.', '.kwk.........kwwwpwwk.', '..kwkkkkkkkkkkwwwwwk..', '...kwwwsswwwwwwkkkk...', '...kwwssswwwwwwwk.....', '...kwwwwwwwwsswwk.....', '...kwwkkkkkkkwwwk.....']
LEGS = [['..kwk.kwk....kwk.kwk..', '..kk..kk.....kk..kk...'], ['...kwkwk......kwkwk...', '...kkkk.......kkkk....']]
FRONT = ['..k.........k..', '.kok.......kok.', '.kopk.....kpok.', '.koookkkkkoook.', 'koooooooooooook', 'koooooooooooook', 'koooooooooooook', 'koowwwwpwwwwook', '.koowwwkwwwook.', '..kkkkkkkkkkk..', '..kooowwwoook..', '..koowwwwwook..', '..koowwwwwook..', '..kokkwwwkkok..', '..kwwkkkkkwwk..', '..kkkk...kkkk..']

# ---------- banner ----------
def banner_name(now):
    day, hour = now.date(), now.hour
    period = "day" if 5 <= hour < 16 else "sunset" if 16 <= hour < 19 else "night"
    if dt.date(2026, 12, 26) <= day <= dt.date(2027, 1, 3):
        season = "ny"
    elif dt.date(2027, 1, 29) <= day <= dt.date(2027, 2, 15):
        season = "tet"
    else:
        season = "normal"
    if season == "normal":
        return "header-v2.gif" if period == "night" else f"header-{period}.gif"
    if season == "ny":
        return "header-ny.gif" if period == "night" else f"header-ny-{period}.gif"
    return f"header-tet-{period}.gif"

def update_readme(now):
    with open("README.md", encoding="utf-8") as f:
        old = f.read()
    new = re.sub(r"assets/header-[a-z0-9-]+\.gif", "assets/" + banner_name(now), old, count=1)
    if new != old:
        with open("README.md", "w", encoding="utf-8") as f:
            f.write(new)

# ---------- tiny pixel drawing on SVG ----------
def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{extra}/>'

def sprite(rows, pal, x=0, y=0, s=2):
    out = []
    for j, row in enumerate(rows):
        i = 0
        while i < len(row):
            c, n = row[i], 1
            while i + n < len(row) and row[i + n] == c:
                n += 1
            if c in pal:
                out.append(rect(x + i * s, y + j * s, n * s, s, pal[c]))
            i += n
    return "".join(out)

def text(x, y, s, fill, k=2):
    out = []
    for ch in s:
        g = FONT.get(ch)
        if g is None:
            x += 4 * k
            continue
        a, b = NARROW.get(ch, (0, 5))
        out.append(sprite([r[a:b] for r in g], {"1": fill}, x, y, k))
        x += (b - a + 1) * k
    return "".join(out)

def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{escape(label)}">'
            f'<rect width="{w}" height="{h}" rx="10" fill="#2a1e26"/>'
            f'<rect x="4" y="4" width="{w-8}" height="{h-8}" rx="8" fill="none" stroke="#d6be9a" stroke-width="2" stroke-dasharray="6 6"/>'
            f'{body}</svg>\n')

def write(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

# ---------- cat on the contribution graph ----------
EMPTY = "#44333d"
LEVELS = {"FIRST_QUARTILE": "#4f7a58", "SECOND_QUARTILE": "#6f9676",
          "THIRD_QUARTILE": "#94c08f", "FOURTH_QUARTILE": "#c4e6a8"}

def calendar():
    if not TOKEN:
        return 0, []
    q = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{
      totalContributions weeks{contributionDays{weekday contributionLevel}}}}}}"""
    res = api("/graphql", {"query": q, "variables": {"login": OWNER}})
    cal = res["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    cells = [(x, d["weekday"], d["contributionLevel"]) for x, wk in enumerate(cal["weeks"]) for d in wk["contributionDays"]]
    return cal["totalContributions"], cells

def cat_graph(total, cells):
    W, H, X0, Y0, P = 790, 156, 24, 42, 14
    pos = lambda x, y: (X0 + x * P, Y0 + y * P)
    food = sorted((c for c in cells if c[2] in LEVELS), key=lambda c: (c[0], c[1] if c[0] % 2 == 0 else -c[1]))
    # the cat's mouth sits 38px right and 10px below its corner
    stops = [pos(x, y) for x, y, _ in food] or [pos(26, 3)]
    pts = [(-60, stops[0][1] - 10)] + [(px - 34, py - 8) for px, py in stops] + [(W + 10, stops[-1][1] - 10)]
    dist = [0.0]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        dist.append(dist[-1] + max(((bx - ax) ** 2 + (by - ay) ** 2) ** .5, 6))
    dur = round(min(60, max(10, dist[-1] / 70)), 1)
    keys = [d / dist[-1] for d in dist]
    eaten_at = {(x, y): keys[i + 1] for i, (x, y, _) in enumerate(food)}

    body = [text(24, 16, "SNACK TIME", "#f5ede0"),
            text(W - 250, 16, f"SNACKS: {total}", "#e8ae4a")]
    full = {(x, y): lv for x, y, lv in cells} or {(x, y): None for x in range(53) for y in range(7)}
    for (x, y), lv in full.items():
        px, py = pos(x, y)
        fill = LEVELS.get(lv, EMPTY)
        if (x, y) in eaten_at:
            anim = (f'<animate attributeName="fill" values="{fill};{EMPTY}" keyTimes="0;{eaten_at[(x, y)]:.4f}" '
                    f'calcMode="discrete" dur="{dur}s" repeatCount="indefinite"/>')
            body.append(f'<rect x="{px}" y="{py}" width="11" height="11" rx="2" fill="{fill}">{anim}</rect>')
        else:
            body.append(rect(px, py, 11, 11, fill, ' rx="2"'))
    pal = {"k": "#1f1a16", "w": "#eee8e0", "s": "#968c92", "p": "#d6807a"}
    legs = "".join(
        f'<g>{sprite(frame, pal, 0, 22)}<animate attributeName="opacity" values="{v}" keyTimes="0;0.5" '
        f'calcMode="discrete" dur="0.36s" repeatCount="indefinite"/></g>'
        for frame, v in ((LEGS[0], "1;0"), (LEGS[1], "0;1")))
    move = (f'<animateTransform attributeName="transform" type="translate" '
            f'values="{";".join(f"{x} {y}" for x, y in pts)}" keyTimes="{";".join(f"{k:.4f}" for k in keys)}" '
            f'dur="{dur}s" repeatCount="indefinite"/>')
    body.append(f'<g transform="translate({pts[0][0]} {pts[0][1]})">{sprite(WALK, pal)}{legs}{move}</g>')
    return svg(W, H, "".join(body), f"A pixel cat eating {total} contributions")

# ---------- feed the cat ----------
def feed_issues():
    if not TOKEN:
        return []
    found, page = [], 1
    while page <= 30:
        batch = api(f"/repos/{REPO}/issues?state=all&per_page=100&page={page}&sort=created&direction=asc")
        found += [i for i in batch if "pull_request" not in i and i["title"].strip().lower() == "feed"]
        if len(batch) < 100:
            break
        page += 1
    return found

def meal_key(issue):
    when = dt.datetime.fromisoformat(issue["created_at"].replace("Z", "+00:00")).astimezone(VN)
    return issue["user"]["login"], when.date()

def thank(issues):
    """Count one fish per visitor per day, then answer and close the open requests."""
    meals = set()
    for issue in issues:
        first = meal_key(issue) not in meals
        meals.add(meal_key(issue))
        if issue["state"] != "open":
            continue
        msg = (f"Nom nom! That was fish number **{len(meals)}**. The cat says thank you. =^.^="
               if first else "The cat already had your fish today. Come back tomorrow! =^.^=")
        base = f"/repos/{REPO}/issues/{issue['number']}"
        api(base + "/comments", {"body": msg})
        api(base, {"state": "closed", "state_reason": "completed"}, "PATCH")
    return len(meals)

def fishbowl(n):
    W, H = 560, 132
    cat_pal = {"k": "#1f1a16", "o": "#e99a48", "w": "#f6f0e6", "p": "#d6807a"}
    body = [sprite(FRONT, cat_pal, 28, 46, 4)]
    for ex in (40, 68):
        body.append(f'<g>{rect(ex, 66, 8, 8, "#1f1a16")}{rect(ex, 66, 4, 4, "#fefcf7")}'
                    f'<animate attributeName="opacity" values="1;0;1" keyTimes="0;0.93;0.97" calcMode="discrete" dur="4s" repeatCount="indefinite"/></g>')
    # bowl
    body += [rect(124, 44, 116, 72, "#608ea6", ' rx="26"'), rect(146, 36, 72, 12, "#608ea6"),
             rect(142, 32, 80, 5, "#fefcf7"), rect(132, 58, 100, 4, "#bedce6"), rect(146, 104, 72, 6, "#d6be9a")]
    for i in range(min(n, 8)):
        x, y = 146 + (i % 3) * 24, 66 + (i // 3) * 13
        fish = (sprite(["#..##.", "######", "######", "#..##."], {"#": "#f08c3c"}, x, y, 3) + rect(x + 12, y + 3, 3, 3, "#1f1a16"))
        body.append(f'<g>{fish}<animateTransform attributeName="transform" type="translate" values="-6 0;8 0;-6 0" '
                    f'dur="{3 + i % 4 * .6:.1f}s" repeatCount="indefinite"/></g>')
    body += [text(262, 24, "FEED THE CAT", "#f5ede0", 3),
             text(262, 62, f"FISH EATEN: {n}", "#e8ae4a", 2),
             text(262, 92, "one fish per visitor", "#b2c6b3", 2),
             text(262, 110, "per day. press below!", "#b2c6b3", 2)]
    return svg(W, H, "".join(body), f"Feed the cat: {n} fish eaten so far")

def main():
    now = dt.datetime.now(VN)
    update_readme(now)
    write("assets/cat-graph.svg", cat_graph(*calendar()))
    write("assets/fishbowl.svg", fishbowl(thank(feed_issues())))

if __name__ == "__main__":
    main()
