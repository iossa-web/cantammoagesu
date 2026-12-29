import re
import urllib.parse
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
      it="Cantàmmo a Gesù! non è una band che gira i palchi: è un modo di annunciare il Vangelo con la musica. Nasce dalla pastorale della parrocchia Santa Maria di Montesanto, a Napoli, allora guidata da don Michele Madonna, e oggi riunisce giovani di diverse parrocchie. Dal loro canto sono nati due musical, la Natività con il presepe vivente e la Passione con la Via Crucis vivente, e una discografia indipendente prodotta da Iossa. Ognuno mette a servizio il proprio tempo e il proprio talento, gratuitamente.",
      en="Cantàmmo a Gesù! is not a band that tours the stages: it is a way of proclaiming the Gospel through music. It was born from the pastoral work of the parish of Santa Maria di Montesanto in Naples, then led by Don Michele Madonna, and today brings together young people from several parishes. Their singing has given rise to two musicals, the Nativity with the living crib and the Passion with the living Way of the Cross, and to an independent discography produced by Iossa. Each one gives their time and talent in service, freely.",
      es="Cantàmmo a Gesù! no es una banda que recorre escenarios: es una manera de anunciar el Evangelio con la música. Nace de la pastoral de la parroquia Santa Maria di Montesanto, en Nápoles, entonces guiada por don Michele Madonna, y hoy reúne a jóvenes de distintas parroquias. De su canto nacieron dos musicales, la Natividad con el pesebre viviente y la Pasión con el Vía Crucis viviente, y una discografía independiente producida por Iossa. Cada uno pone al servicio su tiempo y su talento, gratuitamente."),
    story_h=dict(it="LA NOSTRA STORIA", en="OUR STORY", es="NUESTRA HISTORIA"),
    story=dict(
      it=["Cantàmmo a Gesù! nasce da un'idea di Valerio Zizolfi, che con Iossa e Nora Scannapieco è tra i tre fondatori iniziali del progetto: portare a conoscere Gesù tra i vicoli della città. Il progetto prende forma nella pastorale della parrocchia di Santa Maria di Montesanto, a Napoli, allora guidata da don Michele Madonna. Oggi il parroco di Montesanto è don Maurizio Di Matteo, mentre don Michele Madonna è parroco di Nostra Signora del Sacro Cuore e referente del settore Primo annuncio e nuove forme di evangelizzazione dell'Arcidiocesi di Napoli. «Nuje tutte 'nsieme» non è solo un motto: prima ancora di essere spiegata, la fede si può cantare insieme.",
          "Iossa lo ripete sempre: «Dio capisce la mia lingua e il mio dialetto, e mi può parlare attraverso di quello». Per questo molti canti sono in napoletano, e alcuni sono versioni di celebri brani cristiani inglesi o spagnoli. Gesù è vivo! è il gospel napoletano di Jesus Is Alive di Ron Kenoly. Cantàmmo a Gesù è Shout to the Lord di Darlene Zschech. Le prime cover in napoletano le hanno fatte Iossa e Valerio Zizolfi. Il dialetto non è un limite.",
          "I canti nascono dalla vita della comunità e dalla Parola di Dio. Li scrivono Iossa, Valerio Zizolfi, Chiara Zizolfi, don Luigi Grieco e don Riccardo Sansone. Don Luigi, don Riccardo e don Maurizio Di Matteo sono figli vocazionali di don Michele Madonna, insieme a tanti altri. Alcune copertine sono disegnate da Raffaele de Vita. Ida Ausiello cura le coreografie. Nora Scannapieco è responsabile dei pellegrinaggi, che hanno contribuito alla formazione e alla conversione di molti. In prima linea in questi eventi, accanto a don Michele, ci sono Dylan Varriale, Antonio Agata, Chiara Granato e i più giovani. Tutto ruota intorno all'adorazione eucaristica, animata da loro o vissuta nella preghiera personale: nella cappella dell'adorazione sono nati molti dei canti.",
          "Nora Scannapieco organizzava il presepe vivente e la Via Crucis vivente di Montesanto. Su sua richiesta Iossa ha composto le canzoni dei musical: così sono nati Rallégrati!, sulla Sacra Famiglia di Nazaret e sul Natale, e M' Shalem, sulla Passione.",
          "M' Shalem è partito da una Via Crucis vivente del 2017, per la quale serviva un canto di conclusione. È ispirato a una catechesi del 2017 di padre Rosario Graziosi: il titolo traduce le ultime parole di Gesù in croce, «È compiuto» (Gv 19,30), e ha la stessa radice di shalom, la pace. Scritto con Valerio Zizolfi e Francesco Diana, è stato adattato in inglese e in spagnolo; nell'ottobre 2025 a Rosario, in Argentina, ne è stata registrata una versione dal vivo con Jonatan Narváez. Oggi è tra i canti di musica cristiana più diffusi in Italia: i fratelli cristiani evangelici lo hanno adottato come proprio e negli anni sono state condivise testimonianze di conversione, di preghiera e di guarigione. Esistono molte cover e anche traduzioni non ufficiali in portoghese, polacco e croato.",
          "Da Figlio di Re (2018) a oggi, la discografia indipendente prodotta da Iossa comprende canti per la messa, per l'adorazione eucaristica, per san Giuseppe e per la Madonna: da San Giusè, adattamento napoletano di un inno a san Giuseppe, a Montesanto, inno alla Madonna del Carmelo, fino a I Misteri del Rosario, che raccoglie venti canzoni per pregare i venti misteri. Il 7 gennaio 2025, nella Basilica di San Mauro a Casoria, è stato registrato il concerto Una Porta di Speranza.",
          "Il Rave 4 Christ è una serata di musica per giovani organizzata a Montesanto da don Michele Madonna, come quella del 2 luglio 2022, a ingresso gratuito e aperta ai ragazzi dai 15 ai 35 anni. Andate in tutto il mondo ha anche un Rave 4 Christ Remix.",
          "Rallégrati! e M' Shalem non hanno mai smesso di andare in scena. Nel 2026 Rallégrati! ha girato tutta la diocesi di Napoli; a dicembre è stato alla Basilica di Santa Chiara il 5, nella parrocchia di San Giovanni Battista dei Fiorentini il 13 e alla Tenda di Taverna Noce con la Scuola di Evangelizzazione il 20. Rallégrati! ha portato il racconto del Natale anche nel carcere di Poggioreale il 18 dicembre, in una rappresentazione pensata per i detenuti.",
          "Cantàmmo a Gesù! è anche la voce di «Luce di speranza», il canto pastorale del Giubileo dei Giovani del 2025, proposto dal Servizio nazionale per la pastorale giovanile e diventato il canto che ha accompagnato i giovani di Napoli in quel cammino. Il 2025 è stato l'anno del passaggio da Papa Francesco a Papa Leone XIV: i giovani di don Michele Madonna hanno potuto conoscere il primo e poi cantare a Napoli per il secondo, nella visita dell'8 maggio 2026."],
      en=["Cantàmmo a Gesù! was born from an idea of Valerio Zizolfi, who with Iossa and Nora Scannapieco is one of the three initial founders of the project: to bring people to know Jesus in the alleys of the city. The project took shape in the pastoral work of the parish of Santa Maria di Montesanto in Naples, then led by Don Michele Madonna. Today the parish priest of Montesanto is Don Maurizio Di Matteo, while Don Michele Madonna is parish priest of Nostra Signora del Sacro Cuore and head of the First Proclamation and New Forms of Evangelization sector of the Archdiocese of Naples. “Nuje tutte 'nsieme” (“all of us together”) is not just a motto: before it is explained, faith can be sung together.",
          "Iossa always says it: “God understands my language and my dialect, and can speak to me through it.” That is why many songs are in Neapolitan, and some are versions of famous Christian songs in English or Spanish. Gesù è vivo! is the Neapolitan gospel version of Jesus Is Alive by Ron Kenoly. Cantàmmo a Gesù is Shout to the Lord by Darlene Zschech. The first covers in Neapolitan were made by Iossa and Valerio Zizolfi. Dialect is not a limit.",
          "The songs come from the life of the community and from the Word of God. They are written by Iossa, Valerio Zizolfi, Chiara Zizolfi, Don Luigi Grieco and Don Riccardo Sansone. Don Luigi, Don Riccardo and Don Maurizio Di Matteo are vocational sons of Don Michele Madonna, together with many others. Some of the covers are drawn by Raffaele de Vita. Ida Ausiello looks after the choreography. Nora Scannapieco is in charge of the pilgrimages, which have contributed to the formation and conversion of many. On the front line at these events, alongside Don Michele, are Dylan Varriale, Antonio Agata, Chiara Granato and the youngest members. Everything revolves around Eucharistic adoration, led by them or lived in personal prayer: many of the songs were born in the adoration chapel.",
          "Nora Scannapieco organized the living crib and the living Way of the Cross at Montesanto. At her request, Iossa composed the songs of the musicals: that is how Rallégrati!, about the Holy Family of Nazareth and Christmas, and M' Shalem, about the Passion, came to be.",
          "M' Shalem started from a living Way of the Cross in 2017, for which a closing song was needed. It is inspired by a 2017 catechesis by Father Rosario Graziosi: the title translates the last words of Jesus on the cross, “It is finished” (Jn 19:30), and shares its root with shalom, peace. Written with Valerio Zizolfi and Francesco Diana, it has been adapted into English and Spanish; in October 2025 in Rosario, Argentina, a live version was recorded with Jonatan Narváez. Today it is among the most widely sung Christian songs in Italy: our evangelical Christian brothers and sisters have adopted it as their own, and over the years testimonies of conversion, prayer and healing have been shared. There are many covers and also unofficial translations into Portuguese, Polish and Croatian.",
          "From Figlio di Re (2018) to today, the independent discography produced by Iossa includes songs for Mass, for Eucharistic adoration, for Saint Joseph and for Our Lady: from San Giusè, a Neapolitan adaptation of a hymn to Saint Joseph, to Montesanto, a hymn to Our Lady of Mount Carmel, up to I Misteri del Rosario, which gathers twenty songs for praying the twenty mysteries. On 7 January 2025, in the Basilica of San Mauro in Casoria, the concert Una Porta di Speranza was recorded.",
          "Rave 4 Christ is an evening of music for young people organized at Montesanto by Don Michele Madonna, like the one on 2 July 2022, free of charge and open to ages 15 to 35. Andate in tutto il mondo also has a Rave 4 Christ Remix.",
          "Rallégrati! and M' Shalem have never stopped being staged. In 2026 Rallégrati! toured the whole diocese of Naples; in December it was at the Basilica of Santa Chiara on the 5th, at the parish of San Giovanni Battista dei Fiorentini on the 13th and at La Tenda in Taverna Noce with the School of Evangelization on the 20th. Rallégrati! has also brought the Christmas story inside Poggioreale prison on 18 December, in a performance made for the inmates.",
          "Cantàmmo a Gesù! is also the voice of “Luce di speranza” (“Light of hope”), the pastoral song of the 2025 Jubilee of Young People, proposed by the national Service for Youth Ministry and the song that accompanied the young people of Naples on that journey. 2025 was the year of the passage from Pope Francis to Pope Leo XIV: Don Michele Madonna's young people were able to get to know the first and then sing in Naples for the second, during his visit on 8 May 2026."],
      es=["Cantàmmo a Gesù! nace de una idea de Valerio Zizolfi, quien junto a Iossa y Nora Scannapieco es uno de los tres fundadores iniciales del proyecto: dar a conocer a Jesús en los callejones de la ciudad. El proyecto toma forma en la pastoral de la parroquia de Santa Maria di Montesanto, en Nápoles, entonces guiada por don Michele Madonna. Hoy el párroco de Montesanto es don Maurizio Di Matteo, mientras que don Michele Madonna es párroco de Nostra Signora del Sacro Cuore y responsable del sector Primer anuncio y nuevas formas de evangelización de la Arquidiócesis de Nápoles. «Nuje tutte 'nsieme» («todos juntos») no es solo un lema: antes de ser explicada, la fe se puede cantar juntos.",
          "Iossa lo repite siempre: «Dios entiende mi idioma y mi dialecto, y puede hablarme a través de ellos». Por eso muchos cantos están en napolitano, y algunos son versiones de famosos cantos cristianos en inglés o en español. Gesù è vivo! es el gospel napolitano de Jesus Is Alive de Ron Kenoly. Cantàmmo a Gesù es Shout to the Lord de Darlene Zschech. Las primeras versiones en napolitano las hicieron Iossa y Valerio Zizolfi. El dialecto no es un límite.",
          "Los cantos nacen de la vida de la comunidad y de la Palabra de Dios. Los escriben Iossa, Valerio Zizolfi, Chiara Zizolfi, don Luigi Grieco y don Riccardo Sansone. Don Luigi, don Riccardo y don Maurizio Di Matteo son hijos vocacionales de don Michele Madonna, junto con muchos otros. Algunas portadas las dibuja Raffaele de Vita. Ida Ausiello cuida las coreografías. Nora Scannapieco es responsable de las peregrinaciones, que han contribuido a la formación y a la conversión de muchos. En primera línea en estos eventos, junto a don Michele, están Dylan Varriale, Antonio Agata, Chiara Granato y los más jóvenes. Todo gira en torno a la adoración eucarística, animada por ellos o vivida en la oración personal: en la capilla de la adoración nacieron muchos de los cantos.",
          "Nora Scannapieco organizaba el pesebre viviente y el Vía Crucis viviente de Montesanto. A pedido suyo, Iossa compuso las canciones de los musicales: así nacieron Rallégrati!, sobre la Sagrada Familia de Nazaret y la Navidad, y M' Shalem, sobre la Pasión.",
          "M' Shalem partió de un Vía Crucis viviente de 2017, para el cual hacía falta un canto final. Está inspirado en una catequesis de 2017 del padre Rosario Graziosi: el título traduce las últimas palabras de Jesús en la cruz, «Todo está cumplido» (Jn 19,30), y comparte la raíz de shalom, la paz. Escrito con Valerio Zizolfi y Francesco Diana, fue adaptado al inglés y al español; en octubre de 2025, en Rosario, Argentina, se grabó una versión en vivo con Jonatan Narváez. Hoy está entre los cantos de música cristiana más difundidos de Italia: los hermanos cristianos evangélicos lo adoptaron como propio y a lo largo de los años se han compartido testimonios de conversión, de oración y de sanación. Existen muchas versiones y también traducciones no oficiales al portugués, al polaco y al croata.",
          "Desde Figlio di Re (2018) hasta hoy, la discografía independiente producida por Iossa incluye cantos para la misa, para la adoración eucarística, para san José y para la Virgen: desde San Giusè, adaptación napolitana de un himno a san José, hasta Montesanto, himno a la Virgen del Carmen, y I Misteri del Rosario, que reúne veinte canciones para rezar los veinte misterios. El 7 de enero de 2025, en la Basílica de San Mauro, en Casoria, se grabó el concierto Una Porta di Speranza.",
          "Rave 4 Christ es una noche de música para jóvenes organizada en Montesanto por don Michele Madonna, como la del 2 de julio de 2022, de entrada gratuita y abierta a jóvenes de 15 a 35 años. Andate in tutto il mondo tiene también un Rave 4 Christ Remix.",
          "Rallégrati! y M' Shalem nunca dejaron de subir a escena. En 2026 Rallégrati! recorrió toda la diócesis de Nápoles; en diciembre estuvo en la Basílica de Santa Chiara el 5, en la parroquia de San Giovanni Battista dei Fiorentini el 13 y en La Tenda de Taverna Noce con la Escuela de Evangelización el 20. Rallégrati! llevó el relato de la Navidad también a la cárcel de Poggioreale el 18 de diciembre, en una representación pensada para los presos.",
          "Cantàmmo a Gesù! es también la voz de «Luce di speranza» («Luz de esperanza»), el canto pastoral del Jubileo de los Jóvenes de 2025, propuesto por el Servicio nacional de pastoral juvenil y convertido en el canto que acompañó a los jóvenes de Nápoles en ese camino. 2025 fue el año del paso del Papa Francisco al Papa León XIV: los jóvenes de don Michele Madonna pudieron conocer al primero y después cantar en Nápoles para el segundo, en la visita del 8 de mayo de 2026."]),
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
)

