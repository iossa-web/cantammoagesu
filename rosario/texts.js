"use strict";
/* Testi nelle quattro lingue. Gli insiemi dei misteri: 0 gioia, 1 luce, 2 dolore, 3 gloria */
const ROMAN=['I','II','III','IV','V'];
const T={
it:{lang:'it',
 sets:['Misteri della gioia','Misteri della luce','Misteri del dolore','Misteri della gloria'],
 nth:i=>ROMAN[i]+' Mistero',
 ui:{today:'Di oggi',all:'Tutti i 20 misteri',play:'Prega',pause:'Pausa',resume:'Riprendi',start:'Tocca «Prega» per iniziare',end:'Fine del Rosario',load:'Caricamento…',ann:'Mistero',pn:'Padre Nostro',ave:'Ave Maria',gl:'Gloria al Padre',fa:'Preghiera di Fatima',inv:'Invocazioni',prev:'Indietro',next:'Avanti',pos:'Posizione nella preghiera',what:'Misteri da pregare'},
 m:[["L’annuncio dell’Angelo a Maria","La visita di Maria a Elisabetta","La nascita di Gesù a Betlemme","La presentazione di Gesù al Tempio","Il ritrovamento di Gesù nel Tempio"],
    ["Il battesimo di Gesù al Giordano","Il miracolo di Gesù alle nozze di Cana","L’annuncio del Regno di Dio e l’invito alla conversione","La trasfigurazione di Gesù sul monte Tabor","L’istituzione della Santissima Eucaristia"],
    ["L’agonia di Gesù nell’orto degli ulivi","La flagellazione di Gesù alla colonna","La coronazione di spine di Gesù","La salita di Gesù al Calvario","La crocefissione e morte di Gesù"],
    ["La risurrezione di Gesù","L’ascensione di Gesù al cielo","La discesa dello Spirito Santo a Pentecoste sulla Chiesa nascente","L’assunzione di Maria al cielo","L’incoronazione di Maria, Regina del cielo e della terra"]],
 pn:['Padre nostro','che sei nei cieli','sia santificato il tuo nome','venga il tuo regno','sia fatta la tua volontà','come in cielo così in terra','dacci oggi il nostro pane quotidiano','e rimetti a noi i nostri debiti','come anche noi li rimettiamo ai nostri debitori','e non abbandonarci alla tentazione','ma liberaci dal male'],
 ave:['Ave Maria','piena di grazia','il Signore è con te','Tu sei benedetta fra le donne','e benedetto è il frutto del tuo seno','Gesù','Santa Maria','Madre di Dio','prega per noi peccatori',"adesso e nell'ora della nostra morte",'Amen'],
 gl:['Gloria al Padre','e al Figlio','e allo Spirito Santo',"Com'era in principio",'e ora e sempre','nei secoli dei secoli','Amen'],
 fa:['O Gesù mio','perdona le nostre colpe',"preservaci dal fuoco dell'inferno",'porta in cielo tutte le anime','specialmente le più bisognose della tua misericordia'],
 inv:['O Maria concepita senza peccato','prega per noi che ricorriamo a te','Glorioso San Giuseppe','prega per noi','Santi e Angeli tutti di Dio','pregate per noi','Madre del Canto Nuovo','prega per noi']},
es:{lang:'es',
 sets:['Misterios gozosos','Misterios luminosos','Misterios dolorosos','Misterios gloriosos'],
 nth:i=>ROMAN[i]+' Misterio',
 ui:{today:'De hoy',all:'Los 20 misterios',play:'Rezar',pause:'Pausa',resume:'Continuar',start:'Toca «Rezar» para comenzar',end:'Fin del Rosario',load:'Cargando…',ann:'Misterio',pn:'Padre Nuestro',ave:'Ave María',gl:'Gloria',fa:'Oración de Fátima',inv:'Invocaciones',prev:'Atrás',next:'Adelante',pos:'Posición en la oración',what:'Misterios a rezar'},
 m:[['La Encarnación del Hijo de Dios','La Visitación de Nuestra Señora a su prima Santa Isabel','El Nacimiento del Hijo de Dios en el portal de Belén','La presentación de Jesús en el Templo','El Niño Jesús perdido y hallado en el Templo'],
    ['El Bautismo en el Jordán','Las bodas de Caná','El anuncio del Reino de Dios','La Transfiguración','La institución de la Eucaristía'],
    ['La oración en el Huerto','La flagelación de Jesús atado a la columna','La coronación de espinas','Jesús con la Cruz a cuestas camino del Calvario','La crucifixión y muerte de Jesús'],
    ['La resurrección del Hijo de Dios','La Ascensión del Señor al cielo','La venida del Espíritu Santo','La Asunción de María al cielo','La coronación de María como Reina y Señora de todo lo creado']],
 pn:['Padre nuestro','que estás en el cielo','santificado sea tu Nombre','venga a nosotros tu reino','hágase tu voluntad','en la tierra como en el cielo','Danos hoy nuestro pan de cada día','perdona nuestras ofensas','como también nosotros perdonamos a los que nos ofenden','no nos dejes caer en la tentación','y líbranos del mal'],
 ave:['Dios te salve, María','llena eres de gracia','el Señor es contigo','bendita tú eres entre todas las mujeres','y bendito es el fruto de tu vientre','Jesús','Santa María','Madre de Dios','ruega por nosotros, pecadores','ahora y en la hora de nuestra muerte','Amén'],
 gl:['Gloria al Padre','y al Hijo','y al Espíritu Santo','Como era en el principio','ahora y siempre','por los siglos de los siglos','Amén'],
 fa:['Oh Jesús mío','perdona nuestros pecados','líbranos del fuego del infierno','lleva al cielo a todas las almas','especialmente a las más necesitadas de tu misericordia'],
 inv:['Oh María, sin pecado concebida','ruega por nosotros, que recurrimos a ti','Glorioso San José','ruega por nosotros','Santos y Ángeles todos de Dios','rueguen por nosotros','Madre del Canto Nuevo','ruega por nosotros']},
en:{lang:'en',
 sets:['Joyful Mysteries','Luminous Mysteries','Sorrowful Mysteries','Glorious Mysteries'],
 nth:i=>['First','Second','Third','Fourth','Fifth'][i]+' Mystery',
 ui:{today:'Today',all:'All 20 mysteries',play:'Pray',pause:'Pause',resume:'Resume',start:'Tap “Pray” to begin',end:'End of the Rosary',load:'Loading…',ann:'Mystery',pn:'Our Father',ave:'Hail Mary',gl:'Glory Be',fa:'Fatima Prayer',inv:'Invocations',prev:'Back',next:'Forward',pos:'Position in the prayer',what:'Mysteries to pray'},
 m:[['The Annunciation','The Visitation','The Nativity','The Presentation','The Finding of Jesus in the Temple'],
    ['The Baptism in the Jordan','The Wedding at Cana','The Proclamation of the Kingdom','The Transfiguration','The Institution of the Eucharist'],
    ['The Agony in the Garden','The Scourging at the Pillar','The Crowning with Thorns','The Carrying of the Cross','The Crucifixion'],
    ['The Resurrection','The Ascension','The Descent of the Holy Spirit','The Assumption of the Blessed Virgin Mary','The Coronation of the Blessed Virgin Mary']],
 pn:['Our Father','who art in heaven','hallowed be thy name','thy kingdom come','thy will be done','on earth as it is in heaven','Give us this day our daily bread','and forgive us our trespasses','as we forgive those who trespass against us','and lead us not into temptation','but deliver us from evil'],
 ave:['Hail Mary','full of grace','the Lord is with thee','Blessed art thou among women','and blessed is the fruit of thy womb','Jesus','Holy Mary','Mother of God','pray for us sinners','now and at the hour of our death','Amen'],
 gl:['Glory be to the Father','and to the Son','and to the Holy Spirit','As it was in the beginning','is now, and ever shall be','world without end','Amen'],
 fa:['O my Jesus','forgive us our sins','save us from the fires of hell','lead all souls to Heaven','especially those who have most need of your mercy'],
 inv:['O Mary, conceived without sin','pray for us who have recourse to thee','Glorious Saint Joseph','pray for us','All holy Saints and Angels of God','pray for us','Mother of the New Song','pray for us']},
pt:{lang:'pt-BR',
 sets:['Mistérios gozosos','Mistérios luminosos','Mistérios dolorosos','Mistérios gloriosos'],
 nth:i=>ROMAN[i]+' Mistério',
 ui:{today:'De hoje',all:'Os 20 mistérios',play:'Rezar',pause:'Pausa',resume:'Continuar',start:'Toque em «Rezar» para começar',end:'Fim do Rosário',load:'Carregando…',ann:'Mistério',pn:'Pai Nosso',ave:'Ave Maria',gl:'Glória ao Pai',fa:'Oração de Fátima',inv:'Invocações',prev:'Voltar',next:'Avançar',pos:'Posição na oração',what:'Mistérios a rezar'},
 m:[['Anunciação a Maria','Visitação de Nossa Senhora a sua prima Isabel','Nascimento de Jesus','Apresentação do Menino Jesus no Templo','Perda e encontro do Menino Jesus no Templo'],
    ['Batismo de Jesus no rio Jordão','Auto-revelação de Jesus nas Bodas de Caná','Anúncio do Reino de Deus','Transfiguração de Jesus','Instituição da Eucaristia'],
    ['Agonia de Jesus no Horto','Flagelação de Jesus','Coroação de Espinhos','Jesus carregando a cruz no caminho do Calvário','Crucifixão e morte de Jesus'],
    ['Ressurreição de Jesus','Ascensão de Jesus ao Céu','Vinda do Espírito Santo sobre os Apóstolos','Assunção de Nossa Senhora ao Céu','Coroação de Nossa Senhora como Rainha do Céu e da Terra']],
 pn:['Pai nosso','que estais nos céus','santificado seja o vosso nome','venha a nós o vosso reino','seja feita a vossa vontade','assim na terra como no céu','O pão nosso de cada dia nos dai hoje','perdoai-nos as nossas ofensas','assim como nós perdoamos a quem nos tem ofendido','e não nos deixeis cair em tentação','mas livrai-nos do mal'],
 ave:['Ave Maria','cheia de graça','o Senhor é convosco','Bendita sois vós entre as mulheres','e bendito é o fruto do vosso ventre','Jesus','Santa Maria','Mãe de Deus','rogai por nós, pecadores','agora e na hora da nossa morte','Amém'],
 gl:['Glória ao Pai','e ao Filho','e ao Espírito Santo','Como era no princípio','agora e sempre','Amém'],
 fa:['Ó meu Jesus','perdoai-nos','livrai-nos do fogo do inferno','levai as almas todas para o céu','e socorrei principalmente as que mais precisarem'],
 inv:['Ó Maria concebida sem pecado','rogai por nós que recorremos a vós','Glorioso São José','rogai por nós','Santos e Anjos todos de Deus','rogai por nós','Mãe do Canto Novo','rogai por nós']}
};

