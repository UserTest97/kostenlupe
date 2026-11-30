#!/usr/bin/env python3
"""
Fable-Redesign für Kostenlupe – läuft direkt über die Claude API (Messages API),
nicht über Claude Code. Abgerechnet wird damit über das API-Guthaben deiner Console-Organisation.

Einmalig installieren:
    pip install anthropic playwright
    python -m playwright install chromium      (optional, für Screenshots)

Starten (im Projektordner, ANTHROPIC_API_KEY muss gesetzt sein):
    python fable_redesign.py

Optionen:
    --max-turns 30          maximale Arbeitsschritte (Standard 30)
    --max-input 2500000     Abbruch, wenn so viele Input-Tokens verbraucht sind
    --no-screenshots        ohne Browser-Screenshots (billiger, aber Fable sieht die Seite nicht)
    --model claude-fable-5-2
"""
import argparse, base64, functools, http.server, json, os, shutil, socketserver, subprocess, sys, threading, time

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
PORT = 8765
WRITABLE = ("src/", "pages.py", "build.py")          # nur hier darf Fable schreiben
READABLE_EXT = (".py", ".css", ".js", ".md", ".html", ".txt", ".xml", ".svg", ".yml")

# ---------------------------------------------------------------- Werkzeuge
def safe_path(rel):
    p = os.path.normpath(os.path.join(ROOT, rel))
    if not p.startswith(ROOT):
        raise ValueError("Pfad außerhalb des Projekts")
    return p

def t_list_files(path="."):
    base = safe_path(path)
    out = []
    for dp, dn, fn in os.walk(base):
        dn[:] = [d for d in dn if d not in (".git", "node_modules", "_backup", "__pycache__", "dist")]
        for f in fn:
            fp = os.path.join(dp, f)
            out.append(f"{os.path.relpath(fp, ROOT).replace(os.sep, '/')}  ({os.path.getsize(fp)} B)")
    return "\n".join(sorted(out)) or "(leer)"

def t_read_file(path):
    p = safe_path(path)
    if not p.endswith(READABLE_EXT):
        return "Diese Datei ist binär oder nicht lesbar."
    with open(p, encoding="utf-8") as f:
        return f.read()

def t_write_file(path, content):
    rel = path.replace("\\", "/").lstrip("./")
    if not rel.startswith(WRITABLE):
        return f"Abgelehnt: Schreiben nur erlaubt in {WRITABLE}"
    p = safe_path(rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    return f"Gespeichert: {rel} ({len(content)} Zeichen)"

def t_append_file(path, content):
    rel = path.replace("\\", "/").lstrip("./")
    if not rel.startswith(WRITABLE):
        return f"Abgelehnt: Schreiben nur erlaubt in {WRITABLE}"
    p = safe_path(rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "a", encoding="utf-8", newline="\n") as f:
        f.write(content)
    return f"Angehängt an {rel} ({len(content)} Zeichen)"

def t_replace_in_file(path, old, new):
    rel = path.replace("\\", "/").lstrip("./")
    if not rel.startswith(WRITABLE):
        return f"Abgelehnt: Schreiben nur erlaubt in {WRITABLE}"
    p = safe_path(rel)
    with open(p, encoding="utf-8") as f:
        s = f.read()
    n = s.count(old)
    if n != 1:
        return f"Fehler: Der alte Text kommt {n}-mal vor (muss genau 1-mal vorkommen)."
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s.replace(old, new))
    return f"Ersetzt in {rel}"

def t_build():
    env = dict(os.environ, PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, "build.py"], cwd=ROOT, capture_output=True, env=env)
    out = (r.stdout or b"") + (r.stderr or b"")
    return out.decode("utf-8", errors="replace").strip()[-3000:] or "ok"