from releases import R, S
from catalog import DESC, TRACKS, CREDITS
from lyrics import L as LY, ALIAS
import i18n as T
def lykey(t, rid=None):
    k=t.lower().replace("’","'").replace("‘","'")
    k=re.sub(r"musical karaoke version","musical version",k); k=re.sub(r"\s-\s(musical version)",r" (\1)",k)
    cands=[k]
    b=re.sub(r"\s*[-(\[]\s*(?:acoustic instrumental|acoustic version|acoustic|instrumental version|instrumental|karaoke version|karaoke|demo version|extended version|extended|live|rave 4 christ remix|remix instrumental)\s*\)?\]?\s*$","",k).strip()
    cands.append(b)
    for c in cands:
        c=ALIAS.get(c,c)
        if c=="ave maria":
            if rid=="ti-faro": c="ave maria (bach-gounod)"
            elif rid!="ave-maria": continue
        if c in LY: return c
    return None
from icons import ICONS
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true">' + "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24"><path d="{v}"/></symbol>' for k, v in ICONS.items()) + "</svg>"
APPLE = dict(l.rstrip("\n").split("|") for l in open(ROOT/"apple.txt", encoding="utf-8"))
NOTES = {
 "dime-palabra": dict(by="Iossa & Jonatan Narváez"),
 "voce-maria": dict(by="Iossa & Jonatan Narváez"),
 "pescador": dict(by="Iossa & Jonatan Narváez"),
 "mshalem-jonatan": dict(by="Iossa & Jonatan Narváez"),
 "misteri": dict(by="Cantàmmo a Gesù!", note="Compilation di canzoni per pregare i 20 misteri del Rosario con un brano specifico.",),
 "te-la-gloria": dict(by="Dylan, Iossa, Antonio Agata", note="Canto nato ispirandosi ad Apocalisse 4, dove tutto il cielo proclama la grandezza, la santità e la gloria di Dio. Scritto e prodotto da Dylan Varriale."),
 "ardsc": dict(by="Dylan, Antonio Agata"),
 "sacro-manto": dict(by="Iossa", note="Canto nato pregando il Sacro Manto di San Giuseppe."),
 "madre": dict(by="Iossa"),
 "davide": dict(by="Iossa, Vivencias Música", note="Canto d'ingresso o di processione per la Domenica delle Palme, in italiano e in spagnolo."),
}
TAGN = dict(maria="Maria", liturgia="Liturgia", matrimonio="Matrimonio", musical="Musical", santi="Santi", eucaristia="Eucaristia e comunione", animazione="Animazione", adorazione="Adorazione", spartiti="Accordi e spartiti")
TAGS = {"misteri":"maria","madre":"maria","ave-maria":"maria","montesanto":"maria","a-fede":"maria",
 "sacro-manto":"santi","canto-santi":"santi","via-amor":"santi","san-giuse":"santi",
 "davide":"liturgia","alleluia":"liturgia","alleluia-messa":"liturgia",
 "ti-faro":"matrimonio","famiglia":"matrimonio","breve-istante":"matrimonio","libano":"matrimonio","rallegrati":"musical","mshalem-musical":"musical",
 "liberi":"eucaristia","gesu-mio":"eucaristia",
 "andate":"animazione","salto":"animazione"}
