#!/usr/bin/env python3
"""Generate the deficit-exercise HTML pages. Run: python _gen.py"""
import os, json, html

BASE = os.path.dirname(os.path.abspath(__file__))

EXERCISES = [
    {
        "id": "01-else-block",
        "nr": 1,
        "titel": "else-Block & isFree mit size()",
        "punkte": 3,
        "defizit": "D1+D2",
        "beschreibung": """Implementiere die Methode <code>boolean isFree()</code> in einer Klasse <code>Room</code>.
        <ul>
          <li><code>private ArrayList&lt;String&gt; attendees</code> ist gegeben.</li>
          <li><code>private int maxAttendees</code> ist gegeben.</li>
          <li><strong>Vergleiche die <em>Größe</em> der Liste, nicht die Liste selbst.</strong></li>
          <li>Schreibe explizit <code>else { return false; }</code>.</li>
        </ul>""",
        "starter": """import java.util.ArrayList;

public class Room {
    private ArrayList<String> attendees = new ArrayList<>();
    private int maxAttendees = 10;

    public boolean isFree() {
        // dein Code
    }
}""",
        "checks": [
            ("attendees.size() statt attendees", r"attendees\.size\s*\(\s*\)", 1),
            ("Vergleich mit maxAttendees", r"<\s*maxAttendees|maxAttendees\s*>", 0.5),
            ("if-Block mit return true", r"if\s*\([^)]*\)\s*\{?\s*return\s+true", 0.75),
            ("else-Block mit return false", r"else\s*\{?\s*return\s+false", 0.75),
        ],
        "loesung": """public boolean isFree() {
    if (attendees.size() < maxAttendees) {
        return true;
    } else {
        return false;
    }
}"""
    },
    {
        "id": "02-comparable",
        "nr": 2,
        "titel": "Comparable korrekt implementieren",
        "punkte": 3,
        "defizit": "D3",
        "beschreibung": """Implementiere <code>compareTo(Room other)</code> sodass Räume nach Anzahl Teilnehmer
        absteigend sortiert werden.
        <ul>
          <li>Mehr Teilnehmer → kleinerer compareTo-Wert (-1)</li>
          <li>Weniger Teilnehmer → größerer Wert (1)</li>
          <li>Gleich → 0</li>
        </ul>""",
        "starter": """import java.util.ArrayList;

public class Room implements Comparable<Room> {
    public ArrayList<String> attendees = new ArrayList<>();

    @Override
    public int compareTo(Room other) {
        // dein Code
    }
}""",
        "checks": [
            ("Methodensignatur compareTo(Room)", r"int\s+compareTo\s*\(\s*Room\s+\w+\s*\)", 0.5),
            ("attendees.size() verwenden", r"attendees\.size\s*\(\s*\)", 0.5),
            ("Zugriff auf other.attendees", r"other\.attendees", 0.5),
            ("return -1 (mehr Teilnehmer)", r"return\s+-1", 0.5),
            ("return 1 (weniger Teilnehmer)", r"return\s+1", 0.5),
            ("return 0 (gleich)", r"return\s+0", 0.5),
        ],
        "loesung": """@Override
public int compareTo(Room other) {
    if (this.attendees.size() > other.attendees.size())      return -1;
    else if (this.attendees.size() < other.attendees.size()) return 1;
    else                                                      return 0;
}"""
    },
    {
        "id": "03-instanceof",
        "nr": 3,
        "titel": "instanceof & Casting",
        "punkte": 2.5,
        "defizit": "D4",
        "beschreibung": """In <code>LectureHall.enter(Attendee a)</code> sollst du prüfen, ob <code>a</code> ein
        <code>Professional</code> ist. Wenn ja, weise das Feld <code>speaker</code> zu (mit Cast).
        <ul>
          <li><strong>Falsch:</strong> <code>a.Professional</code> – das gibt's nicht.</li>
          <li><strong>Richtig:</strong> <code>a instanceof Professional</code>.</li>
        </ul>""",
        "starter": """public class LectureHall {
    private Professional speaker;

    public void onEnter(Attendee a) {
        // dein Code: wenn a ein Professional ist, speaker zuweisen
    }
}""",
        "checks": [
            ("instanceof Professional", r"a\s+instanceof\s+Professional", 1),
            ("Cast (Professional) a", r"\(\s*Professional\s*\)\s*a", 1),
            ("Zuweisung an speaker", r"speaker\s*=", 0.5),
        ],
        "loesung": """public void onEnter(Attendee a) {
    if (a instanceof Professional) {
        this.speaker = (Professional) a;
    }
}"""
    },
    {
        "id": "04-null-check",
        "nr": 4,
        "titel": "null-Check für Objektreferenzen",
        "punkte": 2,
        "defizit": "D5",
        "beschreibung": """Schreibe <code>isSpeakerPresent()</code>:
        <ul>
          <li>Komplexe Datentypen (z.B. <code>Professional</code>) haben Default <code>null</code>.</li>
          <li>Wenn <code>speaker == null</code> → kein Speaker da → <code>return false</code>.</li>
          <li>Sonst <code>return true</code>.</li>
        </ul>""",
        "starter": """public class LectureHall {
    private Professional speaker;

    public boolean isSpeakerPresent() {
        // dein Code
    }
}""",
        "checks": [
            ("Vergleich speaker == null", r"speaker\s*==\s*null", 1),
            ("return false bei null", r"return\s+false", 0.5),
            ("return true sonst", r"return\s+true", 0.5),
        ],
        "loesung": """public boolean isSpeakerPresent() {
    if (speaker == null) {
        return false;
    } else {
        return true;
    }
}"""
    },
    {
        "id": "05-konstruktor-this",
        "nr": 5,
        "titel": "Konstruktor-Verkettung mit this(...)",
        "punkte": 3,
        "defizit": "D6",
        "beschreibung": """Schreibe zwei überladene Konstruktoren für <code>ConferenceCenter</code>.
        <ul>
          <li><code>ConferenceCenter(String name)</code> ruft <code>this(name, 4)</code> auf.</li>
          <li><code>ConferenceCenter(String name, int numberOfFloors)</code> setzt beide Felder
              und initialisiert <code>rooms = new ArrayList&lt;&gt;()</code>.</li>
        </ul>
        <strong>Wichtig:</strong> der Default-Konstruktor erfindet keinen Parameter, sondern delegiert!""",
        "starter": """import java.util.ArrayList;

public class ConferenceCenter {
    public final String name;
    public final int numberOfFloors;
    public final ArrayList<Room> rooms;

    // Konstruktor 1: nur name
    public ConferenceCenter(String name) {
        // dein Code
    }

    // Konstruktor 2: name + numberOfFloors
    public ConferenceCenter(String name, int numberOfFloors) {
        // dein Code
    }
}""",
        "checks": [
            ("this(name, 4) Verkettung", r"this\s*\(\s*\w+\s*,\s*4\s*\)", 1.5),
            ("this.name = name", r"this\.name\s*=\s*\w+", 0.5),
            ("this.numberOfFloors = numberOfFloors", r"this\.numberOfFloors\s*=\s*numberOfFloors", 0.5),
            ("rooms = new ArrayList<>()", r"rooms\s*=\s*new\s+ArrayList", 0.5),
        ],
        "loesung": """public ConferenceCenter(String name) {
    this(name, 4);
}

public ConferenceCenter(String name, int numberOfFloors) {
    this.name = name;
    this.numberOfFloors = numberOfFloors;
    this.rooms = new ArrayList<>();
}"""
    },
    {
        "id": "06-static-vs-instance",
        "nr": 6,
        "titel": "static vs. Instanz",
        "punkte": 2.5,
        "defizit": "D7",
        "beschreibung": """Drei Mini-Methoden, alle in <code>class Room</code>:
        <ul>
          <li><code>add(Attendee a)</code>: nutzt <code>this.attendees.add(...)</code>.</li>
          <li><code>countAll()</code>: nutzt das <em>statische</em> Feld <code>ROOMS.size()</code>.</li>
          <li><code>currentSize()</code>: gibt <code>this.attendees.size()</code> zurück.</li>
        </ul>
        Achtung: <code>Room.attendees.add(...)</code> wäre statisch und ist falsch!""",
        "starter": """import java.util.ArrayList;

public class Room {
    private static final ArrayList<Room> ROOMS = new ArrayList<>();
    protected ArrayList<Attendee> attendees = new ArrayList<>();

    public void add(Attendee a) {
        // dein Code
    }

    public static int countAll() {
        // dein Code
    }

    public int currentSize() {
        // dein Code
    }
}""",
        "checks": [
            ("this.attendees.add(a)", r"this\.attendees\.add\s*\(", 0.75),
            ("KEIN Room.attendees.add", r"^(?!.*Room\.attendees\.add).*$", 0.5),
            ("ROOMS.size() in countAll", r"ROOMS\.size\s*\(\s*\)", 0.75),
            ("this.attendees.size() in currentSize", r"this\.attendees\.size\s*\(\s*\)|attendees\.size\s*\(\s*\)", 0.5),
        ],
        "loesung": """public void add(Attendee a) {
    this.attendees.add(a);
}

public static int countAll() {
    return ROOMS.size();
}

public int currentSize() {
    return this.attendees.size();
}"""
    },
    {
        "id": "07-exception-message",
        "nr": 7,
        "titel": "Exception mit Message + this",
        "punkte": 2,
        "defizit": "D8",
        "beschreibung": """Wirf in <code>enter(Attendee a)</code> eine <code>NotAllowedException</code>
        mit <strong>String-Nachricht</strong> und <strong><code>this</code></strong> als zweites Argument.
        <ul>
          <li><strong>Falsch:</strong> <code>throw new NotAllowedException(getMessage())</code></li>
          <li><strong>Richtig:</strong> <code>throw new NotAllowedException("Raum ist voll", this)</code></li>
        </ul>""",
        "starter": """public class Room {
    public void enter(Attendee a) throws NotAllowedException {
        // dein Code: wirf eine Exception mit Message und this
    }
}""",
        "checks": [
            ("throw new NotAllowedException", r"throw\s+new\s+NotAllowedException", 0.75),
            ("Mit String-Nachricht in Anführungszeichen", r"new\s+NotAllowedException\s*\(\s*\"[^\"]+\"", 0.5),
            ("Zweites Argument: this", r"new\s+NotAllowedException\s*\([^)]*\"[^\"]+\"\s*,\s*this", 0.75),
        ],
        "loesung": """public void enter(Attendee a) throws NotAllowedException {
    throw new NotAllowedException("Raum ist voll", this);
}"""
    },
    {
        "id": "08-super-enter",
        "nr": 8,
        "titel": "super.enter() in Subklassen",
        "punkte": 3,
        "defizit": "D9",
        "beschreibung": """Implementiere <code>MeetingRoom.enter(Attendee a)</code>:
        <ul>
          <li>Wenn das Ticket VIP ist <strong>oder</strong> sein Name "ALLACCESS" ist,
            rufe <code>super.enter(a)</code> auf.</li>
          <li>Sonst wirf eine NotAllowedException.</li>
          <li>String-Vergleich mit <code>"ALLACCESS".equals(...)</code> – nicht mit <code>==</code>!</li>
        </ul>""",
        "starter": """public class MeetingRoom extends Room {

    @Override
    public void enter(Attendee a) throws NotAllowedException {
        // dein Code
    }
}""",
        "checks": [
            ("getTicket().isVip()", r"getTicket\s*\(\s*\)\s*\.\s*isVip\s*\(\s*\)", 0.75),
            ('"ALLACCESS".equals(...)', r"\"ALLACCESS\"\.equals\s*\(", 1),
            ("KEIN == zum String-Vergleich", r"^(?!.*==\s*\"ALLACCESS\")(?!.*\"ALLACCESS\"\s*==).*$", 0.5),
            ("super.enter(a) Aufruf", r"super\.enter\s*\(", 0.75),
        ],
        "loesung": """@Override
public void enter(Attendee a) throws NotAllowedException {
    Ticket t = a.getTicket();
    if (t.isVip() || "ALLACCESS".equals(t.getName())) {
        super.enter(a);
    } else {
        throw new NotAllowedException("Ticket ungültig", this);
    }
}"""
    },
]