_browser = {}
def t_screenshot(page="/", width=1280, height=900, run_example=False, scroll_to=None):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return "Playwright ist nicht installiert – Screenshots nicht verfügbar."
    if "pw" not in _browser:
        _browser["pw"] = sync_playwright().start()
        _browser["b"] = _browser["pw"].chromium.launch()
    pg = _browser["b"].new_page(viewport={"width": int(width), "height": int(height)}, locale="de-DE")
    errors = []
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.on("console", lambda m: m.type == "error" and errors.append(m.text))
    try:
        pg.goto(f"http://127.0.0.1:{PORT}{page}", wait_until="networkidle")
        pg.evaluate("try{localStorage.clear()}catch(e){}")
        pg.reload(wait_until="networkidle")
        if run_example:
            pg.click("#example"); pg.click("#run"); pg.wait_for_timeout(900)
        if scroll_to:
            pg.locator(scroll_to).first.scroll_into_view_if_needed()
            pg.evaluate("window.scrollBy(0,-70)")
            pg.wait_for_timeout(300)
        img = pg.screenshot(type="jpeg", quality=70)
        info = f"Screenshot {page} {width}x{height}" + (" mit Beispiel" if run_example else "") + \
               f". Konsolenfehler: {errors or 'keine'}. Waagerechtes Scrollen: " + \
               str(pg.evaluate("document.documentElement.scrollWidth > window.innerWidth"))
        return [{"type": "text", "text": info},
                {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg",
                                             "data": base64.b64encode(img).decode()}}]
    except Exception as e:
        return f"Screenshot fehlgeschlagen: {e}"
    finally:
        pg.close()

TOOLS = [
    {"name": "list_files", "description": "Listet die Dateien im Projekt (ohne dist/).",
     "input_schema": {"type": "object", "properties": {"path": {"type": "string"}}}},
    {"name": "read_file", "description": "Liest eine Textdatei des Projekts.",
     "input_schema": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]}},
    {"name": "write_file", "description": "Überschreibt eine Datei komplett (nur src/, pages.py, build.py). Für kleine Änderungen replace_in_file nutzen.",
     "input_schema": {"type": "object", "properties": {"path": {"type": "string"}, "content": {"type": "string"}}, "required": ["path", "content"]}},
    {"name": "append_file", "description": "Hängt Text ans Ende einer Datei an. Große Dateien so in Teilen schreiben: erst write_file mit dem ersten Teil, dann append_file.",
     "input_schema": {"type": "object", "properties": {"path": {"type": "string"}, "content": {"type": "string"}}, "required": ["path", "content"]}},
    {"name": "replace_in_file", "description": "Ersetzt einen Textabschnitt, der genau einmal vorkommt. Spart Tokens gegenüber write_file.",
     "input_schema": {"type": "object", "properties": {"path": {"type": "string"}, "old": {"type": "string"}, "new": {"type": "string"}}, "required": ["path", "old", "new"]}},
    {"name": "build", "description": "Führt build.py aus und baut dist/ neu. Nach jeder Änderung vor Screenshots aufrufen.",
     "input_schema": {"type": "object", "properties": {}}},
    {"name": "screenshot", "description": "Screenshot der gebauten Seite (Viewport, kein Full-Page). page z. B. '/' oder '/heizkosten-kuerzen/'. run_example=true lädt die Beispieldaten und startet die Prüfung. scroll_to ist ein CSS-Selektor, z. B. '#ergebnis', '#pruefen', '.section', 'footer'. Meldet auch Konsolenfehler und waagerechtes Scrollen.",
     "input_schema": {"type": "object", "properties": {"page": {"type": "string"}, "width": {"type": "integer"}, "height": {"type": "integer"},
                                                         "run_example": {"type": "boolean"}, "scroll_to": {"type": "string"}}}},
]
IMPL = {"list_files": t_list_files, "read_file": t_read_file, "write_file": t_write_file, "append_file": t_append_file,
        "replace_in_file": t_replace_in_file, "build": t_build, "screenshot": t_screenshot}

SYSTEM = """Du bist ein erstklassiger Web-Designer und Frontend-Entwickler. Du arbeitest über Werkzeuge an einem Projektordner.
Wichtig: Jede deiner Antworten darf höchstens ca. 12.000 Tokens lang sein. Schreib große Dateien deshalb in Teilen (write_file mit dem ersten Teil, dann append_file), maximal ca. 300 Zeilen pro Werkzeugaufruf, und pro Antwort nur ein oder zwei große Schreibvorgänge.
Arbeite sparsam mit Tokens: Lies jede Datei nur einmal, nutze replace_in_file für kleine Änderungen, write_file nur für große Umbauten (z. B. style.css neu).
Screenshots sind teuer: mach gezielte Screenshots, nicht von jeder Kleinigkeit.
Wenn du fertig bist, antworte ohne Werkzeugaufruf mit einer kurzen deutschen Zusammenfassung: was geändert wurde, welche Dateien, was noch schwach ist."""