Object.assign(T.it.ui,{"sign": "Segno della Croce", "title": "Il Santo Rosario", "askq": "Vuoi pregare per un’intenzione particolare?", "write": "Scrivi la tua intenzione", "yes": "Prega con questa intenzione", "no": "Senza intenzione", "del": "Cancella", "speed": "Velocità"});T.it.sign=["Nel Nome del Padre", "e del Figlio", "e dello Spirito Santo"];
Object.assign(T.es.ui,{"sign": "Señal de la Cruz", "title": "El Santo Rosario", "askq": "¿Quieres rezar por una intención en particular?", "write": "Escribe tu intención", "yes": "Rezar con esta intención", "no": "Sin intención", "del": "Borrar", "speed": "Velocidad"});T.es.sign=["En el nombre del Padre", "y del Hijo", "y del Espíritu Santo"];
Object.assign(T.en.ui,{"sign": "Sign of the Cross", "title": "The Holy Rosary", "askq": "Would you like to pray for a particular intention?", "write": "Write your intention", "yes": "Pray with this intention", "no": "Without an intention", "del": "Delete", "speed": "Speed"});T.en.sign=["In the name of the Father", "and of the Son", "and of the Holy Spirit"];
Object.assign(T.pt.ui,{"sign": "Sinal da Cruz", "title": "O Santo Rosário", "askq": "Você quer rezar por uma intenção especial?", "write": "Escreva a sua intenção", "yes": "Rezar com esta intenção", "no": "Sem intenção", "del": "Apagar", "speed": "Velocidade"});T.pt.sign=["Em nome do Pai", "e do Filho", "e do Espírito Santo"];
Object.assign(T.it.ui,{"settings": "Impostazioni", "asksame": "Vuoi pregare per le stesse intenzioni?", "same": "Le stesse", "other": "Altre"});
Object.assign(T.es.ui,{"settings": "Ajustes", "asksame": "¿Quieres rezar por las mismas intenciones?", "same": "Las mismas", "other": "Otras"});
Object.assign(T.en.ui,{"settings": "Settings", "asksame": "Would you like to pray for the same intentions?", "same": "The same", "other": "Others"});
Object.assign(T.pt.ui,{"settings": "Configurações", "asksame": "Você quer rezar pelas mesmas intenções?", "same": "As mesmas", "other": "Outras"});
T.it.opt={"langs": ["Italiano", "Inglese", "Spagnolo", "Portoghese", "Latino"], "labels": ["Lingua", "Misteri", "Velocità", "Versione"], "versions": ["Versione completa", "Versione lunga (20 min)", "Versione breve (15 min)", "Novena a Maria che scioglie i nodi"]};
T.en.opt={"langs": ["Italian", "English", "Spanish", "Portuguese", "Latin"], "labels": ["Language", "Mysteries", "Speed", "Version"], "versions": ["Full version", "Long version (20 min)", "Short version (15 min)", "Novena to Mary, Undoer of Knots"]};
T.es.opt={"langs": ["Italiano", "Inglés", "Español", "Portugués", "Latín"], "labels": ["Idioma", "Misterios", "Velocidad", "Versión"], "versions": ["Versión completa", "Versión larga (20 min)", "Versión breve (15 min)", "Novena a María que desata los nudos"]};
T.pt.opt={"langs": ["Italiano", "Inglês", "Espanhol", "Português", "Latim"], "labels": ["Idioma", "Mistérios", "Velocidade", "Versão"], "versions": ["Versão completa", "Versão longa (20 min)", "Versão breve (15 min)", "Novena a Nossa Senhora Desatadora dos Nós"]};
T.la={"lang": "la", "sets": ["Mysteria gaudiosa", "Mysteria luminosa", "Mysteria dolorosa", "Mysteria gloriosa"], "m": [["Quem, Virgo, concepisti", "Quem visitando Elisabeth portasti", "Quem, Virgo, genuisti", "Quem in templo praesentasti", "Quem in templo invenisti"], ["Qui apud Iordanem baptizatus est", "Qui ipsum revelavit apud Canense matrimonium", "Qui Regnum Dei annuntiavit", "Qui transfiguratus est", "Qui Eucharistiam instituit"], ["Qui pro nobis sanguinem sudavit", "Qui pro nobis flagellatus est", "Qui pro nobis spinis coronatus est", "Qui pro nobis crucem baiulavit", "Qui pro nobis crucifixus est"], ["Qui resurrexit a mortuis", "Qui in caelum ascendit", "Qui Spiritum Sanctum misit", "Qui te assumpsit", "Qui te in caelis coronavit"]], "sign": ["In nómine Patris", "et Fílii", "et Spíritus Sancti"], "pn": ["Pater noster", "qui es in cælis", "sanctificétur Nomen Tuum", "advéniat Regnum Tuum", "fiat volúntas Tua", "sicut in cælo, et in terra", "Panem nostrum cotidiánum da nobis hódie", "et dimítte nobis débita nostra", "sicut et nos dimíttimus debitóribus nostris", "et ne nos indúcas in tentatiónem", "sed líbera nos a Malo"], "ave": ["Ave, Maria", "grátia plena", "Dóminus tecum", "Benedícta tu in muliéribus", "et benedíctus fructus ventris tui", "Iesus", "Sancta María", "Mater Dei", "ora pro nobis peccatóribus", "nunc et in hora mortis nostræ", "Amen"], "gl": ["Glória Patri", "et Fílio", "et Spirítui Sancto", "Sicut erat in princípio", "et nunc et semper", "et in sæcula sæculórum", "Amen"], "fa": ["O mi Iesu", "dimitte nobis debita nostra", "libera nos ab igne inferni", "conduc in cælum omnes animas", "præsertim illas quæ maxime indigent misericordia tua"], "inv": ["O Maria sine labe concepta", "ora pro nobis qui ad te confugimus", "Gloriose Sancte Ioseph", "ora pro nobis", "Omnes Sancti et Angeli Dei", "orate pro nobis", "Mater Cantici Novi", "ora pro nobis"]};
T.la.nth=i=>ROMAN[i]+' Mysterium';
T.la.ui=T.it.ui;

