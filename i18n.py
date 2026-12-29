# Traduzioni EN/ES dell'interfaccia e dei testi descrittivi. Titoli, nomi, testi delle canzoni e PDF restano invariati.
import re

SEASON = {
 "Avvento e Natale": ("Advent and Christmas", "Adviento y Navidad"),
 "Quaresima": ("Lent", "Cuaresma"),
 "San Giuseppe": ("Saint Joseph", "San José"),
 "Settimana Santa": ("Holy Week", "Semana Santa"),
 "Pasqua": ("Easter", "Pascua"),
 "Pentecoste": ("Pentecost", "Pentecostés"),
 "Tempo Ordinario": ("Ordinary Time", "Tiempo Ordinario"),
}
KIND = {"Singolo": ("Single", "Sencillo"), "EP": ("EP", "EP"), "Album": ("Album", "Álbum"), "Inedito": ("Unreleased", "Inédito")}
TAG = {
 "Maria": ("Mary", "María"), "Liturgia": ("Liturgy", "Liturgia"), "Matrimonio": ("Marriage", "Matrimonio"),
 "Musical": ("Musical", "Musical"), "Santi": ("Saints", "Santos"),
 "Eucaristia e comunione": ("Eucharist and communion", "Eucaristía y comunión"),
 "Animazione": ("Animation songs", "Animación"), "Adorazione": ("Adoration", "Adoración"),
 "Accordi e spartiti": ("Chords and scores", "Acordes y partituras"),
}
UI = {
 "ULTIME USCITE": ("LATEST RELEASES", "ÚLTIMOS LANZAMIENTOS"),
 "VEDI DISCOGRAFIA COMPLETA": ("SEE FULL DISCOGRAPHY", "VER DISCOGRAFÍA COMPLETA"),
 "NASCONDI DISCOGRAFIA": ("HIDE DISCOGRAPHY", "OCULTAR DISCOGRAFÍA"),
 "PIÙ RECENTI": ("NEWEST", "MÁS RECIENTES"),
 "A–Z": ("A–Z", "A–Z"),
 "PIÙ ASCOLTATE": ("MOST PLAYED", "MÁS ESCUCHADAS"),
 "TEMPO LITURGICO": ("LITURGICAL SEASON", "TIEMPO LITÚRGICO"),
 "TUTTI": ("ALL", "TODOS"),
 "CONTATTACI": ("CONTACT US", "CONTACTANOS"),
 "DOVE TROVARCI": ("WHERE TO FIND US", "DÓNDE ENCONTRARNOS"),
 "SUI SOCIAL": ("ON SOCIAL MEDIA", "EN LAS REDES"),
 "EMAIL": ("EMAIL", "EMAIL"),
 "DOVE CI TROVI A NAPOLI": ("WHERE TO FIND US IN NAPLES", "DÓNDE ENCONTRARNOS EN NÁPOLES"),
 "Il progetto è nato nella parrocchia di Santa Maria di Montesanto. Oggi i giovani di Cantàmmo a Gesù! operano in più parrocchie.":
   ("The project was born in the parish of Santa Maria di Montesanto. Today the young people of Cantàmmo a Gesù! serve in several parishes.",
    "El proyecto nació en la parroquia de Santa Maria di Montesanto. Hoy los jóvenes de Cantàmmo a Gesù! sirven en varias parroquias."),
 "Apri in Maps": ("Open in Maps", "Abrir en Maps"),
 "DAL NOSTRO INSTAGRAM": ("FROM OUR INSTAGRAM", "DE NUESTRO INSTAGRAM"),
 "Crediti": ("Credits", "Créditos"),
 "Tracklist": ("Tracklist", "Lista de temas"),
 "Guarda su YouTube": ("Watch on YouTube", "Ver en YouTube"),
 "dove è nato il progetto · parroco: don Maurizio Di Matteo": ("where the project was born · parish priest: don Maurizio Di Matteo", "donde nació el proyecto · párroco: don Maurizio Di Matteo"),
 "parroco: don Michele Madonna": ("parish priest: don Michele Madonna", "párroco: don Michele Madonna"),
 "ogni venerdì alle 20:30 (avviso di ottobre 2026)": ("every Friday at 8:30 pm (notice of October 2026)", "todos los viernes a las 20:30 (aviso de octubre de 2026)"),
 "Video ufficiale · Domenica delle Palme · The Chosen": ("Official video · Palm Sunday · The Chosen", "Video oficial · Domingo de Ramos · The Chosen"),
 "Coreografia folklore · Domenica delle Palme": ("Folk choreography · Palm Sunday", "Coreografía folklórica · Domingo de Ramos"),
 "Via Crucis vivente completa": ("Complete living Way of the Cross", "Vía Crucis viviente completo"),
 "Misteri della gioia": ("Joyful Mysteries", "Misterios gozosos"),
 "Misteri della luce": ("Luminous Mysteries", "Misterios luminosos"),
 "Misteri della gloria": ("Glorious Mysteries", "Misterios gloriosos"),
 "Misteri del dolore": ("Sorrowful Mysteries", "Misterios dolorosos"),
}
UIJS = {
 "it": {"show": "VEDI DISCOGRAFIA COMPLETA", "hide": "NASCONDI DISCOGRAFIA", "back": "\u2190 Indietro", "ph": "Cerca un brano per nome", "none": "Nessun risultato"},
 "en": {"show": "SEE FULL DISCOGRAPHY", "hide": "HIDE DISCOGRAPHY", "back": "\u2190 Back", "ph": "Search a song by name", "none": "No results"},
 "es": {"show": "VER DISCOGRAFÍA COMPLETA", "hide": "OCULTAR DISCOGRAFÍA", "back": "\u2190 Volver", "ph": "Buscar un tema por nombre", "none": "Sin resultados"},
}
def ui(s):
    return UI.get(s)