VIDS = {
 "davide": [("1t7t3JbnsBQ","Video ufficiale · Domenica delle Palme · The Chosen"),("tNGVz9_EODg","Coreografia folklore · Domenica delle Palme")],
 "porta": [('S78HjUex-qY', "M' Shalem"), ('6hxuDrUh5L0', "Ammore è 'o nomme tuojo"), ('x1wus3K0PJo', 'Alleluia (Loda il Signore)'), ('IUDfID7Fo1k', 'Vieni dal Libano'), ('W9SuOVVnLKk', 'Per un breve istante'), ('5oFt0A9xiZU', "Tu sei l'Eternità"), ('Rbin5MBdvvw', 'La mia famiglia'), ('MLucWv5b4DY', 'Ti farò mia sposa'), ('OxN5lC7NokY', 'Shalom Lakh Miryam (Ave Maria in ebraico)'), ('XpItlgSVedE', 'Montesanto'), ('PzytNKQl23M', 'Figlio di Re'), ('kVxHPcooO5U', 'Liberi'), ('21PCAyawGr0', 'Vai, vai'), ('MsniiDPZLNE', 'Il Bambino Gesù'), ('QH1LzIJsO3U', 'Cantàmmo a Gesù'), ('xo7kr1sVo5A', "'A Fede 'e Maria")],
 "rallegrati": [("KEeEL4dSito","Voce di uno"),("pd_WPPrkkUs","Rallégrati, piena di grazia"),("e-DbdUGn6FE","Benedetta tu fra le donne"),("peR-UaLDdVM","Lo chiamerai Gesù"),("6w4alEEML_g","Ho fede in Dio, ho fede in te"),("DuHlHrsZVzo","E tu Betlemme"),("prdLz5d95GI","Vi annuncio una grande gioia"),("lfQ_dE5C8OE","Nella grotta"),("58DSOKy5wv4","Andiamo a Betlemme"),("Rekex9EW0kU","Il Bambino Gesù"),("T8naG51UH1U","Abbà è con me (bonus track)")],
 "ti-faro": [("YX32fzKjOvI","Vieni dal libano · Santa Maria Maddalena (The Chosen)"),("_wnG6MS3dpY","Ti farò mia sposa (feat. Roger Ryan) · Lyric Video"),("DVUggh4NIys","La mia famiglia · Video ufficiale"),("xgx3XWMLEas","Per un breve istante · Le nozze di Cana (The Chosen)"),("ZCmD5gbqy1E","M' Shalem · Versione acustica"),("Jhm4BmY91Cs","Come Scegliere i Canti per il Rito del Matrimonio Cattolico - Guida Completa per gli Sposi")],
 "mshalem-musical": [("E-30WHc-n80","Via Crucis vivente completa")],
}
SP = "https://open.spotify.com/album/"
SCORES = {
 "dime-palabra": [("ACORDES (ES)", "/scores/dime-solo-una-palabra-acordes.pdf")],
 "davide": [("TESTO E ACCORDI (IT)", "/scores/al-figlio-di-davide-testo-accordi.pdf"), ("LETRA Y ACORDES (ES)", "/scores/al-hijo-de-david-letra-acordes.pdf")],
 "figlio-di-re": [("FIGLIO DI RE · TESTO E ACCORDI", "/scores/figlio-di-re-testo-accordi.pdf"), ("FIGLIO DI RE · PARTITURA COMPLETA", "/scores/figlio-di-re-partitura-completa.pdf"), ("LA FEDE DI MARIA · TESTO E ACCORDI", "/scores/la-fede-di-maria-testo-accordi.pdf")],
 "mshalem": [("TESTO E ACCORDI", "/scores/mshalem-testo-accordi.pdf"), ("PARTITURA PIANO E VOCE", "/scores/mshalem-partitura-piano-voce.pdf")],
 "mshalem-acustica": [("TESTO E ACCORDI", "/scores/mshalem-testo-accordi.pdf"), ("PARTITURA PIANO E VOCE", "/scores/mshalem-partitura-piano-voce.pdf")],
 "mshalem-en": [("LYRICS AND CHORDS (EN)", "/scores/mshalem-fulfilled-in-you-lyrics-chords.pdf")],
 "mshalem-es": [("LETRAS Y ACORDES (ES)", "/scores/mshalem-todo-se-cumple-en-ti-letras-acordes.pdf")],
 "ti-faro": [("TESTI E ACCORDI", "/scores/ti-faro-mia-sposa-album-testi-accordi.pdf"), ("BROCHURE", "/scores/ti-faro-mia-sposa-brochure.pdf")],
 "famiglia": [("TESTI E ACCORDI", "/scores/ti-faro-mia-sposa-album-testi-accordi.pdf")],
 "breve-istante": [("TESTI E ACCORDI", "/scores/ti-faro-mia-sposa-album-testi-accordi.pdf")],
 "libano": [("TESTI E ACCORDI", "/scores/ti-faro-mia-sposa-album-testi-accordi.pdf")],
 "a-fede": [("TESTO E ACCORDI", "/scores/a-fede-e-maria-testo-accordi.pdf")],
 "ammore": [("TESTO E ACCORDI", "/scores/ammore-testo-accordi.pdf"), ("ACCORDI SEMPLIFICATI", "/scores/ammore-accordi-semplificati.pdf")],
 "dio-sei-qui": [("TESTO E ACCORDI", "/scores/dio-sei-qui-testo-accordi.pdf")],
 "andate": [("TESTO E ACCORDI", "/scores/andate-in-tutto-il-mondo-testo-accordi.pdf")],
 "cantammo": [("TESTO E ACCORDI", "/scores/cantammo-a-gesu-testo-accordi.pdf")],
 "demo": [("TESTO E ACCORDI", "/scores/cantammo-a-gesu-demo-testo-accordi.pdf")],
 "cielo-aperto": [("TESTO E ACCORDI", "/scores/cielo-aperto-testo-accordi.pdf")],
 "gesu-mio": [("TESTO E ACCORDI", "/scores/gesu-mio-testo-accordi.pdf"), ("SPARTITO", "/scores/gesu-mio-spartito.pdf")],
 "bambino": [("TESTO E ACCORDI", "/scores/il-bambino-gesu-testo-accordi.pdf")],
 "via-amor": [("TESTO E ACCORDI", "/scores/la-via-dellamor-testo-accordi.pdf"), ("SPARTITO", "/scores/la-via-dellamor-spartito.pdf")],
 "liberi": [("TESTO E ACCORDI", "/scores/liberi-testo-accordi.pdf")],
 "montesanto": [("TESTO E ACCORDI", "/scores/montesanto-testo-accordi.pdf")],
 "san-giuse": [("TESTO E ACCORDI", "/scores/san-giuse-testo-accordi.pdf")],
 "soffia": [("TESTO E ACCORDI (IT)", "/scores/soffia-forte-testo-accordi.pdf"), ("LETRA Y ACORDES (ES)", "/scores/sopla-fuerte-letras-acordes.pdf")],
 "canto-santi": [("TESTO E ACCORDI", "/scores/il-canto-dei-santi-testo-accordi.pdf")],
 "cambia": [("LIBRETTO", "/scores/cambia-in-grazia-anche-il-dolore-libretto.pdf"),
  ("DALL'ETERNITÀ · TESTO E ACCORDI", "/scores/dalleternita-testo-accordi.pdf"),
  ("VOGLIO PERDERMI IN TE · TESTO E ACCORDI", "/scores/voglio-perdermi-in-te-testo-accordi.pdf"),
  ("SORGI E DIFENDIMI · TESTO E ACCORDI", "/scores/sorgi-e-difendimi-testo-accordi.pdf"),
  ("TARDI TI AMAI · TESTO E ACCORDI", "/scores/tardi-ti-amai-testo-accordi.pdf"),
  ("IL MIO TUTTO · TESTO E ACCORDI", "/scores/il-mio-tutto-testo-accordi.pdf"),
  ("SPEZZA LE CATENE · TESTO E ACCORDI", "/scores/spezza-le-catene-testo-accordi.pdf"),
  ("MI CONSOLA IL MIO SIGNOR · TESTO E ACCORDI", "/scores/mi-consola-il-mio-signor-testo-accordi.pdf"),
  ("PAPÀ · TESTO E ACCORDI", "/scores/papa-testo-accordi.pdf")],
 "salto": [("'A GENTE 'E DIO · TESTO E ACCORDI", "/scores/a-gente-e-dio-testo-accordi.pdf"), ("VIENI SIGNOR GESÙ · LYRICS AND CHORDS", "/scores/vieni-signor-gesu-lyrics-chords.pdf"), ("VIENI E VEDI · TESTO E ACCORDI", "/scores/vieni-e-vedi-testo-accordi.pdf"), ("FIGLIO DI RE · TESTO E ACCORDI", "/scores/figlio-di-re-testo-accordi.pdf"), ("FIGLIO DI RE · PARTITURA COMPLETA", "/scores/figlio-di-re-partitura-completa.pdf")],
 "nasce": [("TESTO E ACCORDI", "/scores/nasce-in-me-gesu-testo-accordi.pdf")],
 "gesu-vivo": [("TESTO E ACCORDI", "/scores/gesu-e-vivo-testo-accordi.pdf")],
 "toccami": [("TESTO E ACCORDI", "/scores/toccami-tocame-senor-testo-accordi.pdf")],
 "tocame": [("TESTO E ACCORDI", "/scores/toccami-tocame-senor-testo-accordi.pdf")],
 "eternita": [("TESTO E ACCORDI", "/scores/tu-sei-leternita-testo-accordi.pdf"), ("PARTE CORALE", "/scores/tu-sei-leternita-coro.pdf")],
 "prezioso": [("TESTO E ACCORDI", "/scores/tu-sei-prezioso-ai-miei-occhi-testo-accordi.pdf")],
 "cuore-nuovo": [("TESTO E ACCORDI", "/scores/un-cuore-nuovo-testo-accordi.pdf")],
 "vieni-vedi": [("TESTO E ACCORDI", "/scores/vieni-e-vedi-testo-accordi.pdf")],
 "vieni-signor": [("LYRICS AND CHORDS", "/scores/vieni-signor-gesu-lyrics-chords.pdf")],
}