TASK_EXTRA = """
Technische Hinweise für diese Sitzung:
- Du hast keine Kommandozeile. Werkzeuge: list_files, read_file, write_file, replace_in_file, build, screenshot.
- Schriften (alle OFL, selbst gehostet) liegen in src/assets/fonts/ – mit list_files ansehen. Nur per @font-face einbinden (font-display: swap), Preload in build.py nur für die tatsächlich genutzten. npm wird nicht gebraucht.
- Dateien unter src/assets/ werden beim Build nach /assets/ kopiert und sind dann per screenshot erreichbar (z. B. src/assets/concepts/a.html → page "/assets/concepts/a.html").
- Die gebaute Seite wird lokal ausgeliefert; screenshot() nutzt das automatisch. Nach Änderungen erst build(), dann screenshot().
- Vorher wurde ein Backup im Ordner _backup angelegt.
"""

# ---------------------------------------------------------------- Hilfen
def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a, **k): pass
    handler = functools.partial(Quiet, directory=DIST)
    global PORT
    try:
        httpd = socketserver.ThreadingTCPServer(("127.0.0.1", PORT), handler)
    except OSError:                       # Port belegt -> freien Port nehmen
        httpd = socketserver.ThreadingTCPServer(("127.0.0.1", 0), handler)
        PORT = httpd.server_address[1]
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd

def backup():
    dst = os.path.join(ROOT, "_backup", time.strftime("%Y%m%d-%H%M%S"))
    os.makedirs(dst)
    for item in ("src", "pages.py", "build.py"):
        s = os.path.join(ROOT, item)
        (shutil.copytree if os.path.isdir(s) else shutil.copy2)(s, os.path.join(dst, item))
    return dst

def prune_images(messages, keep=3):
    """Behält nur die letzten Screenshots im Verlauf, ältere werden durch einen Hinweis ersetzt (spart Tokens)."""
    seen = 0
    for m in reversed(messages):
        if m["role"] != "user" or not isinstance(m["content"], list):
            continue
        for b in m["content"]:
            if isinstance(b, dict) and b.get("type") == "tool_result" and isinstance(b.get("content"), list):
                if any(c.get("type") == "image" for c in b["content"]):
                    seen += 1
                    if seen > keep:
                        b["content"] = [c for c in b["content"] if c.get("type") != "image"] + \
                                       [{"type": "text", "text": "(älterer Screenshot entfernt)"}]

def set_cache_breakpoint(messages):
    """Markiert die jeweils letzte Nachricht für Prompt-Caching (spart beim erneuten Senden des Verlaufs)."""
    for m in messages:
        if isinstance(m["content"], list):
            for b in m["content"]:
                if isinstance(b, dict):
                    b.pop("cache_control", None)
    last = messages[-1]["content"]
    if isinstance(last, list) and last and isinstance(last[-1], dict):
        last[-1]["cache_control"] = {"type": "ephemeral"}

