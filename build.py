#!/usr/bin/env python3
"""Genera index.html. Solo libreria standard. Uso: python3 build.py"""
import html, pathlib
ROOT = pathlib.Path(__file__).parent
SITE = "https://www.cantammoagesu.com"

L = dict(
    mail="mailto:cantammoagesu@gmail.com",
    youtube="https://www.youtube.com/cantammoagesu",
    tiktok="https://www.tiktok.com/@cantammoagesu",
    instagram="https://www.instagram.com/cantammoagesu/",
    parrocchia_ig="https://www.instagram.com/parrocchiadimontesanto/",
    maps_embed="https://www.google.com/maps?q=Piazza+Montesanto+26,+80135+Napoli&output=embed",
    maps="https://www.google.com/maps/search/?api=1&query=Piazza+Montesanto+26+80135+Napoli&query_place_id=ChIJ1_nM5lsIOxMRapJmXCDwpgE",
)
TXT = dict(
    title="Cantàmmo a Gesù! Musica Cattolica Napoli",
    desc="Nuje tutte 'nsieme cantàmmo a Gesù!",
    contact="CONTATTACI",
    where="DOVE TROVARCI",
    social="SUI SOCIAL",
    email="EMAIL",
    city="IN CITTÀ",
    city_t="Siamo i giovani della parrocchia Santa Maria di Montesanto a Napoli.",
    addr="Piazza Montesanto, 26, 80135 Napoli NA",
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

RELEASES = [
 dict(id="misteri", img="misteri", title="I Misteri del Rosario", date="2026-10-07", kind="Album",
  by="Cantàmmo a Gesù!",
  note="Compilation di canzoni già uscite, per pregare i 20 misteri del Rosario con un brano specifico.",
  tracks=["Rallégrati, piena di grazia","Benedetta tu fra le donne","Il Bambino Gesù","Madre del Canto Nuovo","Abbà è con me","Figlio di Re","Per un breve istante","Vieni e vedi","Tu Sei L'Eternità","Gesù Mio (Comunione Spirituale)","Getsemani","Anima Christi","O Rex Iudaeorum","M' Shalem - Musical Version","Tutto è Compiuto","Gesù è vivo!","La Via Dell'Amor","Soffia Forte","Vieni dal libano","Montesanto"],
  spotify="https://open.spotify.com/album/2nr1DRO8OEaXDQRGaAc3y5"),
 dict(id="te-la-gloria", img="te-la-gloria", title="A Te la gloria", date="2026-05-31", kind="Singolo",
  by="Dylan, Iossa, Antonio Agata",
  note="Canto nato ispirandosi ad Apocalisse 4, dove tutto il cielo proclama la grandezza, la santità e la gloria di Dio. Scritto e prodotto da Dylan Varriale.",
  tracks=[], spotify="https://open.spotify.com/album/64pcTXtF1anmg97TZu81p2"),
 dict(id="sacro-manto", img="sacro-manto", title="Il Sacro Manto", date="2026-05-29", kind="Singolo",
  by="Iossa",
  note="Canto nato pregando il Sacro Manto di San Giuseppe.",
  tracks=[], spotify="https://open.spotify.com/album/4Elmx1ulHBhzgn6GC6KcqN"),
 dict(id="madre", img="madre-del-canto-nuovo", title="Madre del Canto Nuovo", date="2026-05-22", kind="Singolo",
  by="Iossa",
  note="",
  tracks=[], spotify="https://open.spotify.com/album/6nWIBi2UV8Cw3A0XWQyOWb"),
 dict(id="davide", img="al-figlio-di-davide", title="Al Figlio di Davide · Al Hijo de David", date="2026-03-27", kind="Singolo",
  by="Iossa, Vivencias Música",
  note="Canto d'ingresso o di processione per la Domenica delle Palme, in italiano e in spagnolo.",
  tracks=[], spotify="https://open.spotify.com/album/7eHHL5VeSfw7F6JfG0HRL7"),
]

def social(key, label):
    return f'<a class="soc" href="{L[key]}" target="_blank" rel="noopener" aria-label="{e(label)}">{ICON[key]}</a>'

def build():
    reel_html = "".join(f'<button class="cover" data-id="{r["id"]}" aria-label="{e(r["title"])}"><img src="/images/covers/{r["img"]}.webp" width="360" height="360" alt="" loading="lazy"><span class="ct">{e(r["title"])}</span><span class="cd">{e(r["date"][:4])}</span></button>' for r in RELEASES)
    def dlg(r):
        tl = ("<ol>"+"".join(f"<li>{e(t)}</li>" for t in r["tracks"])+"</ol>") if r["tracks"] else ""
        note = f"<p>{e(r['note'])}</p>" if r["note"] else ""
        return f'<dialog id="d-{r["id"]}"><div class="card"><button class="x" aria-label="Chiudi">×</button><img src="/images/covers/{r["img"]}.webp" alt="" width="360" height="360"><div class="inf"><h3>{e(r["title"])}</h3><p class="meta">{e(r["kind"])} · {e(r["date"])} · {e(r["by"])}</p>{note}{tl}<p><a class="btn" href="{e(r["spotify"])}" target="_blank" rel="noopener">SPOTIFY ↗</a></p></div></div></dialog>'
    dialogs_html = "".join(dlg(r) for r in RELEASES)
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
<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,400;0,600;0,800;1,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<header class="top"><a class="brand" href="#top" aria-label="Cantàmmo a Gesù!">Cantàmmo a Gesù!</a>
<a class="pill" href="{L['mail']}">{e(TXT['contact'])}</a></header>
<main id="top">
<section class="hero">
<h1 class="sr">{e(TXT['title'])}</h1>
<img class="logo" src="/images/logo.webp" width="1200" height="737" alt="Cantàmmo a Gesù! Musica Cattolica Napoli" fetchpriority="high">
<p class="motto">{e(TXT['desc'])}</p>
</section>
<section class="reel" id="uscite">
<h2>ULTIME USCITE</h2>
<div class="reel-track">{reel_html}</div>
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
<p><a class="plain" href="{L['parrocchia_ig']}" target="_blank" rel="noopener">Instagram ↗</a></p>
<p>{e(TXT['addr'])}</p>
<iframe class="map" src="{e(L['maps_embed'])}" width="600" height="320" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Mappa: {e(TXT['addr'])}" allowfullscreen></iframe>
<p><a class="btn light" href="{e(L['maps'])}" target="_blank" rel="noopener">{e(TXT['maps'])} ↗</a></p>
</div>
</div>
</section>
</main>
<footer><p>© 2026 Cantàmmo a Gesù! Musica Cattolica Napoli</p></footer>
<script>document.querySelectorAll(".cover").forEach(b=>b.addEventListener("click",()=>document.getElementById("d-"+b.dataset.id).showModal()));document.querySelectorAll("dialog").forEach(d=>{{d.addEventListener("click",ev=>{{if(ev.target===d||ev.target.classList.contains("x"))d.close()}})}});</script>
</body>
</html>
"""
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    print("ok")

build()