_P = lambda n: "/scores/" + n + ".pdf"
_TFS = ("TI FARÒ MIA SPOSA · TESTI E ACCORDI", _P("ti-faro-mia-sposa-album-testi-accordi"))
_FDR = [("FIGLIO DI RE · TESTO E ACCORDI", _P("figlio-di-re-testo-accordi")), ("FIGLIO DI RE · PARTITURA COMPLETA", _P("figlio-di-re-partitura-completa"))]
_ETE = [("TU SEI L'ETERNITÀ · TESTO E ACCORDI", _P("tu-sei-leternita-testo-accordi")), ("TU SEI L'ETERNITÀ · PARTE CORALE", _P("tu-sei-leternita-coro"))]
_BAM = ("IL BAMBINO GESÙ · TESTO E ACCORDI", _P("il-bambino-gesu-testo-accordi"))
_MON = ("MONTESANTO · TESTO E ACCORDI", _P("montesanto-testo-accordi"))
SCORES["misteri"] = [_BAM] + _FDR + [_TFS, ("VIENI E VEDI · TESTO E ACCORDI", _P("vieni-e-vedi-testo-accordi"))] + _ETE + [
    ("GESÙ MIO · TESTO E ACCORDI", _P("gesu-mio-testo-accordi")), ("GESÙ MIO · SPARTITO", _P("gesu-mio-spartito")),
    ("GESÙ È VIVO! · TESTO E ACCORDI", _P("gesu-e-vivo-testo-accordi")),
    ("LA VIA DELL'AMOR · TESTO E ACCORDI", _P("la-via-dellamor-testo-accordi")), ("LA VIA DELL'AMOR · SPARTITO", _P("la-via-dellamor-spartito")),
    ("SOFFIA FORTE · TESTO E ACCORDI", _P("soffia-forte-testo-accordi")), _MON,
    ("M' SHALEM · TESTO E ACCORDI", _P("mshalem-testo-accordi")), ("M' SHALEM · PARTITURA PIANO E VOCE", _P("mshalem-partitura-piano-voce"))]