# etichette dei pulsanti dei file
FILE = {
 "TESTO E ACCORDI": ("LYRICS AND CHORDS", "LETRA Y ACORDES"),
 "TESTI E ACCORDI": ("LYRICS AND CHORDS", "LETRAS Y ACORDES"),
 "TESTO E ACCORDI (IT)": ("LYRICS AND CHORDS (IT)", "LETRA Y ACORDES (IT)"),
 "ACCORDI SEMPLIFICATI": ("SIMPLIFIED CHORDS", "ACORDES SIMPLIFICADOS"),
 "LIBRETTO": ("BOOKLET", "LIBRETO"),
 "PARTITURA COMPLETA": ("FULL SCORE", "PARTITURA COMPLETA"),
 "PARTITURA PIANO E VOCE": ("PIANO AND VOICE SCORE", "PARTITURA PARA PIANO Y VOZ"),
 "PARTE CORALE": ("CHOIR PART", "PARTE CORAL"),
 "SPARTITO": ("SCORE", "PARTITURA"),
}
def file_label(l):
    if l in FILE: return FILE[l]
    if " · " in l:
        a, b = l.rsplit(" · ", 1)
        if b in FILE: return (a + " · " + FILE[b][0], a + " · " + FILE[b][1])
    return None

# descrizioni e note (titoli, nomi e riferimenti biblici invariati)
DESC = {
"dime-palabra": ("Spanish version of a song by Riccardo Sansone, inspired by Mt 8:8. A project of Iossa with Jonatan Narváez.", "Versión en español de un canto de Riccardo Sansone, inspirado en Mt 8,8. Proyecto de Iossa con Jonatan Narváez."),
"voce-maria": ("Marian song by Paolo Bisonni and Roberta Torresi, in the version by Iossa and Jonatan Narváez.", "Canto mariano de Paolo Bisonni y Roberta Torresi, en la versión de Iossa y Jonatan Narváez."),
"pescador": ("A song on Jesus’ call to follow him, leaving one’s boat to be an instrument of his love. Iossa and Jonatan Narváez, released on 30 July 2026.", "Un canto sobre la llamada de Jesús a seguirlo, dejando la propia barca para ser instrumento de su amor. Iossa y Jonatan Narváez, publicado el 30 de julio de 2026."),
"mshalem-jonatan": ("Spanish version of M' Shalem (Todo se cumple en Ti) by Iossa and Jonatan Narváez, released on 6 March 2026.", "Versión en español de M' Shalem (Todo se cumple en Ti) de Iossa y Jonatan Narváez, publicada el 6 de marzo de 2026."),
"nasce": ("Italian cover of «God Is On The Move». Unreleased recording, never officially published, made before the name Cantàmmo a Gesù! existed for the children’s choir of the parish of S. Maria di Montesanto. Available only on YouTube, since 16 December 2024.", "Versión en italiano de «God Is On The Move». Grabación inédita, nunca publicada oficialmente, hecha antes de que existiera el nombre Cantàmmo a Gesù! para el coro de niños de la parroquia de S. Maria di Montesanto. Disponible solo en YouTube, desde el 16 de diciembre de 2024."),
"ardsc": ("Single by Dylan and Antonio Agata, released on 7 August 2025.", "Sencillo de Dylan y Antonio Agata, publicado el 7 de agosto de 2025."),
"misteri": ("Compilation of songs to pray the 20 mysteries of the Rosary, with a specific song for each.", "Recopilación de canciones para rezar los 20 misterios del Rosario, con un tema específico para cada uno."),
"madre": ("Single by Iossa, who wrote, produced and performs it. The song is also included in the album I Misteri del Rosario.", "Sencillo de Iossa, que es autor, productor e intérprete. El tema también está en el álbum I Misteri del Rosario."),
"canto-santi": ("Iossa’s adaptation of a song by Adam Agee, Jared Anderson, Mark Stuart and Seth Mosley.", "Adaptación de Iossa de un tema de Adam Agee, Jared Anderson, Mark Stuart y Seth Mosley."),
"porta": ("Live concert recorded on 7 January 2025 in the Basilica of San Mauro in Casoria (Naples), with band and string quartet. Sixteen songs from the repertoire. Keyboards and arrangements for band and strings: maestro Ciro Cino. Presented by Son Music Live.", "Concierto en vivo grabado el 7 de enero de 2025 en la Basílica de San Mauro, en Casoria (Nápoles), con banda y cuarteto de cuerdas. Dieciséis temas del repertorio. Teclados y arreglos para banda y cuerdas: maestro Ciro Cino. Presentado por Son Music Live."),
"gesu-vivo": ("Neapolitan gospel: adaptation of «Jesus Is Alive» by Ron Kenoly, by Iossa and Valerio Zizolfi. Inspired by Lk 24:5-6.", "Gospel napolitano: adaptación de «Jesus Is Alive» de Ron Kenoly, de Iossa y Valerio Zizolfi. Se inspira en Lc 24,5-6."),
"letizia": ("Inspired by the spirit of the Daughters of Our Lady of the Eucharist, founded by Mother Letizia Zagari: loving Jesus in the Eucharist with the eyes of Mary. Vocals by Chiara Zizolfi.", "Inspirado en el espíritu de las Hijas de Nuestra Señora de la Eucaristía, fundadas por la Madre Letizia Zagari: amar a Jesús Eucaristía con los ojos de María. Voz de Chiara Zizolfi."),
"alleluia": ("Alleluia (Loda il Signore) in three versions: Italian, English (Praise the Lord) and Spanish (Alaba al Señor).", "Alleluia (Loda il Signore) en tres versiones: italiano, inglés (Praise the Lord) y español (Alaba al Señor)."),
"ce-liberta": ("Italian version of «Hay Libertad» by Art Aguilera, adapted by Dylan Varriale. Inspired by 2 Cor 3:17.", "Versión en italiano de «Hay Libertad» de Art Aguilera, adaptada por Dylan Varriale. Se inspira en 2Cor 3,17."),
"alleluia-messa": ("EP with the songs for Mass: Alleluia (Loda il Signore), Signore pietà, Padre nostro, Agnello di Dio.", "EP con los cantos para la Misa: Alleluia (Loda il Signore), Signore pietà, Padre nostro, Agnello di Dio."),
"ti-faro": ("Album on the sacrament of marriage, with songs for the moments of the celebration. The title comes from Hos 2:21. The Ave Maria on the album is the Latin Bach and Gounod version, different from Iossa’s original Ave Maria released as a single.", "Álbum sobre el sacramento del matrimonio, con cantos para los momentos de la celebración. El título viene de Os 2,21. El Ave Maria del álbum es la versión en latín de Bach y Gounod, distinta del Ave Maria original de Iossa publicado como sencillo."),
"famiglia": ("Inspired by Mt 7:24: building one’s house on rock. At weddings it is suggested as an offertory and communion song. The EP also includes Per un breve istante, Vieni dal Libano and M' Shalem (Acoustic).", "Se inspira en Mt 7,24: construir la propia casa sobre roca. En las bodas se sugiere como canto de ofertorio y de comunión. El EP incluye también Per un breve istante, Vieni dal Libano y M' Shalem (Acoustic)."),
"breve-istante": ("Inspired by Is 54:7-8.10; 61:10; 62:4-5. The video uses scenes from The Chosen. At weddings it is suggested as a communion song. The EP also includes Vieni dal Libano and M' Shalem (Acoustic).", "Se inspira en Is 54,7-8.10; 61,10; 62,4-5. El video usa escenas de The Chosen. En las bodas se sugiere como canto de comunión. El EP incluye también Vieni dal Libano y M' Shalem (Acoustic)."),
"libano": ("Song by Kiko Argüello from the Song of Songs (Song 3:4), arranged by Iossa; vocals by Chiara Granato. At weddings it accompanies the bride’s entrance in place of the wedding march.", "Canto de Kiko Argüello del Cantar de los Cantares (Ct 3,4), arreglado por Iossa; voz de Chiara Granato. En las bodas acompaña la entrada de la novia en lugar de la marcha nupcial."),
"mshalem-acustica": ("Acoustic version of M' Shalem (Jn 19:30), with Dylan Varriale on guitar.", "Versión acústica de M' Shalem (Jn 19,30), con la guitarra de Dylan Varriale."),
"prezioso": ("Single by Dylan Varriale, inspired by Is 43:1-4. With karaoke version and Worship Version.", "Sencillo de Dylan Varriale, inspirado en Is 43,1-4. Con versión karaoke y Worship Version."),
"dio-sei-qui": ("Debut EP by Francesco De Vita. The main song is inspired by Ps 46:5-6.", "EP debut de Francesco De Vita. El tema principal se inspira en Sal 46,5-6."),
"fornace": ("Inspired by don Michele Madonna, completed with the young people. Inspired by Daniel 3.", "Inspiración de don Michele Madonna, completada con los jóvenes. Se inspira en Daniel 3."),
"andate": ("Theme song of the Diocesan School of Evangelization of Naples. Vocals by Chiara Granato. Includes the Rave 4 Christ Remix.", "Tema musical de la Escuela de Evangelización Diocesana de Nápoles. Voz de Chiara Granato. Incluye el Rave 4 Christ Remix."),
"salto": ("Mini album of animation songs, for youth groups, summer camps and moments of celebration.", "Mini álbum de cantos de animación, para oratorios, campamentos de verano y momentos de fiesta."),
"soffia": ("Reworking of the hymn to the Holy Spirit by the duo Propiedad de Cristo, in Italian and Spanish. The Italian adaptation has been part of the repertoire of the parish of S. Maria di Montesanto for years.", "Nueva versión del himno al Espíritu Santo del dúo Propiedad de Cristo, en italiano y en español. La adaptación italiana forma parte desde hace años del repertorio de la parroquia de S. Maria di Montesanto."),
"ave-maria": ("Iossa’s original Ave Maria, released as a single. It is not the Latin Bach and Gounod version, which is on the album Ti farò mia sposa.", "Ave Maria original de Iossa, publicada como sencillo. No es la versión en latín de Bach y Gounod, que está en el álbum Ti farò mia sposa."),
"mshalem-musical": ("The Way of the Cross set entirely to music, inspired by Scripture, tradition and liturgy: 21 songs. It was born from the living Way of the Cross of Montesanto; the full video is on YouTube.", "La Vía Crucis completamente musicalizada, inspirada en las Escrituras, la tradición y la liturgia: 21 temas. Nace de la Vía Crucis viviente de Montesanto; el video completo está en YouTube."),
"tocame": ("Spanish version of Toccami, by Dylan Varriale. Jn 5:11.", "Versión en español de Toccami, de Dylan Varriale. Jn 5,11."),
"rallegrati": ("Double album with the soundtrack of the musical on the living nativity scene of S. Maria di Montesanto: 11 songs plus the karaoke backing tracks.", "Álbum doble con la banda sonora del musical sobre el pesebre viviente de S. Maria di Montesanto: 11 temas más las bases de karaoke."),
"toccami": ("Healing song given to the community by Dylan Varriale, who wrote both lyrics and music. Jn 5:11.", "Canto de sanación regalado a la comunidad por Dylan Varriale, que escribió letra y música. Jn 5,11."),
"montesanto": ("Hymn to Our Lady of Mount Carmel for the patronal feast, born from an ancient hymn found in the parish missal. It blends African, Caribbean, Neapolitan and symphonic musical traditions.", "Himno a la Virgen del Carmen para la fiesta patronal, nacido de un antiguo himno hallado en el misal de la parroquia. Fusiona tradiciones musicales africana, caribeña, napolitana y sinfónica."),
"via-amor": ("Inspired by the words of Saint Carlo Acutis and written in front of Jesus in the Eucharist, for children preparing for first communion and for adults. Written and sung by Chiara Zizolfi.", "Inspirada en las palabras de San Carlo Acutis y escrita ante Jesús Eucaristía, para los niños que se preparan para la primera comunión y para los adultos. Escrita y cantada por Chiara Zizolfi."),
"eternita": ("The text is inspired by Ps 89, Is 43:1-4, Jn 4:14 and Mt 5:14-16. The music video was made by the parish community. It includes a rap section.", "El texto se inspira en Sal 89, Is 43,1-4, Jn 4,14 y Mt 5,14-16. El videoclip fue realizado por la comunidad parroquial. Incluye una parte de rap."),
"bambino": ("Song from the musical Rallégrati!, released as a single before the album. Vocals by Nicola Boccia.", "Tema del musical Rallégrati!, publicado como sencillo antes del álbum. Voz de Nicola Boccia."),
"liberi": ("Lyrics and music by Luigi Grieco and Angelo Iossa. The video thanks don Michele Madonna for the Eucharistic adoration on the beach with the young people (summer 2021).", "Letra y música de Luigi Grieco y Angelo Iossa. El video agradece a don Michele Madonna por la adoración eucarística en la playa con los jóvenes (verano de 2021)."),
"mshalem-en": ("English version of M' Shalem (Jn 19:30), adapted by Iossa.", "Versión en inglés de M' Shalem (Jn 19,30), adaptada por Iossa."),
"mshalem-es": ("Spanish version of M' Shalem (Jn 19:30). Adaptation by A. Iossa, G. Bertuccelli and V. Scarpa.", "Versión en español de M' Shalem (Jn 19,30). Adaptación de A. Iossa, G. Bertuccelli y V. Scarpa."),
"cuore-nuovo": ("Inspired by Ez 36:24-28. Written for the retreat «Vi darò un cuore nuovo» of the Diocesan School of Evangelization on 29 October 2017. Not on Spotify.", "Se inspira en Ez 36,24-28. Escrita para el retiro «Vi darò un cuore nuovo» de la Escuela de Evangelización diocesana del 29 de octubre de 2017. No está en Spotify."),
"cantammo": ("Neapolitan adaptation of «Shout to the Lord» by Darlene Zschech (Hillsong), by Iossa and Valerio Zizolfi. Vocals by Daniela Urciuolo.", "Adaptación en napolitano de «Shout to the Lord» de Darlene Zschech (Hillsong), de Iossa y Valerio Zizolfi. Voz de Daniela Urciuolo."),
"san-giuse": ("Neapolitan translation of «Himno a San José» by José Antonio Poblete, by Iossa and Valerio Zizolfi, with Monica Rosati.", "Traducción al napolitano de «Himno a San José» de José Antonio Poblete, de Iossa y Valerio Zizolfi, con Monica Rosati."),
"vieni-vedi": ("Inspired by Nathanael (Jn 1). With the voices of the street evangelization of the parishes of S. Maria di Montesanto, S. Maria Ogni Bene ai Sette Dolori and S. Liborio alla Carità. Includes a rap in Neapolitan.", "Se inspira en Natanael (Jn 1). Con las voces de la evangelización callejera de las parroquias de S. Maria di Montesanto, S. Maria Ogni Bene ai Sette Dolori y S. Liborio alla Carità. Incluye un rap en napolitano."),
"ammore": ("Also sung by don Michele Madonna, who wrote the lyrics with Iossa.", "Cantado también por don Michele Madonna, que escribió la letra con Iossa."),
"cambia": ("Album by don Riccardo Sansone with Cantàmmo a Gesù!: ten tracks, arranged and produced by Iossa.", "Álbum de don Riccardo Sansone con Cantàmmo a Gesù!: diez temas, arreglados y producidos por Iossa."),
"cielo-aperto": ("Inspired by Lk 3:21-22: a prayer for a new Pentecost for the whole world. Lyrics and music by Valerio Zizolfi, Angelo Iossa and Dylan Varriale.", "Se inspira en Lc 3,21-22: una oración por un nuevo Pentecostés para el mundo entero. Letra y música de Valerio Zizolfi, Angelo Iossa y Dylan Varriale."),
"gesu-mio": ("Born during the lockdown as a spiritual communion. Written by maestro Fabio Trimigno and sung by Iossa, voices only and no instruments.", "Nacido durante el confinamiento como comunión espiritual. Escrito por el maestro Fabio Trimigno y cantado por Iossa, solo voces y ningún instrumento."),
"demo": ("Demo version of the Neapolitan adaptation of «Shout to the Lord»: vocals by Iossa and piano by Marco Trani.", "Versión demo de la adaptación napolitana de «Shout to the Lord»: voz de Iossa y piano de Marco Trani."),
"a-fede": ("From the original «La Fe de Maria» by Son By Four, adapted into Italian and Neapolitan by Nora Scannapieco and Angelo Iossa. Vocals by Adriana Puolo.", "Del original «La Fe de Maria» de Son By Four, adaptado al italiano y al napolitano por Nora Scannapieco y Angelo Iossa. Voz de Adriana Puolo."),
"mshalem": ("M' Shalem means «it is accomplished» (Jn 19:30). It was born from a catechesis by Father Rosario Graziosi in 2017 and from the living Way of the Cross of Montesanto. Lyrics by Iossa, Zizolfi and Diana.", "M' Shalem significa «está cumplido» (Jn 19,30). Nace de una catequesis del padre Rosario Graziosi de 2017 y de la Vía Crucis viviente de Montesanto. Letra de Iossa, Zizolfi y Diana."),
"figlio-di-re": ("The second song released by Cantàmmo a Gesù!. Lyrics by Luigi Grieco, music by Iossa; it contains a rap section in Neapolitan. Official scores free of charge.", "El segundo tema publicado por Cantàmmo a Gesù!. Letra de Luigi Grieco, música de Iossa; incluye una parte de rap en napolitano. Partituras oficiales gratuitas."),
"vieni-signor": ("Theme song of the Missione Popolare 2018 and the project’s first record release.", "Sintonía de la Missione Popolare 2018 y primera publicación discográfica del proyecto."),
"te-la-gloria": ("A song inspired by Revelation 4, where all of heaven proclaims the greatness, holiness and glory of God. Written and produced by Dylan Varriale.", "Un canto inspirado en Apocalipsis 4, donde todo el cielo proclama la grandeza, la santidad y la gloria de Dios. Escrito y producido por Dylan Varriale."),
"sacro-manto": ("A song born while praying the Holy Mantle of Saint Joseph.", "Un canto nacido rezando el Santo Manto de San José."),
"davide": ("Entrance or procession song for Palm Sunday, in Italian and Spanish.", "Canto de entrada o de procesión para el Domingo de Ramos, en italiano y en español."),
}