NAV_HTML = """<header class="dhbw-header">
  <div class="dhbw-logo">DHBW · Helft Alina</div>
  <nav class="dhbw-nav">
    <a href="../index.html">Startseite</a>
    <a href="../dashboard.html">Dashboard</a>
    <a href="../kurse.html">Meine Kurse</a>
  </nav>
</header>"""

SIDEBAR = """<aside class="sidebar">
  <h3>Allgemeines</h3>
  <ul>
    <li><a href="../index.html">Übersicht</a></li>
    <li><a href="../defizite.html">Defizite</a></li>
    <li><a href="../klausuren/24-04-2026.html">Klausur 24.04.2026</a></li>
    <li><a href="../klausuren/probe-zoo.html">Probeklausur Zoo</a></li>
    <li><a href="../klausuren/probe-library.html">Probeklausur Library</a></li>
    <li><a href="index.html" class="active">Übungen</a></li>
  </ul>
</aside>"""

def page_exercise(ex, prev_id, next_id):
    checks_js = ",\n  ".join(
        f'{{ label: {json.dumps(label)}, regex: {regex_to_js(rx)}, points: {pts} }}'
        for (label, rx, pts) in ex["checks"]
    )
    starter_escaped = ex["starter"].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    loesung_escaped = ex["loesung"].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    nav_links = ""
    if prev_id:
        nav_links += f'<a href="{prev_id}.html">← Vorherige</a> '
    nav_links += '<a href="index.html">Übersicht</a>'
    if next_id:
        nav_links += f' <a href="{next_id}.html">Nächste →</a>'
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Übung {ex['nr']:02d} – {ex['titel']}</title>
<link rel="stylesheet" href="../assets/css/catppuccin.css">
</head>
<body>