SCORES["rallegrati"] = [_BAM]
SCORES["mshalem-musical"] = [("M' SHALEM · TESTO E ACCORDI", _P("mshalem-testo-accordi")), ("M' SHALEM · PARTITURA PIANO E VOCE", _P("mshalem-partitura-piano-voce")),
    ("LA FEDE DI MARIA · TESTO E ACCORDI", _P("la-fede-di-maria-testo-accordi"))]
SCORES["porta"] = [("AMMORE È 'O NOMME TUOJO · TESTO E ACCORDI", _P("ammore-testo-accordi")), ("AMMORE È 'O NOMME TUOJO · ACCORDI SEMPLIFICATI", _P("ammore-accordi-semplificati")),
    _TFS] + _ETE + [_MON] + _FDR + [("LIBERI · TESTO E ACCORDI", _P("liberi-testo-accordi")), _BAM,
    ("CANTÀMMO A GESÙ · TESTO E ACCORDI", _P("cantammo-a-gesu-demo-testo-accordi")),
    ("M' SHALEM · TESTO E ACCORDI", _P("mshalem-testo-accordi")), ("M' SHALEM · PARTITURA PIANO E VOCE", _P("mshalem-partitura-piano-voce")),
    ("'A FEDE 'E MARIA · TESTO E ACCORDI", _P("a-fede-e-maria-testo-accordi"))]
SCORE_NOTE = dict(it="Qui trovi anche accordi e spartiti: apri un brano e scarica il PDF.", en="Chords and scores are here too: open a song and download the PDF.", es="Acá encontrás también acordes y partituras: abrí un tema y descargá el PDF.")
def links(r):
    id, title, date, kind, sp, ak, yt, views, se, pre = r
    out = []
    if sp: out.append(("sp", "Spotify", SP + sp))
    if id == "davide": out.append(("sp", "Spotify (ES)", SP + "3K2rDvAJIcWNVTk7bTQWti"))
    if yt and id not in VIDS: out.append(("yt", "YouTube", "https://www.youtube.com/watch?v=" + yt))
    if ak: out.append(("ap", "Apple Music", APPLE[ak]))
    if id == "davide": out.append(("ap", "Apple Music (ES)", APPLE["Al Hijo de David"]))
    if id != "nasce": out.append(("am", "Amazon Music", "https://music.amazon.com/search/" + urllib.parse.quote(title.split(" · ")[0] + " Cantàmmo a Gesù")))
    out += [("file", l, u) for l, u in SCORES.get(id, [])]
    return out
PAYPAL_URL = "https://www.paypal.me/angeloiossa"  # da inserire: link PayPal fornito dall'utente. Vuoto = sezione non mostrata.
DONA = dict(
  it=("SOSTIENI IL LAVORO", "Testi, partiture e basi musicali sono e saranno scaricabili gratuitamente, man mano che il catalogo viene organizzato. Se vuoi, puoi contribuire liberamente al lavoro editoriale, che continua ancora oggi.", "DONA CON PAYPAL"),
  en=("SUPPORT THE WORK", "Lyrics, scores and backing tracks are and will be free to download, as the catalog gets organized. If you wish, you can freely contribute to the editorial work, which is still ongoing today.", "DONATE WITH PAYPAL"),
  es=("APOYÁ EL TRABAJO", "Letras, partituras y bases musicales son y serán de descarga gratuita, a medida que se organice el catálogo. Si querés, podés contribuir libremente con el trabajo editorial, que continúa hoy.", "DONAR CON PAYPAL"))
REMOTE = {"dime-palabra": "https://is1-ssl.mzstatic.com/image/thumb/Music221/v4/4f/93/be/4f93be65-7cbc-64db-016a-153d03603bff/0.jpg/592x592bb.webp",
 "pescador": "https://is1-ssl.mzstatic.com/image/thumb/Music211/v4/be/d3/78/bed378ca-ad32-5502-0464-716e97b7d116/0.jpg/592x592bb.webp"}