# etichette dei crediti
LAB = {
 "produzione": ("production", "producción"), "mix e master": ("mix and master", "mezcla y masterización"),
 "musica": ("music", "música"), "testo": ("lyrics", "letra"), "voce": ("vocals", "voz"), "voci": ("vocals", "voces"),
 "voci soliste": ("lead vocals", "voces solistas"), "cori": ("backing vocals", "coros"), "chitarra": ("guitar", "guitarra"),
 "chitarre acustiche ed elettriche": ("acoustic and electric guitars", "guitarras acústicas y eléctricas"),
 "arrangiamento": ("arrangement", "arreglo"), "arrangiamento corale": ("choral arrangement", "arreglo coral"),
 "programmazione": ("programming", "programación"), "pianoforte": ("piano", "piano"), "basso": ("bass", "bajo"),
 "mix": ("mix", "mezcla"), "master": ("master", "masterización"), "artwork": ("artwork", "arte"), "illustrazioni": ("illustrations", "ilustraciones"),
 "riprese": ("filming", "filmación"), "mix e montaggio video": ("mix and video editing", "mezcla y edición de video"),
 "compositore": ("composer", "compositor"), "compositori": ("composers", "compositores"),
 "autore": ("author", "autor"), "autore originale": ("original author", "autor original"), "autrice originale": ("original author", "autora original"), "autori originali": ("original authors", "autores originales"),
 "testo spagnolo": ("Spanish lyrics", "letra en español"), "testo italiano": ("Italian lyrics", "letra en italiano"),
 "adattamento in italiano": ("Italian adaptation", "adaptación al italiano"), "adattamento inglese": ("English adaptation", "adaptación al inglés"), "adattamento spagnolo": ("Spanish adaptation", "adaptación al español"),
 "passi biblici": ("Bible passages", "pasajes bíblicos"), "artisti": ("artists", "artistas"), "band": ("band", "banda"), "lyric video": ("lyric video", "lyric video"),
 "melodia": ("melody", "melodía"), "texto": ("lyrics", "letra"), "adaptación al español": ("Spanish adaptation", "adaptación al español"), "cámaras": ("camera", "cámaras"),
 "mezcla y edición del video": ("mix and video editing", "mezcla y edición del video"),
 "musica e arrangiamento di tutti i brani": ("music and arrangement of all the songs", "música y arreglo de todos los temas"),
 "musica, testo e arrangiamento di tutti i brani": ("music, lyrics and arrangement of all the songs", "música, letra y arreglo de todos los temas"),
 "ave maria originale. musica, testo e arrangiamento": ("original Ave Maria. Music, lyrics and arrangement", "Ave Maria original. Música, letra y arreglo"),
 "testo e musica originali di «god is on the move»": ("original lyrics and music of «God Is On The Move»", "letra y música originales de «God Is On The Move»"),
 "si ispira ad apocalisse 4. regia": ("inspired by Revelation 4. Direction", "inspirado en Apocalipsis 4. Dirección"),
 "voce di uno": None,
}
# parole dentro ai valori dei crediti (minuscole)
VAL = [
 ("voci soliste", "lead vocals", "voces solistas"), ("assistente di produzione", "production assistant", "asistente de producción"),
 ("tecnici del suono", "sound engineers", "técnicos de sonido"), ("disegno a mano", "hand drawing", "dibujo a mano"),
 ("logo e copertina", "logo and cover", "logo y portada"), ("salvo diversa indicazione", "unless otherwise stated", "salvo indicación distinta"),
 ("già pubblicati in precedenza", "previously released", "ya publicados anteriormente"),
 ("crediti come negli altri singoli del ciclo", "credits as in the other singles of the cycle", "créditos como en los demás sencillos del ciclo"),
 ("elenco completo nella descrizione del video su YouTube", "full list in the YouTube video description", "lista completa en la descripción del video de YouTube"),
 ("e molti altri", "and many others", "y muchos otros"), ("e i ragazzi di", "and the young people of", "y los jóvenes de"),
 ("e canto tradizionale africano", "and traditional African song", "y canto tradicional africano"), ("con chitarre", "with guitars", "con guitarras"),
 ("in sei brani", "on six tracks", "en seis temas"), ("nella versione Extended", "in the Extended version", "en la versión Extended"),
 ("versione demo", "demo version", "versión demo"), ("Testo italiano/napoletano", "Italian/Neapolitan lyrics", "Letra en italiano/napolitano"),
 ("Adattamento in spagnolo", "Spanish adaptation", "Adaptación al español"), ("Adattamento e testo italiano", "Italian adaptation and lyrics", "Adaptación y letra en italiano"),
 ("Adattamento italiano", "Italian adaptation", "Adaptación italiana"), ("Testo italiano", "Italian lyrics", "Letra en italiano"),
 ("Autori originali", "Original authors", "Autores originales"), ("salvo", "except", "salvo"), ("adattamento di", "adaptation by", "adaptación de"),
 ("adattamento", "adaptation", "adaptación"), ("coproduzione", "co-production", "coproducción"), ("arrangiamento", "arrangement", "arreglo"),
 ("produzione", "production", "producción"), ("programmazione", "programming", "programación"), ("percussioni", "percussion", "percusión"),
 ("pianoforte", "piano", "piano"), ("tastiere", "keyboards", "teclados"), ("mandolino", "mandolin", "mandolina"), ("flauto", "flute", "flauta"),
 ("violoncello", "cello", "violonchelo"), ("violino", "violin", "violín"), ("archi", "strings", "cuerdas"), ("sax soprano", "soprano sax", "saxo soprano"),
 ("voci", "vocals", "voces"), ("voce", "vocals", "voz"), ("cori", "backing vocals", "coros"), ("chitarra", "guitar", "guitarra"),
 ("basso", "bass", "bajo"), ("musica", "music", "música"), ("testo", "lyrics", "letra"), ("mix e master", "mix and master", "mezcla y masterización"),
 ("mix", "mix", "mezcla"), ("master", "master", "masterización"), ("artwork", "artwork", "arte"), ("autore originale", "original author", "autor original"),
 ("piano", "piano", "piano"),
]
_VALRE = [(re.compile(r"(?<![\wÀ-ÿ])" + re.escape(it) + r"(?![\wÀ-ÿ])"), en, es) for it, en, es in VAL]
_VALRE_CAP = [(re.compile(r"(?:(?<=^)|(?<=[.;:] ))" + re.escape(it[0].upper() + it[1:]) + r"(?![\wÀ-ÿ])"), en[0].upper() + en[1:], es[0].upper() + es[1:]) for it, en, es in VAL]
# frasi intere (crediti senza etichetta)
FULL = {
 "Registrato al Seminario San Carlos Borromeo, Capitán Bermúdez, Santa Fe (Argentina)": ("Recorded at the Seminario San Carlos Borromeo, Capitán Bermúdez, Santa Fe (Argentina)", "Grabado en el Seminario San Carlos Borromeo, Capitán Bermúdez, Santa Fe (Argentina)"),
 "Registrato al Seminario San Carlo Borromeo, Capitán Bermúdez, Santa Fe (Argentina)": ("Recorded at the Seminario San Carlo Borromeo, Capitán Bermúdez, Santa Fe (Argentina)", "Grabado en el Seminario San Carlo Borromeo, Capitán Bermúdez, Santa Fe (Argentina)"),
 "Grabado en el Seminario San Carlos Borromeo, Capitán Bermúdez, Santa Fe (Argentina)": ("Recorded at the Seminario San Carlos Borromeo, Capitán Bermúdez, Santa Fe (Argentina)", None),
 "Registrato nella Basilica di San Mauro, Casoria (NA), il 7 gennaio 2025. Video: Alfredo Di Rubbo (Di Rubbo Studio)": ("Recorded in the Basilica of San Mauro, Casoria (NA), on 7 January 2025. Video: Alfredo Di Rubbo (Di Rubbo Studio)", "Grabado en la Basílica de San Mauro, Casoria (NA), el 7 de enero de 2025. Video: Alfredo Di Rubbo (Di Rubbo Studio)"),
 "Arrangiamento, coproduzione, pianoforte, chitarra, programmazione: Ciro Cino": ("Arrangement, co-production, piano, guitar, programming: Ciro Cino", "Arreglo, coproducción, piano, guitarra, programación: Ciro Cino"),
 "Ave Maria (versione in latino, non l'Ave Maria originale di Iossa): J. S. Bach, Charles Gounod; arrangiamento, voce e programmazione Iossa": ("Ave Maria (Latin version, not Iossa’s original Ave Maria): J. S. Bach, Charles Gounod; arrangement, vocals and programming Iossa", "Ave Maria (versión en latín, no el Ave Maria original de Iossa): J. S. Bach, Charles Gounod; arreglo, voz y programación Iossa"),
 "Si ispira a Is 43,1-4": ("Inspired by Is 43:1-4", "Se inspira en Is 43,1-4"),
 "Si ispira a Ez 36,24-28": ("Inspired by Ez 36:24-28", "Se inspira en Ez 36,24-28"),
 "Si ispira a Natanaele (Gv 1)": ("Inspired by Nathanael (Jn 1)", "Se inspira en Natanael (Jn 1)"),
 "Si ispira a Lc 3,21-22": ("Inspired by Lk 3:21-22", "Se inspira en Lc 3,21-22"),
 "Nata dalla Via Crucis vivente di Montesanto del 2017, su un'idea di Nora Scannapieco e Ida Ausiello": ("Born from the living Way of the Cross of Montesanto in 2017, from an idea by Nora Scannapieco and Ida Ausiello", "Nacida de la Vía Crucis viviente de Montesanto de 2017, a partir de una idea de Nora Scannapieco e Ida Ausiello"),
 "Rap in napoletano ispirato da Antonio Capezzuto": ("Rap in Neapolitan inspired by Antonio Capezzuto", "Rap en napolitano inspirado por Antonio Capezzuto"),
 "Chitarra e basso Stefano Formato; percussioni Simone Formato; cori Chiara Zizolfi, Chiara Granato": ("Guitar and bass Stefano Formato; percussion Simone Formato; backing vocals Chiara Zizolfi, Chiara Granato", "Guitarra y bajo Stefano Formato; percusión Simone Formato; coros Chiara Zizolfi, Chiara Granato"),
 "Basso Giuseppe Ostrowski; chitarra Francesco De Vita": ("Bass Giuseppe Ostrowski; guitar Francesco De Vita", "Bajo Giuseppe Ostrowski; guitarra Francesco De Vita"),
 "Pianoforte Roger Ryan; basso Anthony Crawford": ("Piano Roger Ryan; bass Anthony Crawford", "Piano Roger Ryan; bajo Anthony Crawford"),
 "Chitarra e programmazione Vincenzo Battaglia; pianoforte Ciro Cino; percussioni Daniele De Iulio; basso Corrado Calignano": ("Guitar and programming Vincenzo Battaglia; piano Ciro Cino; percussion Daniele De Iulio; bass Corrado Calignano", "Guitarra y programación Vincenzo Battaglia; piano Ciro Cino; percusión Daniele De Iulio; bajo Corrado Calignano"),
}
def _cap(s): return s[:1].upper() + s[1:]
def _join(sep, l):
    return {" e ": (" and ", " y "), " ed ": (" and ", " y ")}.get(sep, (sep, sep))[0 if l == "en" else 1]