{NAV_HTML}

<div class="layout">
  {SIDEBAR}

  <main>
    <p style="color:var(--overlay1); font-size:0.85rem;">Übung {ex['nr']:02d} · Defizit {ex['defizit']}</p>
    <h1>{ex['titel']}</h1>

    <div class="frage-box">
      <div class="frage-meta">Aufgabe · <span class="points-pill">{ex['punkte']} P</span></div>
      <div class="frage-titel">Implementiere wie beschrieben</div>
      {ex['beschreibung']}
    </div>

    <textarea id="ta" class="code-input">{starter_escaped}</textarea>
    <p>
      <button id="btn">Prüfen</button>
      <button class="secondary" id="reset">Reset</button>
      <button class="secondary" id="show">Lösung zeigen</button>
    </p>
    <div id="fb" class="feedback"></div>

    <div id="loesung" style="display:none; margin-top:1.5rem;">
      <h3>Soll-Lösung</h3>
      <pre><code>{loesung_escaped}</code></pre>
    </div>

    <p style="margin-top:2rem;">{nav_links}</p>
  </main>

  <aside class="test-nav">
    <h3>Übungen</h3>
    <ul>
      {''.join(f'<li><a href="{e["id"]}.html"' + (' class="active"' if e['id']==ex['id'] else '') + f'>{e["nr"]:02d} · {e["titel"]}</a></li>' for e in EXERCISES)}
    </ul>
  </aside>