import json as _j
UIT_JSON=_j.dumps(T.UIJS,ensure_ascii=False)
LYJSON=_j.dumps({k: dict(v, se=T.src(v.get("src",""),"en"), ss=T.src(v.get("src",""),"es")) for k, v in LY.items()},ensure_ascii=False).replace("<","\\u003c")
def cov(i): return REMOTE.get(i) or f"/images/covers/{i}.webp"
DONA_NOTE = dict(it="Puoi scrivere nella causale del pagamento: Contributo Cantàmmo a Gesù!", en="You can write in the payment note: Contributo Cantàmmo a Gesù!", es="Podés escribir en el concepto del pago: Contributo Cantàmmo a Gesù!")
RELEASES = []
for r in R:
    n = NOTES.get(r[0], {})
    RELEASES.append(dict(id=r[0], img=r[0], title=r[1], date=r[2], kind=r[3], by=n.get("by", "Cantàmmo a Gesù!"), note=n.get("note") or DESC.get(r[0], ""),
        tracks=TRACKS.get(r[0], []), credits=CREDITS.get(r[0], []), links=links(r), videos=VIDS.get(r[0]) or ([(r[6], "Guarda su YouTube")] if r[6] else []), tags=TAGS.get(r[0], "").split() + (["spartiti"] if r[0] in SCORES else []), views=r[7] or 0, season=r[8]))
RELEASES.sort(key=lambda r: r["date"], reverse=True)

def _at(tr): return f' data-en="{e(tr[0])}" data-es="{e(tr[1] or tr[0])}"'
def I(it, tr):
    if not tr or (tr[0] == it and tr[1] == it): return e(it)
    return f'<span class="i"{_at(tr)}>{e(it)}</span>'
def IU(it): return I(it, T.UI.get(it))
def IA(it, up=False):
    tr = T.UI.get(it)
    if not tr: return ""
    if up: tr = (tr[0].upper(), tr[1].upper())
    return f' class="i"{_at(tr)}'

def social(key, label):
    return f'<a class="soc" href="{L[key]}" target="_blank" rel="noopener" aria-label="{e(label)}">{ICON[key]}</a>'

import unicodedata as _ud
def _nq(x):
    return "".join(c for c in _ud.normalize("NFD", x.lower()) if not _ud.combining(c))

