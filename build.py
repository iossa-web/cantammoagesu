#!/usr/bin/env python3
"""Genera index.html. Solo libreria standard. Uso: python3 build.py"""
import html, pathlib, urllib.parse
ROOT = pathlib.Path(__file__).parent
SITE = "https://www.cantammoagesu.com"

L = dict(
    mail="mailto:cantammoagesu@gmail.com",
    youtube="https://www.youtube.com/cantammoagesu",
    tiktok="https://www.tiktok.com/@cantammoagesu",
    instagram="https://www.instagram.com/cantammoagesu/",
    parrocchia_ig="https://www.instagram.com/parrocchiadimontesanto/",
    maps="https://www.google.com/maps/search/?api=1&query=",
)
TXT = dict(
    title="Cantàmmo a Gesù! Musica Cattolica Napoli",
    desc="Nuje tutte 'nsieme cantàmmo a Gesù!",
    about=dict(
      it="Cantàmmo a Gesù! non è una band in tour: è un progetto di evangelizzazione attraverso la musica, nato dalla pastorale della parrocchia Santa Maria di Montesanto a Napoli, guidata da don Michele Madonna. Dal canto dei giovani sono nati due musical, la natività (presepe vivente) e la passione (Via Crucis vivente), e una discografia indipendente prodotta da Iossa. Chi collabora lo fa da volontario.",
      en="Cantàmmo a Gesù! is not a touring band: it is a project of evangelization through music, born from the pastoral work of the parish of Santa Maria di Montesanto in Naples, led by Don Michele Madonna. The singing of the young people gave rise to two musicals, the Nativity (living crib) and the Passion (living Way of the Cross), and to an independent discography produced by Iossa. Everyone who takes part is a volunteer.",
      es="Cantàmmo a Gesù! no es una banda de gira: es un proyecto de evangelización a través de la música, nacido de la pastoral de la parroquia Santa Maria di Montesanto, en Nápoles, guiada por don Michele Madonna. Del canto de los jóvenes nacieron dos musicales, la Natividad (pesebre viviente) y la Pasión (Vía Crucis viviente), y una discografía independiente producida por Iossa. Todos los que colaboran son voluntarios."),
    contact="CONTATTACI",
    where="DOVE TROVARCI",
    social="SUI SOCIAL",
    email="EMAIL",
    city="DOVE CI TROVI A NAPOLI",
    city_t="Il progetto è nato nella parrocchia di Santa Maria di Montesanto. Oggi i giovani di Cantàmmo a Gesù! operano in più parrocchie.",
    maps="Apri in Maps",
    ig="DAL NOSTRO INSTAGRAM",
)
ICON = dict(
    youtube='<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="7" y="12" width="34" height="24" rx="7" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M20 18.5v11l10-5.5z" fill="currentColor"/></svg>',
    tiktok='<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M26 10v18.5a6 6 0 1 1-6-6M26 10c.8 4.6 3.6 7.4 8 7.8" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    instagram='<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="9" y="9" width="30" height="30" rx="9" fill="none" stroke="currentColor" stroke-width="2.4"/><circle cx="24" cy="24" r="7" fill="none" stroke="currentColor" stroke-width="2.4"/><circle cx="32.5" cy="15.5" r="1.8" fill="currentColor"/></svg>',
)
e = html.escape
IG_URL = "https://www.instagram.com/p/DJB0-kTOJ3O/?utm_source=ig_embed&amp;utm_campaign=loading"
IG_EMBED = (
    '<blockquote class="instagram-media" data-instgrm-captioned '
    f'data-instgrm-permalink="{IG_URL}" data-instgrm-version="14" '
    'style="background:#FFF;border:0;border-radius:3px;box-shadow:0 0 1px 0 rgba(0,0,0,.5),0 1px 10px 0 rgba(0,0,0,.15);'
    'margin:1px;max-width:540px;min-width:326px;padding:0;width:99.375%;width:calc(100% - 2px)">'
    f'<div style="padding:16px"><a href="{IG_URL}" style="color:#3897f0;font-family:Arial,sans-serif;font-size:14px;text-decoration:none" target="_blank" rel="noopener">'
    'Visualizza questo post su Instagram</a>'
    f'<p style="color:#c9c8cd;font-family:Arial,sans-serif;font-size:14px;margin:8px 0 0"><a href="{IG_URL}" style="color:#c9c8cd;text-decoration:none" target="_blank" rel="noopener">'
    'Un post condiviso da Cantàmmo a Gesù! (@cantammoagesu)</a></p></div></blockquote>'
    '<script async src="//www.instagram.com/embed.js"></script>'
)

