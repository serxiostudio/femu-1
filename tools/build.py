#!/usr/bin/env python3
"""Builds the website: index.html, legal.html, es/index.html, es/legal.html and sitemap.xml.

    python3 tools/build.py

For a new version of the app, edit tools/release.json first:
  version, sha256   of the APK in the release (file FeMu-1-<version>.apk, tag v<version>)
  scan              null until that same APK has a VirusTotal report, then
                    {"flagged": 0, "engines": 66, "date": "2027-01-02"}, as the report says.
                    While it is null, the page says nothing about antivirus results.
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
R = json.loads((ROOT / "tools/release.json").read_text("utf-8"))
SITE = "https://serxiostudio.github.io/femu-1/"
REPO = "https://github.com/serxiostudio/femu-1"
KOFI = "https://ko-fi.com/serxio"
APK = f"FeMu-1-{R['version']}.apk"
APK_URL = f"{REPO}/releases/download/v{R['version']}/{APK}"
VT = "https://www.virustotal.com/gui/file/" + R["sha256"]
TETHER = "https://thefirmwarehub.com/firmware/tether/"
TETHER_GUIDE = "https://github.com/utopick/fm1-pocket/blob/HEAD/pocket/firmware/MANUAL.md"

DOWN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12m0 0l-5-5m5 5l5-5M5 21h14"/></svg>'
CUP = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 6h14v7a5 5 0 0 1-5 5H8a5 5 0 0 1-5-5V6zm14 2h1.5a2.5 2.5 0 0 1 0 5H17v-2h1.5a.5.5 0 0 0 0-1H17V8zM4 20h12v1.5H4z"/></svg>'
SHIELD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 3v6c0 4.5-3.4 8.2-8 9-4.6-.8-8-4.5-8-9V6l8-3z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></svg>'

EN = dict(
    lang="en", title="FeMu-1: the FM-1 synthesizer, emulated on Android",
    desc="Free Android app that emulates the M-VAVE FM-1 synthesizer. It runs the FM-1's own firmware packages unmodified, with its panel, sound and MIDI.",
    nav=[("features", "Features"), ("screens", "Screens"), ("install", "Install"), ("faq", "FAQ")],
    h1="An FM‑1 inside your Android phone",
    lead="FeMu-1 emulates the M‑VAVE FM‑1 synthesizer. It runs the firmwares made for it, unmodified, and you switch from one to another in a few taps.",
    download="Download APK", coffee="Buy me a coffee",
    fine="Free, no ads. Android 8.0 or later, 64-bit phone. Version",
    clean="Scanned on VirusTotal: no antivirus flags it", scan="Scanned on VirusTotal: {f} of {n} antivirus engines flag it",
    alt_panel="FeMu-1's panel: knobs, buttons, screen and keys, with the Felucca firmware running",
    fh="The whole synth, not just its sound",
    features=[
        ("Hundreds of firmwares", "Browse and search the community's firmwares and download them in the app, or open a <code>.fwsc</code> file of your own. Each one keeps its own patches and settings."),
        ("The full panel", "All the knobs, buttons and keys, held sideways or upright. A double tap makes the FM-1's screen fill the phone's."),
        ("MIDI in and out", "Works with USB MIDI devices and with other music apps on the phone. MIDI learn assigns your controller to any control."),
        ("A real FM-1 as the panel", f'With the <a href="{TETHER}">Tether</a> firmware on it, its knobs, buttons and keys work the app, and it shows the app\'s screen and lights. New, and so far tested only against an emulated unit.'),
        ("Plays in the background", "The sound goes on behind other apps and with the screen off. The audio buffer adapts by itself, or you can set it. Two of the phone's cores share the heavy presets."),
        ("Your presets", "Send <code>.syx</code> and <code>.mid</code> files to the firmware, or open its author's web editor if it has one. Export all its sounds and settings to one file, as a backup."),
    ],
    sh="One panel, many instruments", sp="The app with Felucca, one of the community's firmwares.",
    c1="The list of firmwares to download", c2="Felucca's sequencer, playing", c3="The FM-1's screen at full size", c4="The panel, held upright",
    ih="Install it in a few minutes",
    steps=[f"On the phone, download <code>{APK}</code>.",
           "Open it. Android asks you to allow your browser to install apps. Google Play Protect may also warn you, because the app does not come from Google Play.",
           "Open FeMu-1, tap <strong>Firmwares</strong>, then <strong>Download</strong>, and pick one.",
           "Play. The first time a firmware runs, the app spends some seconds preparing its code."],
    get="Get it", version="Version", price="Price", free="Free", scan_l="Virus scan", clean_s="Clean ↗", scan_s="{f} of {n} flag it ↗",
    releases="All versions and changes",
    support="Support FeMu-1", support_p="FeMu-1 is free. If you enjoy it, a coffee helps to keep it going.",
    issues="Report a bug or suggest a feature", fqh="Questions",
    faq=[
        ("Does it include any firmware?", "No. You download them in the app from the sites that publish them, or open a file of your own. Each one belongs to its author and has its own licence."),
        ("The sound breaks up on my phone", "The app emulates the FM-1's whole processor, so the heaviest firmwares can be too much for a modest phone. The app shows how much CPU is in use. In Settings, try a longer audio buffer or a slower clock, and leave Processor cores on Two. A lighter firmware also helps."),
        ("Do my FM-1's knobs move the ones in the app?", f'With the <a href="{TETHER}">Tether</a> firmware on the FM-1, yes. Most other firmwares send the notes of the keys by USB, but not the knobs. Tether replaces the firmware on your FM-1, so make a backup first, as <a href="{TETHER_GUIDE}#installing-it">its guide</a> explains.'),
        ("Will I lose my patches when I update?", "No. New versions install over the old one and keep them. Uninstalling the app deletes them, so export them first under <strong>Presets</strong> if you want to keep them."),
        ("Does it collect any data?", "No. It has no accounts, ads or analytics, and it connects to the internet only to list and download firmwares. A firmware's editor is its author's page, and opens in your browser."),
        ("Is it on Google Play?", "Not yet. For now, download it only from this page."),
        ("How can I check the download?", f"The SHA-256 of <code>{APK}</code> is <code>{R['sha256']}</code>. The one of its signing certificate is <code>{R['cert']}</code>."),
    ],
    note="FeMu-1 is an independent project. It is not made, endorsed or supported by M-VAVE or by the authors of the firmwares.",
    licence="Licence", privacy="Privacy", oss="Open source notices", thanks="Thanks", legal_t="Licence and privacy", home="Home",
)

ES = dict(
    lang="es", title="FeMu-1: el sintetizador FM-1, emulado en Android",
    desc="App gratuita para Android que emula el sintetizador M-VAVE FM-1. Ejecuta los firmwares del FM-1 sin modificarlos, con su panel, su sonido y su MIDI.",
    nav=[("features", "Funciones"), ("screens", "Pantallas"), ("install", "Instalar"), ("faq", "Preguntas")],
    h1="Un FM‑1 dentro de tu móvil Android",
    lead="FeMu-1 emula el sintetizador M‑VAVE FM‑1. Ejecuta sin modificarlos los firmwares hechos para él, y cambias de uno a otro con unos toques.",
    download="Descargar APK", coffee="Invítame a un café",
    fine="Gratis y sin anuncios. Android 8.0 o posterior, móvil de 64 bits. Versión",
    clean="Analizada en VirusTotal: ningún antivirus la marca", scan="Analizada en VirusTotal: {f} de {n} antivirus la marcan",
    alt_panel="Panel de FeMu-1: knobs, botones, pantalla y teclas, con el firmware Felucca en marcha",
    fh="El sinte entero, no solo su sonido",
    features=[
        ("Cientos de firmwares", "Explora y busca los firmwares de la comunidad y descárgalos en la app, o abre un archivo <code>.fwsc</code> tuyo. Cada uno guarda sus propios patches y ajustes."),
        ("El panel completo", "Todos los knobs, botones y teclas, con el móvil en horizontal o en vertical. Con un doble toque, la pantalla del FM-1 llena la del móvil."),
        ("Entrada y salida MIDI", "Funciona con dispositivos MIDI por USB y con otras apps de música del móvil. Con MIDI learn asignas tu controlador a cualquier control."),
        ("Un FM-1 real como panel", f'Con el firmware <a href="{TETHER}">Tether</a> instalado, sus knobs, botones y teclas manejan la app, y muestra la pantalla y las luces de la app. Es nuevo y, por ahora, solo está probado con un aparato emulado.'),
        ("Suena en segundo plano", "El sonido sigue detrás de otras apps y con la pantalla apagada. El búfer de audio se adapta solo, o lo ajustas tú. Dos núcleos del móvil se reparten los presets más pesados."),
        ("Tus presets", "Envía archivos <code>.syx</code> y <code>.mid</code> al firmware, o abre el editor web de su autor, si lo tiene. Exporta todos sus sonidos y ajustes a un archivo, como copia de seguridad."),
    ],
    sh="Un panel, muchos instrumentos", sp="La app con Felucca, uno de los firmwares de la comunidad. Los textos de la app están en inglés.",
    c1="La lista de firmwares para descargar", c2="El secuenciador de Felucca, sonando", c3="La pantalla del FM-1 a tamaño completo", c4="El panel, con el móvil en vertical",
    ih="Instálala en unos minutos",
    steps=[f"En el móvil, descarga <code>{APK}</code>.",
           "Ábrelo. Android te pedirá que permitas a tu navegador instalar apps. Google Play Protect también puede avisarte, porque la app no viene de Google Play.",
           "Abre FeMu-1, toca <strong>Firmwares</strong>, luego <strong>Download</strong>, y elige uno.",
           "Toca. La primera vez que se ejecuta un firmware, la app tarda unos segundos en preparar su código."],
    get="Descargar", version="Versión", price="Precio", free="Gratis", scan_l="Antivirus", clean_s="Limpia ↗", scan_s="{f} de {n} la marcan ↗",
    releases="Todas las versiones y cambios",
    support="Apoya FeMu-1", support_p="FeMu-1 es gratis. Si la disfrutas, un café ayuda a seguir.",
    issues="Informa de un fallo o sugiere una función", fqh="Preguntas",
    faq=[
        ("¿Incluye algún firmware?", "No. Los descargas en la app desde los sitios que los publican, o abres un archivo tuyo. Cada uno es de su autor y tiene su propia licencia."),
        ("El sonido se corta en mi móvil", "La app emula el procesador entero del FM-1, así que los firmwares más pesados pueden ser demasiado para un móvil modesto. La app muestra cuánta CPU se usa. En Settings, prueba un búfer de audio más largo o un reloj más lento, y deja Processor cores en Two. También ayuda un firmware más ligero."),
        ("¿Los knobs de mi FM-1 mueven los de la app?", f'Con el firmware <a href="{TETHER}">Tether</a> en el FM-1, sí. La mayoría de los demás envían por USB las notas de las teclas, pero no los knobs. Tether sustituye al firmware de tu FM-1, así que haz antes una copia de seguridad, como explica <a href="{TETHER_GUIDE}#instalarlo">su guía</a>.'),
        ("¿Pierdo mis patches al actualizar?", "No. Las versiones nuevas se instalan encima y los conservan. Si desinstalas la app se borran, así que antes expórtalos en <strong>Presets</strong> si quieres conservarlos."),
        ("¿Recoge algún dato?", "No. No tiene cuentas, anuncios ni analíticas, y solo se conecta a internet para mostrar y descargar firmwares. El editor de un firmware es la página de su autor y se abre en tu navegador."),
        ("¿Está en Google Play?", "Todavía no. Por ahora, descárgala solo desde esta página."),
        ("¿Cómo compruebo la descarga?", f"El SHA-256 de <code>{APK}</code> es <code>{R['sha256']}</code>. El de su certificado de firma es <code>{R['cert']}</code>."),
    ],
    note="FeMu-1 es un proyecto independiente. No está hecho, respaldado ni mantenido por M-VAVE ni por los autores de los firmwares.",
    licence="Licencia", privacy="Privacidad", oss="Avisos de código abierto", thanks="Agradecimientos", legal_t="Licencia y privacidad", home="Inicio",
)


def page(t, name, title, body, up):
    """One page. `up` is the way to the site's root: "" or "../"."""
    here = lambda l: SITE + ("es/" if l == "es" else "") + ("" if name == "index.html" else name)
    leaf = "" if name == "index.html" else name
    other = ("es/" + leaf) if t is EN else ("../" + leaf)
    if t is EN:
        lang = f'<span aria-current="true">EN</span><a href="{other}" hreflang="es" lang="es" aria-label="Español">ES</a>'
    else:
        lang = f'<a href="{other}" hreflang="en" lang="en" aria-label="English">EN</a><span aria-current="true">ES</span>'
    index = "" if name == "index.html" else "./"
    nav = "".join(f'<a href="{index}#{i}">{x}</a>' for i, x in t["nav"])
    ld = ""
    if name == "index.html":
        ld = '<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "FeMu-1", "url": here(t["lang"]),
            "description": t["desc"], "applicationCategory": "MultimediaApplication", "operatingSystem": "Android 8.0 or later",
            "softwareVersion": R["version"], "downloadUrl": APK_URL, "isAccessibleForFree": True,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
            "screenshot": [SITE + "images/" + i for i in ("panel.png", "firmwares.png", "sequencer.png", "upright.png")],
            "author": {"@type": "Person", "name": "serxiostudio", "url": "https://github.com/serxiostudio"},
        }, ensure_ascii=False) + "</script>\n"
    return f"""<!DOCTYPE html>
<!-- Generated by tools/build.py: edit that file, not this one. -->
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(t['desc'])}">
<link rel="canonical" href="{here(t['lang'])}">
<link rel="alternate" hreflang="en" href="{here('en')}">
<link rel="alternate" hreflang="es" href="{here('es')}">
<link rel="alternate" hreflang="x-default" href="{here('en')}">
<meta property="og:type" content="website">
<meta property="og:url" content="{here(t['lang'])}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(t['desc'])}">
<meta property="og:image" content="{SITE}images/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#18191b">
<link rel="icon" type="image/svg+xml" href="{up}images/icon.svg">
<link rel="stylesheet" href="{up}style.css">
{ld}</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="./"><img src="{up}images/icon.svg" alt="">FeMu-1</a>
  <nav>{nav}</nav>
  <div class="lang">{lang}</div>
</div></header>
{body}
<footer><div class="wrap">
  <p>{t['note']}</p>
  <nav><a href="legal.html#licence">{t['licence']}</a><a href="legal.html#privacy">{t['privacy']}</a><a href="{up}OPEN-SOURCE-NOTICES.txt">{t['oss']}</a><a href="{up}THANKS.txt">{t['thanks']}</a><a href="{REPO}">GitHub</a></nav>
</div></footer>
</body>
</html>
"""