def build():
    def cover(r):
        return (f'<button class="cover" data-id="{r["id"]}" data-date="{r["date"]}" data-title="{e(r["title"].lower())}" data-pop="{r["views"]}" data-season="{r["season"]}" data-tags="{' '.join(r['tags'])}"{' data-res="1"' if "spartiti" in r["tags"] else ""} data-nt="{e(_nq(r["title"]))}" data-q="{e(_nq(" | ".join([r["title"]]+[(t if isinstance(t,str) else t[0]) for t in r["tracks"]])))}" aria-label="{e(r["title"])}">'
                f'<img src="{cov(r["img"])}" width="240" height="240" alt="" loading="lazy"><span class="ct">{e(r["title"])}</span><span class="cd">{e(r["date"][:4])}</span><span class="cs">{I(S[r["season"]], T.SEASON.get(S[r["season"]]))}</span></button>')
    reel_html = "".join(cover(r) for r in RELEASES[:5])
    grid_html = "".join(cover(r) for r in RELEASES)
    def dlg(r):
        tl = ""
        if len(r["tracks"]) > 1 or any(lykey(t if isinstance(t,str) else t[0], r["id"]) for t in r["tracks"]):
            items, grp, n0, n = [], None, 0, 0
            tr = [(t, None) if isinstance(t, str) else t for t in r["tracks"]]
            heads = {i: h for i, (t, h) in enumerate(tr) if h}
            for i, (t, h) in enumerate(tr):
                if h:
                    j = next((k for k in sorted(heads) if k > i), len(tr))
                    items.append(f'<li class="gh">{IU(h)} <small>{I("tracce %d-%d" % (i+1, j), ("tracks %d-%d" % (i+1, j), "temas %d-%d" % (i+1, j)))}</small></li>')
                k = lykey(t, r["id"])
                items.append(f'<li class="t"><button class="lk" data-ly="{e(k)}">{e(t)}</button></li>' if k else f'<li class="t">{e(t)}</li>')
            tl = f'<ol class="tl2">{"".join(items)}</ol>'
            if len(tr) > 8:
                tl = f'<details class="dt"><summary>{IU("Tracklist")} ({len(tr)})</summary>{tl}</details>'
            else:
                tl = f'<p class="dh">{IU("Tracklist")}</p>{tl}'
        cr = ""
        if r["credits"]:
            cr = '<details class="dt"><summary>' + IU("Crediti") + '</summary>' + "".join("<p>" + I(c, (T.credit(c, "en"), T.credit(c, "es"))) + "</p>" for c in r["credits"]) + "</details>"
        note = "<p>" + I(r["note"], T.DESC.get(r["id"])) + "</p>" if r["note"] else ""
        vids = ""
        if r["videos"]:
            vids = '<div class="vids">' + "".join(f'<a class="vid" href="https://www.youtube.com/watch?v={v}" target="_blank" rel="noopener"><span class="th"><img src="https://i.ytimg.com/vi/{v}/mqdefault.jpg" width="320" height="180" alt="" loading="lazy"></span><span class="vt">{IU(t)}</span></a>' for v, t in r["videos"]) + "</div>"
        def _b(k, l, u):
            if k == "file": return f'<a class="rb" href="{e(u)}" target="_blank" rel="noopener"><svg class="fi" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12m0 0l-4-4m4 4l4-4M5 20h14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>{I(l, T.file_label(l))}</a>'
            es = ' <small>ES</small>' if l.endswith("(ES)") else ""
            return f'<a class="sb sb-{k}" href="{e(u)}" target="_blank" rel="noopener" aria-label="{e(l)}" title="{e(l)}"><svg viewBox="0 0 24 24" aria-hidden="true"><use href="#i-{k}"/></svg>{es}</a>'
        sb = "".join(_b(*x) for x in r["links"] if x[0] != "file")
        fb = "".join(_b(*x) for x in r["links"] if x[0] == "file")
        btns = f'<div class="streams">{sb}</div>' + (f'<div class="res">{fb}</div>' if fb else "")
        return f'<dialog id="d-{r["id"]}"><div class="card"><button class="x" aria-label="Chiudi">×</button><img src="{cov(r["img"])}" alt="" width="360" height="360"><div class="inf"><h3>{e(r["title"])}</h3><p class="meta">{I(r["kind"], T.KIND.get(r["kind"]))} · {e(r["date"])} · {e(r["by"])}</p><p class="tg">{I(S[r["season"]], T.SEASON.get(S[r["season"]]))}{"".join(" · "+I(TAGN[t], T.TAG.get(TAGN[t])) for t in r["tags"] if t != "spartiti")}</p>{note}{tl}{cr}{vids}<div class="btns">{btns}</div></div></div></dialog>'
    dialogs_html = "".join(dlg(r) for r in RELEASES)
    PLACES = [
        ("Parrocchia Santa Maria di Montesanto", "Piazza Montesanto 26, 80135 Napoli", "dove è nato il progetto · parroco: don Maurizio Di Matteo", None),
        ("Parrocchia Nostra Signora del Sacro Cuore", "Via Vincenzo Scala 25, Vomero, Napoli", "parroco: don Michele Madonna", None),
        ("Scuola di Evangelizzazione diocesana", "La Tenda, Parrocchia Immacolata a Taverna Noce, Via Madonnelle 346, Napoli", "ogni venerdì alle 20:30 (avviso di ottobre 2026)", "https://www.instagram.com/scuoladievangelizzazione/"),
    ]
    def place(n, addr, note, ig):
        q = urllib.parse.quote_plus(addr)
        extra = f'<span class="pn">{IU(note)}</span>' if note else ""
        igl = f'<a class="plain" href="{e(ig)}" target="_blank" rel="noopener">Instagram ↗</a>' if ig else ""
        return f'<li><strong>{e(n)}</strong>{extra}<span class="pa">{e(addr)}</span><a class="plain" href="{L["maps"]}{q}" target="_blank" rel="noopener">{IU(TXT["maps"])} ↗</a>{igl}</li>'
    SLAB = dict(it=["Le origini","Lingua e dialetto","I canti e chi li scrive","I musical","M' Shalem","La discografia","Rave 4 Christ","In scena","Luce di speranza"],
      en=["Origins","Language and dialect","The songs and who writes them","The musicals","M' Shalem","The discography","Rave 4 Christ","On stage","Luce di speranza"],
      es=["Los orígenes","Lengua y dialecto","Los cantos y quienes los escriben","Los musicales","M' Shalem","La discografía","Rave 4 Christ","En escena","Luce di speranza"])
    SLINK = dict(it="Potrebbe interessarti", en="You might be interested", es="Podría interesarte")
    for _l in ("it","en","es"):
        TXT["story"][_l][7], TXT["story"][_l][8] = TXT["story"][_l][8], TXT["story"][_l][7]
        SLAB[_l][7], SLAB[_l][8] = SLAB[_l][8], SLAB[_l][7]
    story_html = "".join(f'<div class="tl" lang="{l}"><h2>{e(TXT["story_h"][l])}</h2>' + "".join(f"<details><summary>{e(SLAB[l][k])}</summary><p>{e(t)}</p></details>" for k, t in enumerate(TXT["story"][l])) + f'<p class="sl">{e(SLINK[l])}</p><p class="sl2"><a class="lg" href="https://iossa.me" target="_blank" rel="noopener" aria-label="iossa.me"><img src="/assets/logo-iossa.svg" alt="IOSSA" width="2082" height="1896" loading="lazy"></a><a class="lg" href="https://madredelcantonuovo.musica.ar" target="_blank" rel="noopener" aria-label="Madre del Canto Nuovo · madredelcantonuovo.musica.ar"><img src="/images/logo-mcn.webp" alt="Madre del Canto Nuovo, Casa de Música Tandil" width="300" height="380" loading="lazy"></a></p></div>' for l in ("it","en","es"))
    MENU = [("uscite", ("Ultime uscite","Latest releases","Últimos lanzamientos")),
            ("disco", ("Discografia completa","Full discography","Discografía completa")),
            ("storia", ("La nostra storia","Our story","Nuestra historia")),
            ("instagram", ("Instagram","Instagram","Instagram"))]
    if PAYPAL_URL: MENU.append(("sostieni", ("Sostieni il lavoro","Support the work","Apoyá el trabajo")))
    MENU.append(("dove-trovarci", ("Dove trovarci","Where to find us","Dónde encontrarnos")))
    menu_html = "".join(f'<a href="#{i}" data-t="{i}">' + "".join(f'<span class="tl" lang="{l}">{e(t[k])}</span>' for k, l in enumerate(("it","en","es"))) + '</a>' for i, t in MENU)
    dona_html = ""
    if PAYPAL_URL:
        dona_html = '<section class="dona" id="sostieni">' + "".join(f'<div class="tl" lang="{l}"><h2>{e(DONA[l][0])}</h2><p>{e(DONA[l][1])}</p><p><a class="btn" href="{e(PAYPAL_URL)}" target="_blank" rel="noopener">{e(DONA[l][2])}</a></p><p class="note">{e(DONA_NOTE[l])}</p></div>' for l in ("it","en","es")) + "</section>"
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
<body>{SPRITE}
<header class="top"><a class="brand" href="#top" aria-label="Cantàmmo a Gesù!">Cantàmmo a Gesù!</a>
<a class="pill" href="{L['mail']}">{IU(TXT['contact'])}</a><button class="burger" id="burger" aria-label="Menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button></header>
<nav class="menu" id="menu" hidden>{menu_html}</nav>
<main id="top">
<section class="hero">
<h1 class="sr">{e(TXT['title'])}</h1>
<img class="logo" src="/images/logo.webp" width="1200" height="737" alt="Cantàmmo a Gesù! Musica Cattolica Napoli" fetchpriority="high">
<p class="motto">“{e(TXT['desc'].upper())}”</p>
<div class="about" id="about"><p class="tl" lang="it">{e(TXT['about']['it'])}</p><p class="tl" lang="en">{e(TXT['about']['en'])}</p><p class="tl" lang="es">{e(TXT['about']['es'])}</p></div>
<p class="langs" id="langs" hidden><button data-l="it">IT</button><button data-l="en">EN</button><button data-l="es">ES</button></p>
</section>
<section class="reel" id="uscite">
<h2{IA("ULTIME USCITE")}>ULTIME USCITE</h2>
<div class="reel-track">{reel_html}</div>
<p class="scorenote">{"".join(f'<span class="tl" lang="{l}">{e(SCORE_NOTE[l])}</span>' for l in ("it","en","es"))}</p>
<p class="more"><button id="more" aria-expanded="false" aria-controls="disco">VEDI DISCOGRAFIA COMPLETA</button></p>
<div id="disco" hidden>
<p class="sorts" role="group" aria-label="Ordina"><button data-s="date" aria-pressed="true"{IA("PIÙ RECENTI")}>PIÙ RECENTI</button><button data-s="title" aria-pressed="false">A–Z</button><button data-s="pop" aria-pressed="false"{IA("PIÙ ASCOLTATE")}>PIÙ ASCOLTATE</button><button data-s="season" aria-pressed="false"{IA("TEMPO LITURGICO")}>TEMPO LITURGICO</button></p>
<p class="srch"><input type="search" id="q" autocomplete="off" spellcheck="false" aria-label="Cerca" placeholder="Cerca un brano per nome"></p>
<p class="filters" id="filters" role="group" aria-label="Filtra per tema"><button data-f="" aria-pressed="true"{IA("TUTTI")}>TUTTI</button>{"".join(f'<button data-f="{k}" aria-pressed="false"{(' class="i"' + _at((T.TAG[v][0].upper(), T.TAG[v][1].upper()))) if v in T.TAG else ""}>{e(v.upper())}</button>' for k, v in TAGN.items() if any(k in x["tags"] for x in RELEASES))}</p>
<div class="grid" id="grid" data-sort="date">{grid_html}</div>
<p class="nores" id="nores" hidden>Nessun risultato</p>
</div>
</section>
{dialogs_html}
<section class="story" id="storia">{story_html}</section>
<section class="ig" id="instagram">
<h2>{IU(TXT['ig'])}</h2>
<div class="ig-box">{IG_EMBED}</div>
</section>
{dona_html}
<section class="find" id="dove-trovarci">
<div class="find-grid">
<div class="col">
<h2>{IU(TXT['where'])}</h2>
<h3>{IU(TXT['social'])}</h3>
<p class="socs">{social('youtube','YouTube')}{social('tiktok','TikTok')}{social('instagram','Instagram')}</p>
<h3>{IU(TXT['email'])}</h3>
<p><a class="mail" href="{L['mail']}">CANTAMMOAGESU@GMAIL.COM</a></p>
</div>
<div class="col">
<h3>{IU(TXT['city'])}</h3>
<p>{IU(TXT['city_t'])}</p>
<ul class="places">{places_html}</ul>
</div>
</div>
</section>
</main>
<footer><p>© 2026 Cantàmmo a Gesù! Musica Cattolica Napoli · <a class="ckl" href="/privacy/">Privacy</a></p></footer>
<script src="/assets/lead.js" defer></script>
<script type="application/json" id="lyr">{LYJSON}</script><script>var LYR=JSON.parse(document.getElementById("lyr").textContent);var CL="it",UIT={UIT_JSON};(function(){{var m=document.getElementById("more"),d=document.getElementById("disco"),g=document.getElementById("grid");var bg=document.getElementById("burger"),mn=document.getElementById("menu");function cl(){{mn.hidden=true;bg.setAttribute("aria-expanded","false")}}bg.addEventListener("click",function(){{var o=mn.hidden;mn.hidden=!o;bg.setAttribute("aria-expanded",o)}});mn.addEventListener("click",function(ev){{var a=ev.target.closest("a");if(!a)return;cl();if(a.dataset.t==="disco"){{ev.preventDefault();if(d.hidden)m.click();setTimeout(function(){{d.scrollIntoView({{behavior:"smooth"}})}},50)}}}});var tp=document.querySelector(".top");function sc(){{tp.classList.toggle("scrolled",window.scrollY>40)}}sc();window.addEventListener("scroll",sc,{{passive:true}});document.addEventListener("keydown",function(ev){{if(ev.key==="Escape")cl()}});m.addEventListener("click",function(){{var o=d.hidden;d.hidden=!o;m.setAttribute("aria-expanded",o);m.textContent=UIT[CL][o?"hide":"show"]}});var cs=[].slice.call(g.children);var cf="",qa=document.getElementById("q"),nr=document.getElementById("nores");function nq(x){{return x.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").trim()}}function ap(){{var q=nq(qa.value),n=0;cs.forEach(function(c){{var t=cf===""||(" "+c.dataset.tags+" ").indexOf(" "+cf+" ")>=0,m=q===""||c.dataset.q.indexOf(q)>=0;c.hidden=!(t&&m);c.style.order=q!==""&&c.dataset.nt.indexOf(q)>=0?"0":(q!==""?"1":"");if(!c.hidden)n++}});nr.hidden=n>0}}qa.addEventListener("input",ap);document.getElementById("filters").addEventListener("click",function(ev){{var f=ev.target.dataset&&ev.target.dataset.f;if(f===undefined)return;this.querySelectorAll("button").forEach(function(b){{b.setAttribute("aria-pressed",b.dataset.f===f)}});cf=f;ap()}});d.querySelector(".sorts").addEventListener("click",function(ev){{var k=ev.target.dataset&&ev.target.dataset.s;if(!k)return;d.querySelectorAll(".sorts button").forEach(function(b){{b.setAttribute("aria-pressed",b.dataset.s===k)}});g.dataset.sort=k;cs.sort(function(a,b){{var x=a.dataset,y=b.dataset;if(k==="title")return x.title.localeCompare(y.title,"it");if(k==="pop")return (y.pop-x.pop)||y.date.localeCompare(x.date);if(k==="season")return (x.season-y.season)||y.date.localeCompare(x.date);return y.date.localeCompare(x.date)}});cs.forEach(function(c){{g.appendChild(c)}})}})}})();(function(){{var a=document.getElementById("about"),b=document.getElementById("langs");if(!a)return;var ps=document.querySelectorAll(".tl");function set(l){{ps.forEach(function(p){{p.hidden=p.lang!==l}});CL=l;document.documentElement.lang=l;document.querySelectorAll(".i").forEach(function(s){{if(s.dataset.it===undefined)s.dataset.it=s.textContent;s.textContent=l==="it"?s.dataset.it:(s.dataset[l]||s.dataset.it)}});document.getElementById("more").textContent=UIT[l][document.getElementById("disco").hidden?"show":"hide"];var qq=document.getElementById("q");qq.placeholder=UIT[l].ph;qq.setAttribute("aria-label",UIT[l].ph);document.getElementById("nores").textContent=UIT[l].none;b.querySelectorAll("button").forEach(function(x){{x.setAttribute("aria-pressed",x.dataset.l===l)}})}}var n=(navigator.language||"it").slice(0,2);set(n==="es"||n==="en"?n:"it");b.hidden=false;b.addEventListener("click",function(e){{var l=e.target.dataset&&e.target.dataset.l;if(l)set(l)}})}})();document.querySelectorAll(".cover").forEach(b=>b.addEventListener("click",()=>document.getElementById("d-"+b.dataset.id).showModal()));document.querySelectorAll("dialog").forEach(d=>{{var c=d.querySelector(".card");function go(fn){{if(matchMedia("(prefers-reduced-motion:reduce)").matches){{fn();return}}var a=c.animate([{{transform:"perspective(1200px) rotateY(0)"}},{{transform:"perspective(1200px) rotateY(90deg)"}}],{{duration:170,easing:"ease-in"}});a.onfinish=function(){{fn();c.animate([{{transform:"perspective(1200px) rotateY(-90deg)"}},{{transform:"perspective(1200px) rotateY(0)"}}],{{duration:170,easing:"ease-out"}})}}}}d.addEventListener("click",ev=>{{var k=ev.target.closest(".lk"),bk=ev.target.closest(".bk");if(k){{var y=LYR[k.dataset.ly];go(function(){{var o=c.querySelector(".lb");if(o)o.remove();var b=document.createElement("div");b.className="lb";var h=document.createElement("button");h.className="bk";h.textContent=UIT[CL].back;var t=document.createElement("h3");t.textContent=k.textContent;var s=document.createElement("p");s.className="src";s.textContent=(CL==="en"?y.se:CL==="es"?y.ss:"")||y.src;var x=document.createElement("div");x.className="lt";y.text.split("\\n\\n").forEach(function(st){{var p=document.createElement("p");p.textContent=st;x.appendChild(p)}});b.append(h,t,s,x);c.appendChild(b);c.classList.add("back");d.scrollTop=0}})}}else if(bk){{go(function(){{c.classList.remove("back");d.scrollTop=0}})}}}});d.addEventListener("close",function(){{c.classList.remove("back")}})}});document.querySelectorAll("dialog").forEach(d=>{{d.addEventListener("click",ev=>{{if(ev.target===d||ev.target.classList.contains("x"))d.close()}})}});</script>
</body>
</html>
"""
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    print("ok")

build()