</div>

<script src="../assets/js/check.js"></script>
<script>
const CHECKS = [
  {checks_js}
];

document.getElementById('btn').addEventListener('click', () => {{
  const ta = document.getElementById('ta');
  const fb = document.getElementById('fb');
  const code = ta.value;
  const norm = code.replace(/\\/\\/.*$/gm,'').replace(/\\/\\*[\\s\\S]*?\\*\\//g,'').replace(/\\s+/g,' ').trim();
  let earned = 0, total = 0, html = '';
  for (const c of CHECKS) {{
    total += c.points;
    const ok = c.regex.test(norm);
    if (ok) earned += c.points;
    html += (ok ? '✅' : '❌') + '  ' + c.label + ' <span class="points-pill">' + c.points + '</span>\\n';
  }}
  const pct = total ? earned / total : 0;
  fb.className = 'feedback ' + (pct >= 0.9 ? 'ok' : pct >= 0.5 ? 'warn' : 'fail');
  fb.innerHTML = '<div><strong>Punkte: ' + earned.toFixed(2) + ' / ' + total.toFixed(2) + '</strong></div>\\n' + html;
}});
document.getElementById('reset').addEventListener('click', () => {{
  const ta = document.getElementById('ta');
  ta.value = ta.defaultValue;
  document.getElementById('fb').textContent = '';
  document.getElementById('fb').className = 'feedback';
}});
document.getElementById('show').addEventListener('click', () => {{
  const l = document.getElementById('loesung');
  l.style.display = (l.style.display === 'none' ? 'block' : 'none');
}});
</script>

<footer>Helft Alina · Catppuccin Mocha</footer>
</body>
</html>
"""

def regex_to_js(py_pattern):
    """Convert a Python regex string to a JS regex literal. We assume no flags differ."""
    # Escape forward slashes
    s = py_pattern.replace("/", "\\/")
    return f"/{s}/"

def page_index():
    items = ""
    for ex in EXERCISES:
        items += f"""<div class="frage-box">
          <div class="frage-meta">Übung {ex['nr']:02d} · Defizit {ex['defizit']} · <span class="points-pill">{ex['punkte']} P</span></div>
          <div class="frage-titel"><a href="{ex['id']}.html">{ex['titel']}</a></div>
        </div>"""
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Übungen – Helft Alina</title>
<link rel="stylesheet" href="../assets/css/catppuccin.css">
</head>
<body>
{NAV_HTML}
<div class="layout">
  {SIDEBAR}
  <main>
    <h1>Defizit-Übungen</h1>
    <p>Pro Defizit eine kurze Übung mit Live-Checker. Reihenfolge ist die empfohlene Lernroute.</p>
    {items}
  </main>
  <aside class="test-nav"><h3>Übungen</h3>
    <ul>
      {''.join(f'<li><a href="{e["id"]}.html">{e["nr"]:02d} · {e["titel"]}</a></li>' for e in EXERCISES)}
    </ul>
  </aside>
</div>
<footer>Helft Alina · Catppuccin Mocha</footer>
</body>
</html>
"""

def main():
    out = os.path.join(BASE, "aufgaben")
    os.makedirs(out, exist_ok=True)
    for i, ex in enumerate(EXERCISES):
        prev_id = EXERCISES[i-1]["id"] if i > 0 else None
        next_id = EXERCISES[i+1]["id"] if i < len(EXERCISES) - 1 else None
        path = os.path.join(out, ex["id"] + ".html")
        with open(path, "w") as f:
            f.write(page_exercise(ex, prev_id, next_id))
        print("wrote", path)
    idx = os.path.join(out, "index.html")
    with open(idx, "w") as f:
        f.write(page_index())
    print("wrote", idx)

if __name__ == "__main__":
    main()