from releases import R, S
APPLE = dict(l.rstrip("\n").split("|") for l in open(ROOT/"apple.txt", encoding="utf-8"))
NOTES = {
 "misteri": dict(by="Cantàmmo a Gesù!", note="Compilation di canzoni già uscite, per pregare i 20 misteri del Rosario con un brano specifico.",
  tracks=["Rallégrati, piena di grazia","Benedetta tu fra le donne","Il Bambino Gesù","Madre del Canto Nuovo","Abbà è con me","Figlio di Re","Per un breve istante","Vieni e vedi","Tu Sei L'Eternità","Gesù Mio (Comunione Spirituale)","Getsemani","Anima Christi","O Rex Iudaeorum","M' Shalem - Musical Version","Tutto è Compiuto","Gesù è vivo!","La Via Dell'Amor","Soffia Forte","Vieni dal libano","Montesanto"]),
 "te-la-gloria": dict(by="Dylan, Iossa, Antonio Agata", note="Canto nato ispirandosi ad Apocalisse 4, dove tutto il cielo proclama la grandezza, la santità e la gloria di Dio. Scritto e prodotto da Dylan Varriale."),
 "sacro-manto": dict(by="Iossa", note="Canto nato pregando il Sacro Manto di San Giuseppe."),
 "madre": dict(by="Iossa"),
 "davide": dict(by="Iossa, Vivencias Música", note="Canto d'ingresso o di processione per la Domenica delle Palme, in italiano e in spagnolo."),
}
SP = "https://open.spotify.com/album/"
def links(r):
    id, title, date, kind, sp, ak, yt, views, se, pre = r
    out = []
    if sp: out.append(("SPOTIFY", SP + sp))
    if id == "davide": out.append(("SPOTIFY (ES)", SP + "3K2rDvAJIcWNVTk7bTQWti"))
    if yt: out.append(("YOUTUBE", "https://www.youtube.com/watch?v=" + yt))
    if ak: out.append(("APPLE MUSIC", APPLE[ak]))
    if id == "davide": out.append(("APPLE MUSIC (ES)", APPLE["Al Hijo de David"]))
    return out
RELEASES = []
for r in R:
    n = NOTES.get(r[0], {})
    RELEASES.append(dict(id=r[0], img=r[0], title=r[1], date=r[2], kind=r[3], by=n.get("by", "Cantàmmo a Gesù!"), note=n.get("note", ""),
        tracks=n.get("tracks", []), links=links(r), views=r[7] or 0, season=r[8]))
RELEASES.sort(key=lambda r: r["date"], reverse=True)

def social(key, label):
    return f'<a class="soc" href="{L[key]}" target="_blank" rel="noopener" aria-label="{e(label)}">{ICON[key]}</a>'