def _label(lab, l):
    i = 0 if l == "en" else 1
    k = lab.strip().lower()
    if k in LAB and LAB[k]: return _cap(LAB[k][i])
    parts = re.split(r"(, | e )", lab)
    toks = parts[0::2]; seps = parts[1::2]
    out = []
    for t in toks:
        v = LAB.get(t.strip().lower())
        if not v: return None
        out.append(v[i])
    s = out[0]
    for sp, t in zip(seps, out[1:]): s += _join(sp, l) + t
    return _cap(s)
def _value(v, l):
    i = 1 if l == "en" else 2
    for rx, en, es in _VALRE_CAP: v = rx.sub(en if l == "en" else es, v)
    for rx, en, es in _VALRE: v = rx.sub(en if l == "en" else es, v)
    v = re.sub(r"(?<=[\wà-ÿ\)]) e (?=[A-ZÀ-Ý])", " and " if l == "en" else " y ", v)
    return v
BOOK_EN = {"Gv": "Jn", "Lc": "Lk", "Ct": "Song", "Os": "Hos", "Ef": "Eph", "Sal": "Ps", "Dn": "Dan", "Ap": "Rev", "Ger": "Jer", "Is": "Is", "Ez": "Ez", "Mt": "Mt", "Mc": "Mk"}
def bible(v, l):
    if l == "en":
        v = re.sub(r"(\d),(\d)", r"\1:\2", v)
        return re.sub(r"\b(" + "|".join(BOOK_EN) + r")\b", lambda m: BOOK_EN[m.group(1)], v)
    return re.sub(r"\bGv\b", "Jn", v)