def index(t, up):
    s = R["scan"]
    fill = lambda clean, some: clean if not s["flagged"] else some.format(f=s["flagged"], n=s["engines"])
    scan = f'<a class="scan" href="{VT}">{SHIELD}{fill(t["clean"], t["scan"])}</a>' if s else ""
    row = f'<div><dt>{t["scan_l"]}</dt><dd><a class="scan" href="{VT}">{fill(t["clean_s"], t["scan_s"])}</a></dd></div>' if s else ""
    feats = "\n".join(f"    <div><h3>{a}</h3><p>{b}</p></div>" for a, b in t["features"])
    steps = "\n".join(f"      <li>{x}</li>" for x in t["steps"])
    faq = "\n".join(f"      <details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    return page(t, "index.html", t["title"], f"""<main>
<div class="wrap hero">
  <div>
    <h1>{t['h1']}</h1>
    <p class="lead">{t['lead']}</p>
    <div class="cta">
      <a class="btn get" href="{APK_URL}">{DOWN}{t['download']}</a>
      <a class="btn kofi" href="{KOFI}">{CUP}{t['coffee']}</a>
    </div>
    <p class="fine">{t['fine']} {R['version']}.</p>
    {scan}
  </div>
  <div class="device"><img src="{up}images/panel.png" width="1400" height="674" alt="{t['alt_panel']}"></div>
</div>

<section class="band" id="features"><div class="wrap">
  <h2>{t['fh']}</h2>
  <div class="features">
{feats}
  </div>
</div></section>

<section class="band dark" id="screens"><div class="wrap">
  <h2>{t['sh']}</h2>
  <p class="muted">{t['sp']}</p>
  <div class="screens">
    <figure><img src="{up}images/firmwares.png" width="720" height="1424" loading="lazy" alt=""><figcaption>{t['c1']}</figcaption></figure>
    <figure><img src="{up}images/upright.png" width="720" height="1473" loading="lazy" alt=""><figcaption>{t['c4']}</figcaption></figure>
    <div class="stack">
      <figure><img src="{up}images/sequencer.png" width="1400" height="674" loading="lazy" alt=""><figcaption>{t['c2']}</figcaption></figure>
      <figure><img src="{up}images/screen.png" width="1400" height="646" loading="lazy" alt=""><figcaption>{t['c3']}</figcaption></figure>
    </div>
  </div>
</div></section>

<div class="band"><div class="wrap two">
  <div>
    <section id="install">
      <h2>{t['ih']}</h2>
      <ol class="steps">
{steps}
      </ol>
    </section>
    <section class="faq" id="faq">
      <h2>{t['fqh']}</h2>
{faq}
    </section>
  </div>
  <aside>
    <div class="box">
      <h2>{t['get']}</h2>
      <a class="btn get" href="{APK_URL}">{DOWN}{t['download']}</a>
      <dl class="spec">
        <div><dt>{t['version']}</dt><dd>{R['version']}</dd></div>
        <div><dt>Android</dt><dd>8.0+, 64 bit</dd></div>
        <div><dt>{t['price']}</dt><dd>{t['free']}</dd></div>
        {row}
        <div class="hash"><dt>SHA-256</dt><dd><code>{R['sha256']}</code></dd></div>
      </dl>
      <p class="fine" style="margin:14px 0 0"><a href="{REPO}/releases">{t['releases']}</a></p>
    </div>
    <div class="box">
      <h2>{t['support']}</h2>
      <p class="muted">{t['support_p']}</p>
      <a class="btn kofi" href="{KOFI}">{CUP}Ko-fi</a>
      <p class="fine" style="margin:14px 0 0"><a href="{REPO}/issues">{t['issues']}</a></p>
    </div>
  </aside>
</div></div>
</main>""", up)


def text(path):
    """The app's plain legal texts: a line that is short and has no full stop is a heading, "- " a list item."""
    out, items = [], []
    def flush():
        if items:
            out.append("<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>")
            items.clear()
    lines = [l.strip() for l in path.read_text("utf-8").splitlines() if l.strip()]
    for l in lines[1:]:  # (the first one is the title)
        x = escape(l).replace("https://github.com/serxiostudio", '<a href="https://github.com/serxiostudio">https://github.com/serxiostudio</a>')
        if l.startswith("- "):
            items.append(x[2:])
            continue
        flush()
        out.append(f"<h3>{x}</h3>" if len(l) < 60 and l[-1] not in ".:" else f"<p>{x}</p>")
    flush()
    return "\n".join(out)


def legal(t, up, licence, privacy):
    return page(t, "legal.html", f"FeMu-1: {t['legal_t'].lower()}", f"""<main class="wrap legal">
<h1>{t['legal_t']}</h1>
<section id="licence"><h2>{t['licence']}</h2>
{text(ROOT / licence)}
</section>
<section id="privacy"><h2>{t['privacy']}</h2>
{text(ROOT / privacy)}
</section>
</main>""", up)


(ROOT / "es").mkdir(exist_ok=True)
out = {
    "index.html": index(EN, ""), "legal.html": legal(EN, "", "LICENSE.txt", "PRIVACY.txt"),
    "es/index.html": index(ES, "../"), "es/legal.html": legal(ES, "../", "es/LICENCIA.txt", "es/PRIVACIDAD.txt"),
    "sitemap.xml": '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{SITE}{p}</loc></url>\n" for p in ("", "es/", "legal.html", "es/legal.html")) + "</urlset>\n",
}
for name, content in out.items():
    (ROOT / name).write_text(content, "utf-8")
print("Built", ", ".join(out))