# ---------------------------------------------------------------- Hauptschleife
def main():
    try: sys.stdout.reconfigure(errors="replace")
    except Exception: pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="claude-fable-5-2")
    ap.add_argument("--max-turns", type=int, default=30)
    ap.add_argument("--max-input", type=int, default=2_500_000)
    ap.add_argument("--no-screenshots", action="store_true")
    ap.add_argument("--task", default="FABLE-AUFTRAG.md", help="Auftragsdatei")
    a = ap.parse_args()

    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY ist in diesem Fenster nicht gesetzt.")
    try:
        import anthropic
    except ImportError:
        sys.exit("Bitte zuerst: pip install anthropic playwright")

    tools = [t for t in TOOLS if not (a.no_screenshots and t["name"] == "screenshot")]
    tools[-1] = dict(tools[-1], cache_control={"type": "ephemeral"})
    print("Backup:", backup())
    print(t_build())
    httpd = serve()

    task = open(os.path.join(ROOT, a.task), encoding="utf-8").read() + TASK_EXTRA
    messages = [{"role": "user", "content": [{"type": "text", "text": task}]}]
    client = anthropic.Anthropic()
    used = {"input": 0, "cache_write": 0, "cache_read": 0, "output": 0}
    log = open(os.path.join(ROOT, "fable_log.txt"), "a", encoding="utf-8")

    try:
        for turn in range(1, a.max_turns + 1):
            set_cache_breakpoint(messages)
            with client.messages.stream(model=a.model, max_tokens=32000, system=SYSTEM, tools=tools, messages=messages) as st:
                resp = st.get_final_message()
            u = resp.usage
            used["input"] += u.input_tokens or 0
            used["cache_write"] += getattr(u, "cache_creation_input_tokens", 0) or 0
            used["cache_read"] += getattr(u, "cache_read_input_tokens", 0) or 0
            used["output"] += u.output_tokens or 0
            total_in = used["input"] + used["cache_write"] + used["cache_read"]
            print(f"\n[Schritt {turn}] Tokens bisher – Input {used['input']:,} · Cache geschrieben {used['cache_write']:,} · "
                  f"Cache gelesen {used['cache_read']:,} · Output {used['output']:,}")

            if resp.stop_reason == "max_tokens":
                # abgeschnittene Antwort: unvollständige Werkzeugaufrufe verwerfen und Fable bitten, kleiner zu arbeiten
                kept = [b.model_dump(exclude_none=True) for b in resp.content if b.type == "text"]
                if not kept:
                    kept = [{"type": "text", "text": "(Antwort abgeschnitten)"}]
                messages.append({"role": "assistant", "content": kept})
                messages.append({"role": "user", "content": [{"type": "text", "text":
                    "Deine letzte Antwort war zu lang und wurde abgeschnitten, der Werkzeugaufruf wurde NICHT ausgeführt. "
                    "Schreib große Dateien in kleineren Teilen (write_file für den ersten Teil, dann append_file), höchstens ca. 300 Zeilen pro Aufruf."}]})
                print("  (Antwort war zu lang – Fable wird gebeten, in Teilen zu schreiben)")
                continue
            messages.append({"role": "assistant", "content": [b.model_dump(exclude_none=True) for b in resp.content]})
            results = []
            for b in resp.content:
                if b.type == "text" and b.text.strip():
                    print("Fable:", b.text.strip()[:1500]); log.write(f"\n[{turn}] {b.text}\n")
                if b.type == "tool_use":
                    arg = json.dumps(b.input, ensure_ascii=False)
                    print(f"  → {b.name} {arg[:140]}")
                    log.write(f"  → {b.name} {arg[:500]}\n")
                    try:
                        out = IMPL[b.name](**b.input)
                    except Exception as e:
                        out = f"Fehler: {e}"
                    results.append({"type": "tool_result", "tool_use_id": b.id,
                                    "content": out if isinstance(out, list) else str(out)})
            if resp.stop_reason != "tool_use":
                print(f"\nFertig (Grund: {resp.stop_reason}).")
                break
            messages.append({"role": "user", "content": results})
            if total_in > a.max_input:
                print(f"\nAbbruch: Input-Limit {a.max_input:,} erreicht. Bisherige Änderungen sind gespeichert.")
                break
        else:
            print(f"\nAbbruch: {a.max_turns} Schritte erreicht. Bisherige Änderungen sind gespeichert.")
    except KeyboardInterrupt:
        print("\nVon dir abgebrochen. Bisherige Änderungen sind gespeichert.")
    finally:
        print("Verbrauch gesamt:", used)
        print("Kosten siehst du in der Console unter Cost. Rückgängig: Inhalt aus _backup zurückkopieren.")
        log.close(); httpd.shutdown()
        if "b" in _browser:
            _browser["b"].close(); _browser["pw"].stop()
        print(t_build())

if __name__ == "__main__":
    main()