def build():
    def cover(r):
        return (f'<button class="cover" data-id="{r["id"]}" data-date="{r["date"]}" data-title="{e(r["title"].lower())}" data-pop="{r["views"]}" data-season="{r["season"]}" aria-label="{e(r["title"])}">'
                f'<img src="/images/covers/{r["img"]}.webp" width="240" height="240" alt="" loading="lazy"><span class="ct">{e(r["title"])}</span><span class="cd">{e(r["date"][:4])}</span><span class="cs">{e(S[r["season"]])}</span></button>')
    reel_html = "".join(cover(r) for r in RELEASES[:5])
    grid_html = "".join(cover(r) for r in RELEASES)
    def dlg(r):
        tl = ("<ol>"+"".join(f"<li>{e(t)}</li>" for t in r["tracks"])+"</ol>") if r["tracks"] else ""
        note = f"<p>{e(r['note'])}</p>" if r["note"] else ""
        btns = "".join(f'<a class="btn" href="{e(u)}" target="_blank" rel="noopener">{e(l)} ↗</a>' for l, u in r["links"])
        return f'<dialog id="d-{r["id"]}"><div class="card"><button class="x" aria-label="Chiudi">×</button><img src="/images/covers/{r["img"]}.webp" alt="" width="360" height="360"><div class="inf"><h3>{e(r["title"])}</h3><p class="meta">{e(r["kind"])} · {e(r["date"])} · {e(r["by"])}</p>{note}{tl}<p class="btns">{btns}</p></div></div></dialog>'
    dialogs_html = "".join(dlg(r) for r in RELEASES)
    PLACES = [
        ("Parrocchia Santa Maria di Montesanto", "Piazza Montesanto 26, 80135 Napoli", "dove è nato il progetto", None),
        ("Parrocchia Nostra Signora del Sacro Cuore", "Via Vincenzo Scala 25, Vomero, Napoli", "", None),
        ("Scuola di Evangelizzazione diocesana", "La Tenda, Parrocchia Immacolata a Taverna Noce, Via Madonnelle 346, Napoli", "ogni venerdì alle 20:30 (avviso di ottobre 2026)", "https://www.instagram.com/scuoladievangelizzazione/"),
    ]
    def place(n, addr, note, ig):
        q = urllib.parse.quote_plus(addr)
        extra = f'<span class="pn">{e(note)}</span>' if note else ""
        igl = f' · <a class="plain" href="{e(ig)}" target="_blank" rel="noopener">Instagram ↗</a>' if ig else ""
        return f'<li><strong>{e(n)}</strong>{extra}<span class="pa">{e(addr)}</span><a class="plain" href="{L["maps"]}{q}" target="_blank" rel="noopener">{e(TXT["maps"])} ↗</a>{igl}</li>'
    places_html = "".join(place(*x) for x in PLACES)
    page = f"""<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(TXT['title'])}</title>
<meta name="description" content="{e(TXT['desc'])}">
<link rel="canonical" href="{SITE}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(TXT['title'])}">
<meta property="og:description" content="{e(TXT['desc'])}">
<meta property="og:image" content="{SITE}/images/og.jpg">
<meta name="theme-color" content="#1a74b4">
<link rel="icon" href="/images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,400;0,600;0,800;1,300;1,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<header class="top"><a class="brand" href="#top" aria-label="Cantàmmo a Gesù!">Cantàmmo a Gesù!</a>
<a class="pill" href="{L['mail']}">{e(TXT['contact'])}</a></header>
<main id="top">
<section class="hero">
<h1 class="sr">{e(TXT['title'])}</h1>
<img class="logo" src="/images/logo.webp" width="1200" height="737" alt="Cantàmmo a Gesù! Musica Cattolica Napoli" fetchpriority="high">
<p class="motto">“{e(TXT['desc'].upper())}”</p>
<div class="about" id="about"><p lang="it">{e(TXT['about']['it'])}</p><p lang="en">{e(TXT['about']['en'])}</p><p lang="es">{e(TXT['about']['es'])}</p></div>
<p class="langs" id="langs" hidden><button data-l="it">IT</button><button data-l="en">EN</button><button data-l="es">ES</button></p>
</section>
<section class="reel" id="uscite">
<h2>ULTIME USCITE</h2>
<div class="reel-track">{reel_html}</div>
<p class="more"><button id="more" aria-expanded="false" aria-controls="disco">VEDI DISCOGRAFIA COMPLETA</button></p>
<div id="disco" hidden>
<p class="sorts" role="group" aria-label="Ordina"><button data-s="date" aria-pressed="true">PIÙ RECENTI</button><button data-s="title" aria-pressed="false">A–Z</button><button data-s="pop" aria-pressed="false">PIÙ ASCOLTATE</button><button data-s="season" aria-pressed="false">TEMPO LITURGICO</button></p>
<div class="grid" id="grid" data-sort="date">{grid_html}</div>
</div>
</section>
{dialogs_html}
<section class="ig">
<h2>{e(TXT['ig'])}</h2>
<div class="ig-box">{IG_EMBED}</div>
</section>
<section class="find" id="dove-trovarci">
<div class="find-grid">
<div class="col">
<h2>{e(TXT['where'])}</h2>
<h3>{e(TXT['social'])}</h3>
<p class="socs">{social('youtube','YouTube')}{social('tiktok','TikTok')}{social('instagram','Instagram')}</p>
<h3>{e(TXT['email'])}</h3>
<p><a class="mail" href="{L['mail']}">CANTAMMOAGESU@GMAIL.COM</a></p>
</div>
<div class="col">
<h3>{e(TXT['city'])}</h3>
<p>{e(TXT['city_t'])}</p>
<ul class="places">{places_html}</ul>
</div>
</div>
</section>
</main>
<footer><p>© 2026 Cantàmmo a Gesù! Musica Cattolica Napoli</p></footer>
<script>(function(){{var m=document.getElementById("more"),d=document.getElementById("disco"),g=document.getElementById("grid");m.addEventListener("click",function(){{var o=d.hidden;d.hidden=!o;m.setAttribute("aria-expanded",o);m.textContent=o?"NASCONDI DISCOGRAFIA":"VEDI DISCOGRAFIA COMPLETA"}});var cs=[].slice.call(g.children);d.querySelector(".sorts").addEventListener("click",function(ev){{var k=ev.target.dataset&&ev.target.dataset.s;if(!k)return;d.querySelectorAll(".sorts button").forEach(function(b){{b.setAttribute("aria-pressed",b.dataset.s===k)}});g.dataset.sort=k;cs.sort(function(a,b){{var x=a.dataset,y=b.dataset;if(k==="title")return x.title.localeCompare(y.title,"it");if(k==="pop")return (y.pop-x.pop)||y.date.localeCompare(x.date);if(k==="season")return (x.season-y.season)||y.date.localeCompare(x.date);return y.date.localeCompare(x.date)}});cs.forEach(function(c){{g.appendChild(c)}})}})}})();(function(){{var a=document.getElementById("about"),b=document.getElementById("langs");if(!a)return;var ps=a.querySelectorAll("p");function set(l){{ps.forEach(function(p){{p.hidden=p.lang!==l}});b.querySelectorAll("button").forEach(function(x){{x.setAttribute("aria-pressed",x.dataset.l===l)}})}}var n=(navigator.language||"it").slice(0,2);set(n==="es"||n==="en"?n:"it");b.hidden=false;b.addEventListener("click",function(e){{var l=e.target.dataset&&e.target.dataset.l;if(l)set(l)}})}})();document.querySelectorAll(".cover").forEach(b=>b.addEventListener("click",()=>document.getElementById("d-"+b.dataset.id).showModal()));document.querySelectorAll("dialog").forEach(d=>{{d.addEventListener("click",ev=>{{if(ev.target===d||ev.target.classList.contains("x"))d.close()}})}});</script>
</body>
</html>
"""
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    print("ok")

build()
