# Modifiche al design system — novembre 2026

Il cliente trovava tipografia e testi banali, "da AI". Il sistema precedente funzionava, ma assomigliava a qualsiasi campagna natalizia: titolo serif su fondo panna, tessere attorno. Questa revisione dà alla campagna un'idea sola che la rende riconoscibile e ne ricava tipografia, testi e impaginazione.

Restano invariati: il mosaico di tessere geometriche, gli archi dei portici, i colori del logo, le 16 tessere SVG, Zenzerino in secondo piano, i formati Instagram, i font disponibili in Canva.

## 1. L'idea: il mosaico diventa il calendario

**Cosa:** dal 5 dicembre al 6 gennaio ci sono 33 giorni. Ogni giorno è una casella quadrata con il suo numero, sullo stesso passo delle tessere. L'annuncio mostra tutto il calendario, il programma un mese vero a 7 colonne, il post evento la settimana accanto al giorno aperto nell'arco, la storia "oggi è il 5".

**Perché:** prima il mosaico era decorazione. Ora porta un'informazione (che giorno è, cosa c'è in settimana) e dà alla campagna una forma che nessun altro comune ha. Scorrendo il profilo, il calendario si riempie. L'idea è stata scelta tra più direzioni nella pagina di scelta.

- Nuovo componente **casella**, con cinque stati: spenta (fuori campagna), chiusa (senza evento o non ancora raccontata), con evento, oggi (fondo panna), aperta (l'arco del post del giorno).
- Ogni giorno con evento ha un **colore fisso** in tutti i post: negli esempi il 5 è rosso, il 6 ocra, il 12 verde-loggia, il 13 azzurro e il 20 verde-cupola. Il colore del giorno non coincide mai con il fondo del post.
- La **finestra ad arco** è la casella del giorno che si apre. Contiene il numero, enorme, che esce dal fondo dell'arco come da una porta dei portici. Ha sempre il raggio pari a metà della larghezza e inizia e finisce sulla griglia.
- **La pianta del centro**: nell'annuncio il calendario sta tra la piazza (riga in alto: portici, Loggia, Duomo) e la Livenza (riga in basso: onde e ponte).
- **Tre nuove tessere di Motta**, disegnate a partire dagli edifici del logo: `cupola` (la Loggia), `campanile` (il Duomo) e `ponte` (sulla Livenza). Ora le tessere sono 19, cinque delle quali parlano di Motta.

## 2. Tipografia

| Prima | Dopo | Perché |
|---|---|---|
| DM Serif Display per i titoli | **Bodoni Moda** 800 per i titoli, 900 per i numeri, 500 corsivo per la frase | DM Serif Display è uno dei caratteri più usati di default; da qui l'effetto "già visto". Bodoni Moda è dello stesso genere del lettering "VIVI MOTTA" nel logo (bodoniano ad alto contrasto): campagna e logo parlano con la stessa voce. In nero 900 i numeri ricordano i calendari e i lunari. |
| Archivo 900 per le date (`SAB 5`) | Date come **numeri in Bodoni** dentro le caselle; Archivo 800 maiuscolo solo per la riga "quando e dove" | Il giorno è il protagonista del sistema, quindi ha il carattere più espressivo. |
| Etichetta sopra il titolo ("VIVI MOTTA A NATALE", "Rubrica · …") | Eliminata | Era un riempitivo: il logo nella casella dice già chi parla e il titolo apre il post da solo. |
| `titolo-xl/l/m/s`, `payoff`, `data` | `numero-xl/m/s`, `titolo-l/m`, `frase`, `info`, `etichetta`, `corpo`, `nota` | Gli stili seguono i nuovi ruoli. Valori in `design-system/tokens.json`. |

**Da verificare in Canva:** Bodoni Moda è su Google Fonts, ma non ho potuto controllare il menu font di Canva. Cercalo per nome. Se manca, usa un altro bodoniano gratuito (per esempio Libre Bodoni) e tienilo per tutta la campagna.

## 3. Testi

Regola nuova: il titolo dice **i fatti** dell'evento, non uno slogan sul Natale. Se una frase andrebbe bene per qualunque paese, va riscritta con qualcosa di Motta. In `design-system.md` c'è l'elenco delle parole da evitare.

| Dove | Prima | Dopo |
|---|---|---|
| Post evento / storia | Si accende il Natale | Luci accese, pista aperta |
| Riga data e luogo | Sab 5 dic · In centro | SABATO 5 DICEMBRE · [luogo]: sempre il nome preciso dal programma |
| Storia | OGGI | oggi è il **5** |
| Annuncio | Il programma completo arriva a breve | 33 giorni in centro · Il programma giorno per giorno nei prossimi post |
| Programma | Il programma — DICEMBRE | Dal 5 al 20 dicembre |
| Botteghe, copertina | Questo Natale regala vicino. | Chi c'è dietro le vetrine del centro, una bottega alla volta. |
| Sponsor | Grazie a chi accende il Natale | Il Natale in centro lo firmano loro |
| Caccia | Cercalo nelle vetrine delle botteghe di Motta. | Trovalo qui sopra, poi cercalo nelle vetrine delle botteghe di Motta. |

Gli eventi del programma, i loro nomi e le date sono rimasti quelli degli esempi precedenti. Ho solo riscritto in modo più diretto quello del 5 dicembre.

## 4. Colori

- I fondi ruotano tra `verde-loggia`, `rosso`, `rosa` e `azzurro`. **`panna` non è più un fondo pieno**: vive dentro caselle, archi e riquadri. Il fondo crema con titolo serif è proprio la combinazione che faceva sembrare la campagna generica.
- `azzurro` diventa fondo, per la scheda bottega: un colore del logo in più nel feed.
- `verde-cupola`, il verde acqua del logo, prima quasi assente, ora colora caselle con evento e la tessera `cupola`.
- Testo piccolo su `ocra` e `azzurro`: sempre `inchiostro` per il contrasto.

## 5. Impaginazione

- **Tutto sul passo della casella:** i post sono una griglia 8×10 di caselle da 135px, le storie 9×16 da 120px. Margini dei testi a mezza casella (67,5px).
- **Logo** sempre in una casella bianca, in alto a destra nei post e in alto al centro nelle storie, sotto la fascia dell'interfaccia di Instagram.
- **Caccia a Zenzerino:** la griglia passa da 4×4 a 8×8 tessere, disposte in modo irregolare (mai due uguali o con lo stesso fondo vicine). Così cercare è un gioco vero.
- **Sponsor:** per ogni attività una casella bianca per il logo (che arriverà dagli sponsor) e tre caselle col nome, sfalsate riga per riga. 12 attività per pagina.
- **Botteghe:** copertina e scheda con logo, titolo e fascia bassa nelle stesse posizioni, così scorrendo il carosello non salta.
- **Storie:** logo a 240px dal bordo, fuori dalla fascia dell'interfaccia di Instagram.
- **Leggibilità sul telefono:** riga data e luogo da 30 a 40px, descrizioni da 30 a 36px.

## File cambiati

- `design-system/design-system.md`: riscritto attorno all'idea del calendario. Nuove regole su testi, caselle, arco e tipografia.
- `design-system/componente-*.md`: tutte le schede aggiornate.
- `design-system/tokens.json`, `design-system/tokens.css`: nuovi stili tipografici, passo `casella` e `casella-storia`, usi dei colori.
- `pagine/*.html`: tutti gli esempi rifatti; nuovo `pagine/campagna.css` con l'impaginazione comune.
- `design-system/tessere/`: le 16 tessere esistenti sono invariate; nuove `cupola.svg`, `campanile.svg`, `ponte.svg`.

## Da fare con il cliente

- Verificare Bodoni Moda nel menu font di Canva.
- La seconda pagina del programma (21 dicembre – 6 gennaio): stessa struttura, eventi ancora da ricevere.
- Testi segnaposto da sostituire: nomi e indirizzi delle botteghe, nomi degli sponsor, foto delle vetrine.
- Assegnare a ogni giorno con evento il suo colore fisso e tenerlo in tutti i post.
- Sostituire "[luogo]" con i luoghi precisi del programma.
- Far vedere al cliente le tre nuove tessere di Motta: sono una mia interpretazione degli edifici del logo.

---

# Seconda revisione — dopo il feedback del cliente

Tipografia e colori restano invariati. Le modifiche richieste e come le ho applicate:

1. **Ponte tolto** dal catalogo e da tutte le pagine (il file `tessere/ponte.svg` è eliminato). **Simboli con parsimonia**: al massimo una tessera per post, come timbro nell'angolo in basso a destra; restano piene solo la caccia a Zenzerino e la copertina delle botteghe. Annuncio, storia e pagine con le foto non hanno tessere.
2. **Niente calendario completo**: le caselle esistono solo per i giorni con un'attività. Tolto "33 giorni in centro" (e i conteggi in generale, ora tra le cose da evitare). Spariti gli stati "spenta", "chiusa" e "oggi": resta la casella del giorno, nel suo colore fisso, che nel post dell'evento si apre ad arco.
3. **Annuncio** rifatto: fondo rosso, arco panna con l'**albero di Natale** al centro (nuova illustrazione `design-system/illustrazioni/albero.svg`), nome, frase e date. Nient'altro.
4. **Programma**: solo i giorni con un'attività, tre per pagina. La casella del giorno è grande (270px, numero da 180px) e il nome dell'attività è in Bodoni da 58px, con ora e luogo sotto. Titolo e logo nelle stesse posizioni su ogni pagina; si scorre per le altre date.
5. **Post evento**: tolta la settimana con gli altri giorni. L'arco con il numero è centrato, sotto titolo, descrizione e riga data/luogo; una sola tessera come timbro.
6. **Storia del giorno**: serve come promemoria la mattina dell'evento. Le storie restano 24 ore, arrivano a chi segue il profilo e possono avere lo sticker con il link o la posizione, che i post non hanno. L'ho semplificata (niente striscia della settimana) e lasciato libera la parte bassa per lo sticker. Se non vi serve, si può togliere dal piano senza toccare il resto.
7. **Botteghe**: copertina unica, poi per ogni bottega **scheda** (vetrina nell'arco, numero, indirizzo, "Cosa trovi") e **articolo in evidenza** (foto quadrata a tutta pagina, "L'idea regalo", nome dell'articolo, stesso numero della scheda), e si ricomincia. Fino a 9 botteghe per carosello (Instagram ammette 20 pagine).
8. **Sponsor**: solo i nomi, niente loghi (arrivano in qualità troppo diverse). Due colonne in Bodoni, 12 nomi per pagina, separati da una linea sottile.

File toccati: `design-system/design-system.md` (riscritto), tutte le schede `componente-*.md`, `tokens.json`, `pagine/campagna.css`, tutte le pagine tranne la caccia e l'indice; nuovo `design-system/illustrazioni/albero.svg`; eliminato `design-system/tessere/ponte.svg`.

---

# Terza revisione — il marchio di campagna

Il logo istituzionale (PNG a bassa risoluzione, fondo bianco, disegno a schizzo) non si adattava al nuovo sistema. Il cliente ha scelto di **non toccare il logo dell'associazione** e di creare un **marchio dedicato alla campagna** (strada C), tra tre proposte in Bodoni Moda (`pagine/ProposteMarchio.html`). Scelta: la **firma con le stelle**.

- **Il marchio:** "Vivi Motta" in Bodoni Moda ExtraBold, "a Natale" sotto in corsivo; i puntini delle due i diventano le stelle a quattro punte della campagna.
- **I file:** `design-system/marchio/`, in SVG con il testo già convertito in tracciati, quindi non serve avere il font installato. Quattro versioni, una per fondo: `panna-ocra` (verde-loggia), `panna` (rosso), `verde` (rosa, azzurro), `verde-rosso` (panna).
- **Dove sta:**
  - in tutti i post e i caroselli, in alto a sinistra, largo 260px;
  - nelle storie, in alto al centro;
  - nell'annuncio è il titolo, in grande.
  - Sulle pagine con la foto a tutta pagina (articolo in evidenza) non c'è.
- **Logo istituzionale:** tolto da tutte le grafiche della campagna. Resta per l'uso di tutto l'anno.
- **Impaginazione:** i titoli di programma, botteghe e sponsor sono scesi di 25px per lasciare spazio al marchio.
- **Documenti aggiornati:** `PRODUCT.md`, `design-system.md` (nuova sezione "Il marchio") e le schede dei componenti.

---

# Quarta revisione — il nome: Motta a Natale

Dopo un breve confronto sul nome (`pagine/ProposteNome.html`), il cliente ha scelto **Motta a Natale**. Il marchio è composto su due righe: "Motta" sopra, "✦ Natale" sotto in corsivo, con la stella a quattro punte al posto della "a".

- **Nome e hashtag:** la campagna si chiama **Motta a Natale**, hashtag `#MottaANatale` (prima `#ViviMottaANatale`). Vivi Motta resta l'associazione che la promuove e firma nelle didascalie. Dove il nome è scritto per esteso si scrive sempre con la "a": la stella c'è solo nel marchio.
- **Marchio:** i file in `design-system/marchio/` sono rifatti con lo stesso sistema (testo in tracciati, quattro versioni per fondo). Si aggiungono `stella.svg` (la stella da sola) e `profilo-motta-a-natale.png` (immagine del profilo Instagram, 1080×1080, che resta dentro il ritaglio circolare).
- **Misure del marchio:** 190px in alto a sinistra nei post, 260px nelle storie, 500px come titolo dell'annuncio, 170px nella caccia a Zenzerino.
- **Due simboli:** la **stella** è il simbolo di tutte le grafiche di Natale (marchio, cima dell'albero, timbro d'angolo: ora la `stellina` anche nel carosello sponsor). **Zenzerino** è la mascotte delle vetrine.
- **File aggiornati:**
  - `PRODUCT.md`: nome, simboli, marchio;
  - `design-system.md`: le sezioni "Il marchio" e "I due simboli";
  - le schede dei componenti e i token;
  - tutte le pagine.

---

# Quinta revisione — sponsor

- **Sponsor:** il carosello di soli nomi diventa una serie di **post singoli** (`PostSponsor`). Ognuno ha 15 caselle da 216px a scacchiera: 7 loghi su caselle bianche alternati a 8 tessere di Motta (portici, cupola, onda, campanile).
  - Con 7 loghi per post ognuno è circondato da caselle grafiche e non tocca il bordo: si legge meglio che con 8.
  - Al posto delle stelle ci sono le tessere di Motta, su richiesta del cliente: il ringraziamento lega gli sponsor al paese.
  - Se un logo non è leggibile, al suo posto il nome in Bodoni.
  - Il numero di post dipende da quanti sono gli sponsor (uno ogni 7).
  - Le caselle da 216px sono l'unica eccezione al passo da 135px.
- **Offerto da:** finora era solo una riga nelle regole, ora è un post vero (`PostOffertoDa`): la foto dell'installazione nell'arco, il nome di ciò che è stato offerto, la firma dello sponsor con il logo su bianco.
- **File eliminati:** `pagine/CaroselloSponsor.html` e `design-system/componente-CaroselloSponsor.md`. Al loro posto `PostSponsor` e `PostOffertoDa`, con le rispettive schede.

- **Aggiornamento:** su richiesta del cliente, le caselle grafiche del post sponsor sono le tessere `regalo`, `pallina` e `bastoncino` al posto delle tessere di Motta.
- **Aggiornamento:** il "Christmas Kit" non si nomina più nei testi pubblicati. Il post sponsor dice "Queste attività sostengono il Natale nel centro di Motta. Grazie." La regola è in `design-system.md` (tono) e in `PRODUCT.md`.
- **Aggiornamento:** la tessera `onda` ora ha due onde parallele invece di tre (`design-system/tessere/onda.svg`).

---

# Template per Figma

Le grafiche si producono in **Figma** (piano gratuito) invece che in Canva.
- **Plugin:** in `figma/plugin/` c'è un plugin "in sviluppo" che, avviato in un file Figma, crea:
  - gli stili di colore e di testo `Motta/…`;
  - una pagina di componenti (tessere, marchio, albero, stella);
  - 11 template modificabili, uno per formato.
- **Istruzioni:** in `figma/LEGGIMI.md`.
- **Aggiornamento:** il plugin incorpora i file SVG del design system; se cambiano, si rigenera con `python3 figma/sorgente/genera.py`.
- **Riferimenti:** `PRODUCT.md`, `design-system.md`, `DESIGN.md`, le schede e i LEGGIMI ora parlano di Figma al posto di Canva.

- **Bodoni Moda robusto:** in Figma Bodoni Moda usava la versione da titolo, con linee sottili troppo fini sul telefono. Ora è impostato sempre sulla **dimensione ottica 11** (asse `opsz`): negli stili di testo del plugin, nelle pagine di esempio (`pagine/campagna.css`) e nei token. Il confronto con le alternative valutate (Libre Bodoni, Gloock, Chonburi, Young Serif) è in `pagine/ProposteCarattere.html`.
- **Bodoni Moda 11pt per Figma:** verificato col collegamento a Figma che il Bodoni Moda di Figma ha solo l'asse del peso, quindi la dimensione ottica 11 veniva ignorata. In `design-system/font/` ci sono ora cinque file **Bodoni Moda 11pt**, ricavati dal font originale fissando la dimensione ottica a 11 (licenza OFL, con il nome cambiato come richiesto). Vanno installati sul computer; il plugin li usa per tutti gli stili Bodoni.

---

# Sesta revisione — annuncio e locandina

- **Annuncio:** era troppo scarno. Ora fa da locandina, sul modello delle reference (`reference/image.png`, `reference/stile-1.png`): dice chi lo promuove ("Vivi Motta presenta"), cosa succede, quando e dove. Due proposte in `pagine/PostAnnuncio.html`:
  - **A**, fondo `panna` con una fascia di tessere sopra e una sotto, il marchio grande, il blocco con le caselle del 5 dicembre e del 6 gennaio, cosa succede e dove trovare il programma;
  - **B**, fondo `verde-loggia` con l'albero nell'arco tra due colonne di tessere alternate, il marchio, la frase e le date.
- **Locandina A3+:** nuovo formato di stampa (329×483 mm, file da 335×489 con 3 mm di abbondanza) con tutti i giorni di attività, le attività di tutto il periodo, i promotori e i contatti. Esempio in `pagine/Locandina.html`, PDF in `stampa/Locandina-A3plus.pdf`, regole in `design-system/componente-Locandina.md`.
- **Tessere:** l'annuncio e la locandina sono le copertine della campagna e possono avere le fasce di tessere. Nuova regola: mai una tessera con lo stesso fondo del post.

- **Annuncio, scelta la proposta A**, con queste modifiche:
  - le date scritte per esteso, "Dal 5 dicembre al 6 gennaio", accanto alle caselle;
  - "attività" aggiunta all'elenco di cosa succede;
  - tolti "Vivi Motta presenta" e "Il programma su @vivimotta" (il post è già sulla pagina);
  - aggiunto l'albero, appoggiato sulla fascia in basso.
  La proposta B è stata tolta. Il template Figma dell'annuncio è aggiornato allo stesso disegno.
- **Hashtag ufficiale:** `#mottanatale` (prima `#MottaANatale`), in tutte le pagine, le regole e i template Figma.
- **Programma completo** (ricevuto il 10 novembre): 12 giorni, dal 5 dicembre al 6 gennaio. Ai sei giorni degli esempi si aggiungono 8, 19, 24 e 26 dicembre, 5 e 6 gennaio; il 23 ha l'orario (18.00 in piazza) e la prenotazione obbligatoria.
  - Colori fissi dei giorni nuovi: 8 verde-cupola, 19 ocra, 24 rosso, 26 verde-loggia, 5 gennaio azzurro, 6 gennaio ocra.
  - **Locandina:** tutti i 12 giorni in due colonne con caselle da 30 mm; marchio più piccolo; tolto "Vivi Motta presenta" come nell'annuncio; l'8 e il concerto del 19 segnati "da confermare".
  - **Carosello del programma:** quattro pagine (tre giorni per pagina; l'ultima ha il 26 dicembre e i due giorni di gennaio, con "dicembre e gennaio" al posto del mese), nelle pagine di esempio e nel plugin Figma.
- **Annuncio, versione definitiva:** dopo tre nuove proposte (le date in fila, il titolo grande, l'albero grande) è stata scelta quella con il **titolo grande**: il marchio largo 900px, come nella reference, e al posto dei numeri 5 e 6 l'**albero** in un arco `rosa` da 2×2 caselle accanto alle informazioni (provato anche Zenzerino, poi scartato). Nella fascia in basso `zenzerino` è sostituito da `candela`.
- **Tessera `cupola` ridisegnata** sulla facciata vera del Santuario della Madonna dei Miracoli: una sola sagoma stilizzata con la parte centrale ad arco più alta, i due quarti di cerchio ai lati e il rosone tondo, sopra il portico a tre archi. Prima era una cupola generica attribuita alla Loggia. Il file e il nome restano `cupola.svg`; sono aggiornati il plugin Figma e il PDF della locandina.

---

# Primi materiali reali — 13 dicembre, La Motha Gravel Bike-Day

Il logo "La Motha Gravel Bike-Day" e i loghi dei partner sono ritagliati dall'immagine ricevuta (`assets/gravel/`): da sostituire con gli originali. I materiali seguono il logo La Motha (fondo crema, rosso, nero, giallo, verde agrifoglio, testi in Archivo stretto corsivo) e tengono della campagna la fascia di tessere.

Dati dell'evento: domenica 13 dicembre, partenza libera 9.30–10.30 dal Centro Polivalente di Villanova, Villanova di Motta di Livenza (TV); 44 km con ristoro in Piazza Luzzati; Pasta Party all'arrivo, aperto anche a chi non corre; quota 15 €; iscrizioni con il modulo online o chiamando Maurizio, +39 349 559 4311, anche in negozio da Cicli Zabel.

- **Locandina A3** (`pagine/Locandina-GravelRide-chiara.html`, PDF in `stampa/Locandina-GravelRide-A3-chiara.pdf`, 303×426 mm con 3 mm di abbondanza): logo La Motha con sotto "Christmas Edition" in Archivo corsivo; il 13 rosso con contorno e ombra neri; due bici col regalo (`design-system/illustrazioni/bici-chiara.svg` e `bici-chiara-verde.svg`) sopra una fascia gialla inclinata come le righe del logo, con la frase dell'evento, i km e il ristoro. Sotto, due colonne: la partenza (orario e luogo) e il Pasta Party con "Non corri? Vieni lo stesso!". "Piazza Luzzati" sta in piccolo nella fascia, perché a caratteri grandi faceva pensare al luogo di partenza. Blocco "Iscriviti!" con il QR del modulo (`assets/gravel/qr-iscrizione.png`) e il telefono di Maurizio, bollino rosso della quota, loghi di organizzatori e collaboratori in fondo.
- **Versioni social e WhatsApp**, dallo stesso file: aggiungendo `#post`, `#story` o `#whatsapp` all'indirizzo la pagina diventa 1080×1350, 1080×1920 o 1080×1350, senza loghi dei partner e senza QR. Le iscrizioni rimandano al "link in bio" (post, story) o al link nel testo del messaggio (WhatsApp). La story ha una seconda fascia di tessere in basso e il contenuto dentro la zona libera dall'interfaccia di Instagram. PNG in `post/2026-12-13-gravel-locandina-chiara-{post,story,whatsapp}.png`. Per riesportarli: Chrome headless con `--screenshot --window-size=1080,1350` (o `1080,1920`) sull'indirizzo con il suffisso.
- **Targhetta da bici 15×10 cm** (`pagine/Targhetta-GravelRide.html`, PDF in `stampa/Targhetta-GravelRide-15x10.pdf`, 156×106 mm con 3 mm di abbondanza): logo La Motha con "Christmas Edition" e "Domenica 13 dicembre", le due bici ai lati, la riga dei sei loghi (Comune, Vivi Motta, Zero5, Pro Loco, Villanova, Viotto) e la fascia di tessere in basso. Gli angoli in alto sono liberi per i fori delle fascette.

---

# Settima revisione — il nome: Motta Natalè

Il 19 novembre il nome dei festeggiamenti diventa **Motta Natalè** (prima "Motta a Natale"). L'hashtag `#mottanatale` resta uguale.

- **Marchio:** "Motta" sopra, "✦ Natalè" sotto in corsivo. Non c'è più la "a" da sostituire, quindi la stella resta davanti a "Natalè" e l'accento della "è" prende il colore della stella: nella versione `verde` è rosso e richiama la stella.
  - Lettere dai file Bodoni Moda 11pt del progetto, più robusti sul telefono.
  - Provate anche la stella al posto dell'accento (sul telefono si leggeva "Natale" con una stellina) e l'accento nel colore della parola.
- **Rigenerare il marchio:** ora c'è uno script, `design-system/marchio/genera.py`, che riscrive le quattro versioni da capo. Serve `pip install fonttools uharfbuzz`. Nuova immagine del profilo: `profilo-motta-natale.png`.
- **Misure:** il marchio nuovo è più largo e meno alto. Le larghezze sono state ricalcolate per tenere la stessa altezza:

  | Dove | Prima | Ora |
  |---|---|---|
  | post e caroselli | 190px | 230px |
  | storie | 260px | 270px, a x 405 |
  | caccia a Zenzerino | 170px | 205px |
  | locandina A3+ | 140mm | 155mm |
- **Annuncio rifinito**, sulla linea della locandina gravel (informazioni grandi, niente vuoti):
  - il marchio va da margine a margine (945px);
  - le date diventano un titolo in Bodoni su due righe, "dal 5 dicembre / al 6 gennaio", con "dal" e "al" in corsivo rosso;
  - testo e hashtag da 30 a 32px;
  - l'arco con l'albero sale a 2 × 2,5 caselle;
  - il blocco riempie lo spazio fino alla fascia in basso.
- **Annuncio pronto da pubblicare:** PNG in `post/annuncio-motta-natale.png`. Si riesporta aprendo `pagine/PostAnnuncio.html#png` (nuova regola `.foglio:target` in `campagna.css`).
- **Programma:** la riga con ora e luogo passa da 26 a 28px, perché si legga meglio sul telefono.
- **Storia:** "oggi è il" scende di 4px per staccarsi dal marchio.
- **File aggiornati:**
  - nome e descrizione del marchio in `PRODUCT.md`, `DESIGN.md`, `design-system.md`, schede, token, `figma/` (plugin rigenerato) e pagine;
  - PDF `stampa/Locandina-A3plus.pdf` riesportato.
  - Le pagine `Proposte*.html` restano com'erano, come archivio delle scelte.

---

# Ottava revisione — ritocchi del 20 novembre

Primo blocco delle richieste in `LAVORI.md`.

- **Annuncio:**
  - tolti la frase "Eventi e intrattenimento per tutta la famiglia." e il testo "Nel centro storico: …";
  - al loro posto, accanto alle date, "Musica, spettacoli, mercatini e intrattenimento per tutta la famiglia." in corsivo;
  - l'albero è più grande: arco da 3 × 3,5 caselle, appoggiato sulla fascia in basso;
  - nella fascia, `candela` e `pois` si scambiano di posto, così sotto l'arco rosa non c'è una tessera rosa;
  - riesportato `post/annuncio-motta-natale.png`.
- **Marchio più in basso:** in tutti i post sta a y 54 invece di 20, così è più lontano dal bordo.
  - I titoli scendono: programma e sponsor a y 205; botteghe a y 210 (copertina) e 198 (scheda).
  - Nella scheda bottega l'arco con la foto scende a y 432 e si accorcia a 648px, così non tocca il titolo.
- **Offerto da:** niente arco. Ora ha la stessa impaginazione dell'articolo in evidenza delle botteghe:
  - foto quadrata a tutta pagina, senza marchio;
  - fascia verde con il nome dell'installazione e "Offerta da …";
  - logo dello sponsor su una casella bianca da 270px nell'angolo.
- **Locandina A3+:**
  - marchio nella nuova versione su una riga ("Motta ✦ Natalè", file `marchio-riga-*.svg`, generati da `genera.py`), largo quanto la colonna di testo;
  - nuova frase;
  - con lo spazio guadagnato le caselle del programma passano da 30 a 35 mm e i testi crescono;
  - PDF riesportato.
- **Dati corretti** in locandina, carosello del programma e plugin Figma:
  - 5 dicembre: "Dalle 15.00 in Piazza Luzzatti · Alle 17.00 si accendono l'albero e le luminarie";
  - 26 dicembre: "Smaltiamo il panettone", ore 9.30 al parcheggio CIMIC, con Atletica Mottense (prima "Smalti Panettone" con Podistica Mottense).
- **Plugin Figma:** aggiornati annuncio, posizioni del marchio e dei titoli, offerto da, scheda bottega; la casella del logo accetta una misura.

---

# Carosello Push Day — 5 dicembre

Nuovo carosello di sei pagine (`pagine/CaroselloPushDay.html`, regole in `design-system/componente-CaroselloPushDay.md`).

- **Il filo di lampadine:**
  - attraversa tutte le pagine, come un unico disegno tagliato a pezzi: scorrendo il carosello, il filo continua;
  - le lampadine sono gocce piatte nei colori della campagna, con portalampada e riflesso `panna`;
  - è il nuovo elemento "luci" richiesto dal cliente, nello stile delle tessere.
- **Copertina:** il 5 nell'arco rosso come nei post dei giorni, il filo sopra, "Push Day · si accendono le luci di Motta", la riga con giorno, luogo e ora, e "Scorri per scoprire il programma →".
- **Cinque pagine interne:**
  - dalle 15.00, bambini con Treseizero;
  - ore 17.00, accensione con il detonatore;
  - ore 17.15, canti dell'asilo;
  - ore 17.30, Unbrassed Band;
  - per tutta la sera, pattinaggio gratis.

  Ogni pagina ha l'ora in grande, il titolo e la casella del giorno in alto a destra, così si riconosce anche presa da sola.
- **Dati:** dal programma del cliente del 20 novembre. La grafia "Unbrassed Band" è confermata.
- **PNG pronti da pubblicare:** `post/2026-12-05-pushday-1.png` … `-5.png` (dopo le correzioni).
- **Non ancora fatto:** il template Figma del carosello.

---

# Carosello del giorno e correzioni al Push Day

- **Push Day**, su indicazione del cliente:
  - tolto "con l'agenzia Treseizero";
  - l'accensione dice "I bambini accendono insieme l'albero di Natale e tutte le luminarie di Motta" (niente detonatore);
  - i canti dell'asilo sono nella pagina delle 17.00, non hanno più una pagina propria;
  - ora le pagine sono cinque in tutto; PNG riesportati.
- **Carosello del giorno** (`pagine/CaroselloGiorno.html`, regole in `componente-CaroselloGiorno.md`): prende il posto del post evento.
  - Si pubblica qualche giorno prima. Ha la stessa struttura del Push Day: copertina con il numero nell'arco, poi una pagina per attività.
  - In alto c'è una fascia di tessere spostata di mezza casella, che continua da una pagina all'altra come il filo di lampadine.
  - Esempio sul 12 dicembre con gli orari tra parentesi quadre. Il 12 è `verde-loggia`, quindi il fondo è `rosso`.
  - I numeri a due cifre stanno nell'arco a 520px.
- **Codice in comune:** i due caroselli sono generati da `pagine/carosello-giorno.js`, con gli stili in `campagna.css` (classe `.cg`). Per fare il carosello di un altro giorno si copia `CaroselloGiorno.html` e si cambiano i dati.
- **Eliminati:** `pagine/PostEvento.html` e `componente-PostEvento.md`. La storia del giorno resta.
- **Non ancora fatto:** i template Figma dei due caroselli. Il template Figma del vecchio post evento è ancora nel plugin.

---

# Post pista di pattinaggio

- **Nuovo post** `pagine/PostPista.html`, regole in `componente-PostPista.md`, PNG in `post/pista-pattinaggio.png`:
  - l'arco `azzurro` è il ghiaccio, con le scie dei pattini e un pattino rosso;
  - sotto, il titolo "La pista di pattinaggio", il periodo, e dove, orari e ingresso in tre colonne;
  - in fondo, la serata gratuita del 5 dicembre.
- **Nuova illustrazione:** `design-system/illustrazioni/pattino.svg`, disegnata come le tessere: forme piene, colori della campagna.
- **Segnaposto:** luogo, orari e prezzo. Il periodo (5 dicembre – 6 gennaio) è da confermare.

---

# Smaltiamo il panettone — 26 dicembre

- **Una pagina, tre uscite:** locandina A3, post (`#post`) e storia (`#story`), come la gravel ma senza WhatsApp. Regole in `componente-LocandinaPanettone.md`.
- **Nello stile della campagna**, non in quello della locandina originale:
  - il titolo è composto come il marchio: "Smaltiamo" e sotto "✦ il panettone" in corsivo;
  - il 26 sta nel suo arco verde;
  - in alto la fascia di tessere.
- **Al posto delle bici**, due corridori con il cappello di Babbo Natale che scappano da un panettone. Sono tre illustrazioni nuove in `design-system/illustrazioni/`: `corridore-verde.svg`, `corridore-rosso.svg`, `panettone.svg`.
- **Testi** dalla locandina e dalla descrizione di Atletica Mottense:
  - partenza alle 9.30 al Parcheggio CIMIC;
  - 5 km sul Giro del Paeseo, ripetibili, oppure 7 o 10 km;
  - rinfresco finale;
  - gratis e senza iscrizione;
  - nota di prudenza sul tratto aperto al traffico.
- **Loghi** (Atletica Mottense, Vivi Motta, marchio Motta Natalè) solo nella stampa; niente QR.
- **File:**
  - `stampa/Locandina-Panettone-A3.pdf`;
  - `post/2026-12-26-panettone-post.png`;
  - `post/2026-12-26-panettone-story.png`.
- **Correzione:** il testo sulla fascia ocra è in `inchiostro`. In `verde-loggia` il contrasto era basso.

---

# Plugin Figma aggiornato

- **Nuovi template**, 23 in tutto:
  - Push Day: 5 pagine, con il filo di lampadine disegnato come vettore e diviso tra le pagine;
  - carosello del giorno: esempio sul 12, 3 pagine, con la fascia di tessere spostata di mezza casella;
  - pista di pattinaggio;
  - Smaltiamo il panettone: post e storia, ricavati dalle misure della locandina A3.
- **Tolto** il template del vecchio post evento.
- **Nuovi componenti:**
  - le illustrazioni pattino, panettone, corridore verde e corridore rosso;
  - le quattro versioni del marchio su una riga.
- **Correzione:** dopo l'aggiunta dei marchi su una riga il plugin si sarebbe fermato: il fondo dei nuovi marchi non era definito. Ora prendono lo stesso fondo delle versioni su due righe.
- **Verifica:** il plugin è stato eseguito per intero su un Figma simulato, per controllare nomi, stili e intervalli di testo. Il 20 novembre il cliente l'ha provato nell'app Figma: funziona.
- **Istruzioni:** in `figma/LEGGIMI.md` ci sono l'elenco aggiornato e come fare il carosello di un giorno nuovo.

---

# 25 novembre: le 40 botteghe e il calendario editoriale

- **Calendario editoriale** in `CALENDARIO.md`: ogni uscita dal 28 novembre al 6 gennaio, con formato, template, stato e dati mancanti. Sponsor e offerto da sono in attesa.
- **Botteghe:**
  - i 40 negozi del foglio del cliente (`reference/botteghe/botteghe.xlsx`) sono in `figma/sorgente/botteghe.json`, con i testi accorciati per stare in tre righe della fascia;
  - 4 caroselli da 10 negozi, il martedì dall'8 al 29 dicembre, numerati da 01 a 40 nell'ordine di uscita;
  - prima i 19 negozi che hanno compilato il modulo; per gli altri 21 il testo viene da fonti online e va confermato;
  - 5 negozi hanno anche la pagina dell'articolo in evidenza.
- **Plugin Figma:** nuovo comando **Pagina Botteghe (40 negozi)**. Aggiunge al file la pagina "Motta Natalè · Botteghe", con una riga per carosello e i testi già scritti; mancano solo le foto. Usa i componenti già presenti nel file, quindi non serve rifare i template.
- **Adattamento dei testi lunghi**, uguale nel plugin e nell'anteprima:
  - il nome del negozio sta in due righe, altrimenti si rimpicciolisce (fino a 92px per i nomi più lunghi);
  - il nome dell'articolo sta in una riga e l'idea regalo in due;
  - il profilo Instagram non va a capo: se è lungo si rimpicciolisce.
- **Anteprima:** `pagine/CaroselloBotteghe.html` mostra i 4 caroselli con i dati veri. I dati arrivano da `pagine/botteghe-dati.js`, generato da `figma/sorgente/genera.py`.
- **Verifica:**
  - i testi sono stati misurati in Chrome con i font veri;
  - il plugin è stato eseguito su un Figma simulato con tutti e due i comandi: 23 template e 49 pagine di botteghe;
  - non è ancora stato provato nell'app Figma. Il comando "Pagina Botteghe" è stato poi sostituito da "Aggiorna questo file" (vedi sotto).

---

# 25 novembre: auguri e una pagina Figma per ogni tipo

- **Auguri di Natale e di buon anno**, post e storia, in `pagine/Auguri.html`:
  - struttura dell'annuncio su fondo verde-loggia: arco in alto, sotto il titolo in Bodoni da 130px, la frase e #mottanatale, in fondo una fascia di tessere senza fondi verde-loggia;
  - Natale: arco panna con l'albero, frase "Dalle vetrine e dalle piazze di Motta, auguri a tutte le famiglie.";
  - buon anno: arco rosso con la stella e il 2027, frase "Grazie a chi ha vissuto il Natale nel centro di Motta.";
  - PNG: `post/2026-12-24-auguri-natale-{post,story}.png` e `post/2026-12-31-auguri-anno-{post,story}.png`.
- **Plugin Figma, una pagina per tipo di contenuto** invece della pagina unica "Template": Annuncio, Programma, Push Day, Il giorno, Storie, Pista, Botteghe, Sponsor, Offerto da, Caccia, Panettone, Auguri.
  - Comando **Crea tutto (file nuovo)**.
  - Comando **Aggiorna questo file**, per il file già in uso: sposta le cornici della pagina Template nelle pagine per tipo senza perdere le modifiche, aggiunge auguri e 40 negozi, cancella la pagina Template se resta vuota. Sostituisce il comando "Pagina Botteghe" di stamattina.
- **Calendario:** aggiunti i giorni del programma che mancavano (8, 19 e 24 dicembre, 6 gennaio). Erano nel plugin, ma non nella pagina `PostProgramma.html`, che ne ha ancora 8 su 12.
- **Verifica:** i due comandi sono stati provati su un Figma simulato, il secondo su un file creato con la versione precedente del plugin (23 cornici spostate, 53 nuove, pagina Template tolta). Non ancora provati nell'app Figma.

---

# 30 novembre: carosello della caccia a Zenzerino

- **Niente contest:** la caccia invita solo a cercare Zenzerino nelle vetrine, fare una storia e taggare @associazione_vivimotta. Nessun premio e nessun vincitore. Dal calendario è tolto l'annuncio del vincitore del 28 dicembre.
- **Carosello in 4 pagine** (`pagine/CaroselloZenzerino.html`):
  1. copertina della caccia: griglia con Zenzerino nascosto, "Dov'è Zenzerino?", "Trovalo qui sopra, poi cercalo nelle vetrine delle botteghe di Motta.";
  2. foto della vetrofania a tutta pagina, fascia "Lo trovi così · Nelle vetrine del centro", Zenzerino nell'angolo;
  3. seconda foto, "Quanti ne trovi? · Uno in ogni bottega";
  4. "Come si fa": tre caselle numerate come nel programma (Cercalo in vetrina · Fai una storia · Taggaci, con @associazione_vivimotta), in fondo "Le vostre storie le ricondividiamo · #mottanatale".
- **PNG** delle pagine senza foto: `post/2026-12-01-zenzerino-1.png` e `post/2026-12-01-zenzerino-4.png`. Le pagine 2 e 3 si completano in Figma con le foto.
- **Plugin Figma:** nuovo comando **Nuovo: carosello Zenzerino**. Crea le 4 pagine in "Motta Natalè · Nuovi – <data>" e non tocca le cornici già nel file. È il modello per i prossimi contenuti nuovi.
- **Verifica:** provato su un Figma simulato, dopo un file creato con la versione precedente e aggiornato: nessuna cornice esistente cambiata, e lanciato due volte aggiunge sotto. Non ancora provato nell'app Figma.
- **Aggiornamento, stesso giorno: 6 pagine.**
  - Le tre versioni di Zenzerino hanno una pagina foto ciascuna: "Lo trovi così · Nelle vetrine del centro", "O così · In tre versioni diverse", "E anche così · Quanti ne trovi?".
  - Nuova pagina 5 per **Angela a colori**, l'artista che ha disegnato Zenzerino. Ha l'impaginazione della scheda bottega: nome, "l'artista che ha disegnato Zenzerino", foto nell'arco, Zenzerino al posto del numero, profilo e due righe nella fascia. Il fondo è azzurro perché la tessera di Zenzerino ha il fondo rosa. Profilo e testo sono segnaposto.
  - "Come si fa" passa a pagina 6. PNG: `post/2026-12-01-zenzerino-1.png` e `post/2026-12-01-zenzerino-6.png` (tolto `-4.png`).
  - Il comando del plugin crea le 6 pagine. Se era già stato lanciato, rilanciandolo il carosello nuovo va sotto quello vecchio, nella stessa pagina "Nuovi".

---

# 30 novembre: post giostra dei cavalli

- **Nuovo post** `pagine/PostGiostra.html`, PNG `post/giostra-cavalli.png`. Stessa impaginazione della pista di pattinaggio:
  - arco verde-cupola con la giostra appoggiata alla base;
  - titolo "La giostra dei cavalli" e periodo "dal 5 dicembre al 6 gennaio, in centro", da confermare: è lo stesso della pista;
  - dove, orari e biglietto in tre colonne, con segnaposto;
  - in fondo "Per i più piccoli, un giro tra le luci del centro."
- **Nuova illustrazione** `design-system/illustrazioni/giostra.svg`, nello stile del pattino: tetto a cono rosso a spicchi panna con la stella ocra in cima, balza ocra a festoni con le lampadine, tre cavalli panna con sella rossa e criniera ocra ad altezze diverse, pedana rossa. Nessun `<use>` nel file, perché Figma non lo importa bene. La foto della giostra mandata dal cliente è servita solo come riferimento.
- **Plugin Figma:**
  - la giostra entra tra le illustrazioni e "Crea tutto" ha una pagina "Giostra dei cavalli";
  - nuovo comando **Nuovo: post giostra dei cavalli**, nella pagina "Nuovi". Nei file creati prima aggiunge il componente della giostra in fondo alla pagina Componenti.
- **Calendario:** post domenica 6 dicembre.
- **Verifica:** provato su un Figma simulato, su un file della versione precedente: nessuna cornice esistente cambiata. Non ancora provato nell'app Figma.

---

# 30 novembre: carosello di sabato 12 dicembre

- **Dati veri** nel carosello del giorno (`pagine/CaroselloGiorno.html`, e nel modello "Il giorno" del plugin), al posto dei segnaposto:
  1. copertina: "Sabato 12 dicembre · cosa succede in centro · Sotto la Loggia · dalle 15.00";
  2. **dalle 15.00, il pomeriggio dei bambini:** laboratorio creativo di addobbi natalizi con l'elfo, foto ricordo e letterine per Babbo Natale, baby dance natalizia con l'elfo;
  3. **ore 17.00, concerto di Natale:** "Suonano gli allievi della Scuola di Musica dell'Orchestra di Fiati della Livenza. Dirige Stefano Ervas."
- **Logo dell'orchestra:** originale in `assets/giorno-12/orchestra-fiati-livenza-originale.png`, versione ridotta a 800px in `orchestra-fiati-livenza.png`. Sta in una casella bianca di 2×3 caselle (270×405) a filo del bordo destro, al 70%, come le caselle logo degli sponsor. Il logo è verticale, per questo la casella è più alta che larga. Con il logo il testo della pagina si stringe a 700px. È un'opzione nuova del carosello del giorno (`logo`), riusabile per gli altri giorni.
- **Esportazione dei caroselli del giorno:** con `#png1`, `#png2`, … nell'indirizzo resta solo quella pagina, a misura reale. PNG: `post/2026-12-12-giorno-{1,2,3}.png`.
- **Plugin Figma:** nuovo comando **Nuovo: carosello sabato 12 dicembre**, nella pagina "Nuovi". Il logo è incorporato nel plugin.
- **Da confermare:** il luogo delle attività delle 15.00. Ho messo "Sotto la Loggia" come per il concerto.
- **Verifica:** provato su un Figma simulato: nessuna cornice esistente cambiata. Non ancora provato nell'app Figma.

---

# 30 novembre: caroselli di tutti gli altri giorni

- **Sei caroselli del giorno**, con la struttura del 12 (copertina con il numero nell'arco, poi una pagina per attività):
  - **6 dicembre, festa di San Nicolò** (3 pagine): ore 9.30 Santa Messa in Duomo; ore 10.30 arriva San Nicolò al Patronato Don Bosco;
  - **8 dicembre, è Natale in città** (6 pagine): dalle 8.00 il mercatino fino alle 18.30; laboratori per i bambini; il poké di polenta calda, funghi e soppressa della Pro Loco; la mostra "60 anni dall'alluvione" nel sottoportico della Loggia Comunale; l'accensione dell'albero della Basilica (ora segnaposto);
  - **19 dicembre, arriva Babbo Natale** (3 pagine): Babbo Natale con la slitta, truccabimbi, baby dance, letterine; lo spettacolo di fuoco. Orari e luogo dello spettacolo sono segnaposto;
  - **20 dicembre, mercatini di Natale** (4 pagine): i mercatini tutto il giorno; ore 15.00 concerto di Evoluzione Musica; giochi in legno con La Ludobussola nel pomeriggio;
  - **23 dicembre, letture danzanti** (2 pagine): dalle 18.00 con partenza dalla Cartoleria di Chiara, con i Lettori Pirati e il Centro Danza e Movimento, sulle note de «Lo Schiaccianoci»;
  - **24 dicembre, tanti auguri in piazza** (3 pagine): lo stand della Pro Loco; la discesa di Babbo Natale (ora segnaposto).
- **Colori fissi del giorno** come nel programma: 6, 19 e 23 ocra; 8 e 20 verde-cupola; 24 rosso. Il fondo è sempre verde-loggia. La fascia di tessere non usa tessere a fondo verde-loggia e parte da un punto diverso ogni giorno.
- **Attività senza orario:** al posto dell'ora c'è una parola in corsivo, come "per tutta la sera" del Push Day ("per i bambini", "allo stand", "in mostra", "tutto il giorno", "nel pomeriggio", "in piazza").
- **Titolo della copertina su una riga:** corpo ridotto per i giorni con il nome lungo, da 78 a 88px. Nel plugin il titolo si rimpicciolisce da solo finché sta su una riga.
- **Dati unici** in `figma/sorgente/giorni.json`, letti dall'anteprima `pagine/CaroselliGiorni.html` (si sceglie il giorno con `?g=6`) e dal plugin.
- **PNG:** `post/2026-12-{06,08,19,20,23,24}-giorno-N.png`, 21 in tutto.
- **Plugin Figma:** nuovo comando **Nuovo: caroselli dei giorni**, con una pagina per giorno. Non tocca niente di esistente; se la pagina del giorno c'è già, il carosello va sotto.
- **Verifica:** provato su un Figma simulato, anche lanciato due volte: nessuna cornice esistente cambiata. Non ancora provato nell'app Figma.

---

# 30 novembre: simbolo per lo spettacolo di fuoco

- **Nuova tessera** `design-system/tessere/fuoco.svg` (le tessere ora sono 19): fiamma ocra con il cuore panna su fondo rosso, nello stile della candela.
- **Carosello del 19 dicembre, pagina 3** ("Lo spettacolo di fuoco"): la tessera sta grande (270px) a destra, nello stesso posto del logo nel concerto del 12, e il testo si stringe allo stesso modo. È un'opzione nuova del carosello del giorno (`simbolo`), riusabile per altre attività. PNG `post/2026-12-19-giorno-3.png` riesportato.
- **Plugin Figma:** la tessera è tra i componenti. Nuovo comando **Nuovo: carosello sabato 19 dicembre (con il fuoco)**, nella pagina "Nuovi", per chi ha già creato i giorni. Se nel file manca la tessera, la aggiunge in fondo alla pagina Componenti.
- **Verifica:** provato su un Figma simulato: nessuna cornice esistente cambiata. Non ancora provato nell'app Figma.

---

# 30 novembre: Babbo Natale che scende, per il 24 dicembre

- **Nuova tessera** `design-system/tessere/slitta.svg` (le tessere ora sono 20; si chiama `slitta` e non `babbo`, così nei file Figma dove la prima versione era già stata creata come `Tessera/babbo` il plugin aggiunge il componente nuovo invece di riusare quello vecchio): Babbo Natale sulla slitta, visto di fronte, su fondo azzurro. Ha cappello e vestito rossi, barba panna e naso rosso, i guanti verde-loggia sul bordo ocra della slitta e il sacco dei regali ocra dietro. Slitta rossa con la stella ocra, pattini verde-loggia arricciati, due stelline nel cielo. Sostituisce la prima versione, con Babbo Natale appeso alla corda, scartata dal cliente.
- **Carosello del 24 dicembre, pagina 3** ("Scende Babbo Natale"): la tessera sta grande a destra, come il fuoco del 19. PNG `post/2026-12-24-giorno-3.png` riesportato.
- **Plugin Figma:** la tessera è tra i componenti. Nuovo comando **Nuovo: carosello giovedì 24 dicembre (con Babbo Natale)**, nella pagina "Nuovi". Se nel file manca la tessera, la aggiunge in fondo alla pagina Componenti.
- **Verifica:** provato su un Figma simulato: nessuna cornice esistente cambiata. Non ancora provato nell'app Figma.

---

# 30 novembre: il percorso delle letture danzanti (23 dicembre)

- **Nuova pagina 3** nel carosello del 23: "il percorso · Le tappe · cinque coreografie nel centro di Motta", con le tappe in elenco:
  - Cartoleria di Chiara: si balla in vetrina;
  - Sottoportico del Torresin: i fiocchi di neve;
  - Municipio: le piccole ballerine con i pacchi dono;
  - Piazza Duomo: i barattoli di lucette sul sagrato;
  - Palazzo La Loggia: i bastoncini bianchi e rossi.
- **Lasciate fuori:** la tappa di piazza San Marco con il Grinch, perché in forse, e la nota sulla corsia rossa al Municipio, che è organizzativa. Il percorso è ancora ipotetico.
- PNG `post/2026-12-23-giorno-{1,2,3}.png` riesportati.
- **Plugin Figma:** nuovo comando **Nuovo: carosello mercoledì 23 dicembre (con il percorso)**, nella pagina "Nuovi". Provato su un Figma simulato: nessuna cornice esistente cambiata.

---

# 30 novembre: copertine delle storie in evidenza

- **Una copertina per ogni giorno del programma** (12), in `pagine/Evidenza.html`: in alto le anteprime ritagliate a cerchio come su Instagram, sotto i file quadrati.
  - Arco nel colore fisso del giorno, numero in Bodoni che riempie l'arco e ne sfonda la base, come nella copertina dei caroselli. Sopra il numero il mese, "dic" o "gen", così il 5 e il 6 gennaio non si confondono con il 5 e il 6 dicembre.
  - Fondo verde-loggia; rosso per il 12 e il 26, che sono giorni verde-loggia.
  - Tutto sta dentro il cerchio del ritaglio: gli angoli in basso dell'arco sono a 523px dal centro, su 540.
- **PNG 1080×1080** in `post/evidenza/`, con nome per data (`2026-12-05.png` … `2027-01-06.png`). Si riesportano con `#e5-12`, `#e6-1`, ….
- **Versione Figma:** nuovo comando **Nuovo: copertine delle storie in evidenza**. Crea le 12 copertine nella pagina "Motta Natalè · Storie in evidenza", in due righe da sei; non tocca niente di esistente. L'elenco dei giorni con i colori è ora in `figma/sorgente/giorni.json` ("evidenza"), letto sia dal plugin sia da `pagine/Evidenza.html`. Dopo il cambio la pagina dà gli stessi 12 PNG di prima. Plugin provato su un Figma simulato.

---

# 30 novembre: locandina A3+ con il programma di dicembre

- **Solo dicembre** (decisione del cliente, gennaio ancora incerto): intestazione "Dicembre 2026 · centro storico di Motta di Livenza", "Il programma di dicembre", 10 giorni in due colonne da cinque.
- **Contenuti aggiornati** con tutte le informazioni nuove, una riga di dettaglio per giorno con gli orari in grassetto:
  - 5 Push Day;
  - 6 San Nicolò;
  - 8 È Natale in città;
  - 12 Concerto di Natale;
  - 13 La Motha Gravel Bike-Day;
  - 19 Arriva Babbo Natale e spettacolo di fuoco;
  - 20 Mercatini di Natale in Piazza Luzzatti;
  - 23 Letture danzanti, senza prenotazione e senza l'elenco delle tappe;
  - 24 Tanti auguri in Piazza Luzzatti;
  - 26 Smaltiamo il panettone.
- **Segnaposto ancora aperti:** ora dell'albero della Basilica (8), ore di Babbo Natale e dello spettacolo di fuoco (19), ora della discesa di Babbo Natale (24).
- **QR della gravel** accanto al 13, con "Iscriviti" (`assets/gravel/qr-iscrizione.png`, modulo Google già in uso).
- **Per tutto il periodo:** pista di pattinaggio (con il pattino) e giostra dei cavalli (con la giostra) "In Piazza Luzzatti", senza orari e prezzi; caccia a Zenzerino fino a Natale con il tag @associazione_vivimotta. Tolto "L'albero e le luci".
- **Piede:** loghi di Vivi Motta e del Comune (da `assets/gravel/`), senza Ascom e Fondazione Giacomini. A destra "Info e aggiornamenti · @associazione_vivimotta · #mottanatale" e il QR del profilo Instagram (`assets/locandina/qr-instagram.svg`, vettoriale, su fondo bianco con il margine di lettura).
- **Verifica:** il PDF è 335×489 mm (A3+ con 3 mm di abbondanza), una pagina. I due QR sono stati letti con un lettore di QR dall'immagine del PDF: portano a `https://www.instagram.com/associazione_vivimotta/` e al modulo di iscrizione della gravel.
- PDF di stampa riesportato: `stampa/Locandina-A3plus.pdf`.

---

# 1° dicembre: correzioni alla locandina A3+

- **Testi del programma** corretti come indicato dal cliente:
  - 5: laboratori, animazione e canti del coro dell'asilo alle 15.00; accensione alle 17.00 e poi la Unbrassed Band;
  - 8: l'albero della Basilica si accende alle 17.45;
  - 12: prima il concerto delle 17.00, poi i laboratori dalle 15.00 per i più piccoli;
  - 19: in piazza Babbo Natale con la slitta, truccabimbi, baby dance, lettura a indizi tra le vie del centro, poi lo spettacolo di fuoco;
  - 24: "Stand enogastronomico della Pro Loco, per mangiare, bere e farsi gli auguri insieme."
  
  Non restano segnaposto.
- **Promosso da:** aggiunti Confcommercio Oderzo - Motta di Livenza (`assets/locandina/confcommercio-oderzo-motta.png`) e la Fondazione Giacomini (`assets/locandina/fondazione-giacomini.png`), con "Fondazione Ada e Antonio Giacomini" in piccolo sotto il disegno.
- PDF riesportato (`stampa/Locandina-A3plus.pdf`); i due QR si leggono dal PDF.
- **Da allineare:** i caroselli del 19 ("Sotto la Loggia", senza la lettura a indizi) e del 24 (con la discesa di Babbo Natale) dicono ancora le cose di prima. Così l'8 ha "[ora]" al posto delle 17.45.

---

# 1° dicembre: programma di sabato 5 per WhatsApp

- **Nuova immagine** `pagine/WhatsApp-5dicembre.html`, PNG `post/2026-12-05-whatsapp.png` (1080×1350, si riesporta con `#png`).
- **Stile del Push Day:** fondo verde-loggia, filo di lampadine in alto, casella "sab 5" rossa.
- **Testi:** "Sabato 5 dicembre · si accendono le luci di Motta · Piazza Luzzatti · dalle 15.00". Poi quattro righe:
  - 15.00 laboratori e animazione con l'elfo e canti del coro dell'asilo;
  - 17.00 si accendono l'albero e le luminarie;
  - a seguire la Unbrassed Band;
  - tutta la sera la pista di pattinaggio gratis per l'inaugurazione.
- In fondo @associazione_vivimotta e #mottanatale.
- **Da confermare:** la pista gratis per l'inaugurazione viene dai dati del 20 novembre (carosello Push Day), ma non è nelle correzioni alla locandina del 1° dicembre.
- **Correzione, stesso giorno: la timeline dei bambini dell'asilo.** I canti non sono alle 15.00: i bambini si ritrovano alle 16.45 davanti alla Loggia e alle 17.00, dopo l'accensione, cantano due canti di Natale.
  - Immagine WhatsApp: nuova riga "16.45 · Bambini dell'asilo: ritrovo davanti alla Loggia", e la riga delle 17.00 è diventata "Si accendono l'albero e le luminarie, poi i bambini dell'asilo cantano due canti di Natale". Testi accorciati perché tutto stia sopra il piede. PNG riesportato.
  - Locandina A3+, riga del 5: "15.00 laboratori e animazione per i bambini · 17.00 accensione dell'albero e delle luminarie con i canti dei bambini dell'asilo, a seguire musica dal vivo con la Unbrassed Band". PDF riesportato.

---

# 15 dicembre: targhetta A4 degli sponsor per le installazioni

- **Nuova targhetta** `pagine/Targhetta-Sponsor.html`, PDF `stampa/Targhetta-Sponsor-A4.pdf` (210×297 mm con 3 mm di abbondanza, quindi 216×303 mm). Stile del post sponsor: fondo verde-loggia, marchio panna-ocra, "Grazie ai nostri sponsor · che hanno acceso il Natale nel centro di Motta". Sotto, quattro caselle bianche con i loghi al 70% al massimo, poi @associazione_vivimotta e #mottanatale, e una fila di tessere in alto e in basso.
- **Loghi** in `assets/sponsor/`: Doc Elementi per mobili, Fratelli Bergamo automobili, VRG Impianti, Ottica & Optometria TMC. Il file del logo TMC aveva molto bianco intorno: è ritagliato in `ottica-tmc-ritagliato.jpg`, l'originale resta.
- **Da sostituire:** il logo Doc è di soli 155×93 pixel. Stampato largo circa 6 cm esce sgranato e serve un file più grande o vettoriale.
- **Aggiornamento, stesso giorno:**
  - **Frase** cambiata in "per aver reso possibile questa installazione".
  - **Versione orizzontale** (`#orizzontale`, PDF `stampa/Targhetta-Sponsor-A4-orizzontale.pdf`, 297×210 mm con 3 mm di abbondanza): testi a sinistra, loghi 2×2 a destra, otto tessere sopra e sotto.
  - **Post Instagram di ringraziamento** (`#post`, PNG `post/sponsor-grazie.png`, 1080×1350): marchio in alto, "Grazie ai nostri sponsor · per aver reso possibili le installazioni di Natale nel centro di Motta", loghi 2×2, tessere in fondo.
- **Correzione, stesso giorno:** la frase giusta, in tutte e tre le versioni, è "che sostengono il Natale nel centro di Motta", la stessa formula dei post sponsor su Instagram. Avevo messo per errore "per aver reso possibile questa installazione". PDF e PNG riesportati.
- **Gerarchia dei loghi, stesso giorno**, secondo il contributo degli sponsor (gli importi non si pubblicano), uguale in tutte e tre le versioni:
  - VRG Impianti in una casella grande a tutta larghezza, in alto;
  - Doc Elementi in una casella media a tutta larghezza;
  - Fratelli Bergamo e Ottica TMC affiancati in due caselle piccole uguali.

  Il logo Doc ha un'altezza fissa (80% della casella): il file è così piccolo che altrimenti restava più piccolo dei loghi del terzo livello. Ingrandito così, in stampa si vede ancora di più la bassa risoluzione: serve il file originale. PDF e PNG riesportati.
- **Gerarchia rivista, stesso giorno:** due livelli invece di tre. VRG Impianti da solo in una casella grande a tutta larghezza; sotto, Doc, Fratelli Bergamo e Ottica TMC in tre caselle uguali affiancate. Tolta l'altezza fissa del logo Doc. Vale per tutte e tre le versioni; PDF e PNG riesportati.

---

# 20 dicembre: letture danzanti del 23, nuove informazioni

- **Copertina:** "Per le vie del centro · dalle 18.00" al posto della partenza dalla Cartoleria.
- **Pagina 2, l'attività in primo piano:** "dalle 18.00 · Letture danzanti · racconti e danze tra le vie di Motta". Poi tre voci: letture dei Lettori Pirati; danze delle allieve del Centro Danza e Movimento; coreografie di Michela Casagrande, Giulia Defendi, Fernando Pasquini e Laura Zampieri. Tolto «Lo Schiaccianoci»: le musiche sono varie. Piede "Per le vie del centro".
- **Pagina 3, il percorso:** sei tappe, compreso il Grinch ora confermato.
  - Borgo Aleandro, da Cartoleria di Chiara e Tagliati X Il Successo: «Il carillon»;
  - Sottoportico del Torresin: «Fiocchi di neve»;
  - Davanti al Municipio: «Fate dei doni»;
  - Davanti al Duomo: «Barattoli di lucciole»;
  - Piazza dei Granai: «Il Grinch»;
  - Loggia: «Dolci bastoncini».

  Piede "Partenza da Borgo Aleandro".
- PNG `post/2026-12-23-giorno-{1,2,3}.png` riesportati; plugin rigenerato (comando "Nuovo: carosello mercoledì 23 dicembre").

---

# Vigilia in Piazza Luzzatti — 24 dicembre (22 dicembre)

- **Carosello del 24** (`pagine/CaroselloGiorno-24.html`, PNG in `post/2026-12-24-vigilia-1…6.png`): copertina più cinque attività spostate da altri giorni, in ordine di orario.
  - Mercatini tutto il giorno, 14.30 Mistero di Natale, 15.00 Concerto di Evoluzione Musica, 15.30 Babbo Natale con la slitta, 17.30 spettacolo di fuoco.
  - Il pomeriggio della Pro Loco è citato in copertina.
  - Casella del giorno a sinistra e marchio a destra, come nelle grafiche del 19 e del 20 (`testata: "casella-marchio"`).
- **Programma e locandina:** aggiornata la riga del 24; tolto il concerto di Evoluzione Musica dal 20, perché spostato. PDF della locandina riesportato.
- **Plugin Figma:** aggiunto il carosello del 24 e la storia del 24 (`GIORNO_24`, `STORIA_24`), ora 30 template. Provato su un Figma simulato, non nell'app vera.
- **Storia del 24** (`pagine/Storia-24.html`, PNG in `post/2026-12-24-vigilia-storia.png`): da pubblicare la mattina della Vigilia, con gli orari in una sola frase e la fascia in basso libera per lo sticker.
- **Unione con main (22 dicembre):** il lavoro era su un ramo partito dal 20 novembre. Tenute le versioni di main per gli altri giorni, portate solo le parti del 24.
  - Il carosello del 24 non è più in `figma/sorgente/giorni.json`: viene da `GIORNO_24`. Il comando "Nuovo: caroselli dei giorni" lo crea da lì; "Nuovo: carosello giovedì 24 dicembre (la Vigilia)" crea carosello e storia.
  - Tolto il concerto di Evoluzione Musica anche dal carosello del 20 (ora tre pagine) e dalla locandina; sistemata la riga del 24 nella locandina con gli orari in grassetto.
  - Tolti i PNG ormai superati `post/2026-12-24-giorno-1…3.png` ("Tanti auguri in piazza") e `post/2026-12-20-giorno-4.png`.