/* Titoli dei misteri: Compendio del Catechismo, appendice (vatican.va). Ordine: gioia, luce, dolore, gloria */
T.it.m=[["L’annuncio dell’Angelo a Maria","La visita di Maria a Elisabetta","La nascita di Gesù a Betlemme","La presentazione di Gesù al Tempio","Il ritrovamento di Gesù nel Tempio"],
    ["Il battesimo di Gesù al Giordano","Il miracolo di Gesù alle nozze di Cana","L’annuncio del Regno di Dio e l’invito alla conversione","La trasfigurazione di Gesù sul monte Tabor","L’istituzione della Santissima Eucaristia"],
    ["L’agonia di Gesù nell’orto degli ulivi","La flagellazione di Gesù alla colonna","La coronazione di spine di Gesù","La salita di Gesù al Calvario","La crocefissione e morte di Gesù"],
    ["La risurrezione di Gesù","L’ascensione di Gesù al cielo","La discesa dello Spirito Santo a Pentecoste sulla Chiesa nascente","L’assunzione di Maria al cielo","L’incoronazione di Maria, Regina del cielo e della terra"]];
T.es.m=[["La encarnación del Hijo de Dios","La visitación de Nuestra Señora a su prima Santa Isabel","El nacimiento del Hijo de Dios","La presentación de Jesús en el templo","El Niño Jesús perdido y hallado en el templo"],
["El Bautismo de Jesús en el Jordán","La autorrevelación de Jesús en las bodas de Caná","El anuncio del Reino de Dios invitando a la conversión","La Transfiguración","La institución de la Eucaristía"],
["La oración de Jesús en el Huerto","La flagelación del Señor","La coronación de espinas","Jesús con la Cruz a cuestas camino del Calvario","La crucifixión y muerte de Nuestro Señor"],
["La resurrección del Hijo de Dios","La ascensión del Señor a los cielos","La venida del Espíritu Santo sobre los Apóstoles","La asunción de Nuestra Señora a los cielos","La coronación de la Santísima Virgen como Reina de cielos y tierra"]];
T.en.m=[["The Annunciation","The Visitation","The Nativity","The Presentation","The Finding in the Temple"],
["The Baptism of Jesus","The Wedding Feast of Cana","The Proclamation of the Kingdom, with the call to Conversion","The Transfiguration","The Institution of the Eucharist"],
["The Agony in the Garden","The Scourging at the Pillar","The Crowning with Thorns","The Carrying of the Cross","The Crucifixion"],
["The Resurrection","The Ascension","The Descent of the Holy Spirit","The Assumption","The Coronation of Mary Queen of Heaven and Earth"]];
T.pt.m=[["A anunciação do Anjo à Virgem Maria","A visita de Maria a Santa Isabel","O nascimento de Jesus em Belém","A apresentação de Jesus no Templo","A perda e encontro de Jesus no Templo"],
["O batismo de Jesus no Jordão","A auto-revelação de Jesus nas bodas de Caná","O anúncio do Reino e o convite à conversão","A transfiguração de Jesus no Tabor","A instituição da Eucaristia"],
["Agonia de Jesus no Horto das Oliveiras","Flagelação de Jesus, preso à coluna","Coroação de espinhos","Jesus carrega a cruz a caminho do Calvário","Jesus é crucificado e morre na cruz"],
["A ressurreição de Jesus","A ascensão de Jesus ao céu","A descida do Espírito Santo","A assunção da Santíssima Virgem ao céu","A coroação de Nossa Senhora como Rainha do céu e da terra"]];
T.la.m=[["Annuntiátio","Visitátio","Natívitas","Præsentátio","Invéntio in Templo"],
["Baptísma apud Iordánem","Autorevelátio apud Cananénse matrimónium","Regni Dei proclamátio coniúncta cum invitaménto ad conversiónem","Transfigurátio","Eucharístiæ Institútio"],
["Agonía in Hortu","Flagellátio","Coronátio Spinis","Baiulátio Crucis","Crucifíxio et Mors"],
["Resurréctio","Ascénsio","Descénsus Spíritus Sancti","Assúmptio","Coronátio in Cælo"]];
/* Fatima, portoghese: testo del Santuario (fatima.pt) */
T.pt.fa=["Ó meu Jesus","perdoai-nos","livrai-nos do fogo do inferno","levai as almas todas para o céu","principalmente as que mais precisarem"];