def credit(c, l):
    """Traduce una riga di crediti, lasciando intatti nomi e titoli."""
    if c in FULL:
        en, es = FULL[c]
        t = en if l == "en" else (es or c)
        return t
    m = re.match(r"^([^:]{1,70}):\s(.*)$", c, re.S)
    if m:
        lab = _label(m.group(1), l)
        val = bible(m.group(2), l) if m.group(1).strip().lower() == "passi biblici" else m.group(2)
        return (lab if lab else m.group(1)) + ": " + _value(val, l)
    return _value(c, l)

# fonti dei testi (riga sotto il titolo nella finestra dei testi)
SRC = [
 ("BOZZA da trascrizione automatica YouTube, DA VERIFICARE", "DRAFT from YouTube automatic transcription, TO BE VERIFIED", "BORRADOR de transcripción automática de YouTube, A VERIFICAR"),
 ("Testo dalla descrizione YouTube di", "Text from the YouTube description by", "Texto de la descripción de YouTube de"),
 ("adattamento italiano", "Italian adaptation", "adaptación italiana"), ("adattamento di", "adaptation by", "adaptación de"),
 ("adattamento", "adaptation", "adaptación"), ("ispirato a", "inspired by", "inspirado en"),
 ("testo liturgico", "liturgical text", "texto litúrgico"), ("Testo liturgico", "Liturgical text", "Texto litúrgico"),
 ("adaptación", "adaptation", "adaptación"), ("traducción", "translation", "traducción"), ("texto en español", "Spanish text", "texto en español"),
]
def src(s, l):
    for it, en, es in SRC:
        if it in s: s = s.replace(it, en if l == "en" else es)
    return s
