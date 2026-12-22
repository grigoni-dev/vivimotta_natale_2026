# Template Figma di Motta Natalè

Il plugin in `plugin/` costruisce dentro un file Figma tutto il necessario per produrre i post della campagna. Funziona con il piano gratuito di Figma.

## Cosa crea

- **Stili di colore** `Motta/verde-loggia`, `Motta/rosso`, … : i dieci colori del sistema.
- **Stili di testo** `Motta/titolo-l`, `Motta/frase`, `Motta/info`, … : Bodoni Moda e Archivo con le misure giuste.
- **Pagina "Motta Natalè · Componenti":**
  - le 20 tessere;
  - le otto versioni del marchio (quattro su due righe, quattro su una riga);
  - l'albero e la stella;
  - le illustrazioni: pattino, panettone, i due corridori.
- **Una pagina per ogni tipo di contenuto**, con post a misura reale, testi modificabili e livelli con il nome di cosa contengono:
  - Annuncio;
  - Programma (4 pagine);
  - Push Day, 5 dicembre (5 pagine, con il filo di lampadine);
  - Il giorno: esempio sul 12 dicembre (3 pagine, con la fascia di tessere) e Vigilia del 24 dicembre (6 pagine, con i testi definitivi);
  - Storie: esempio sul 5 e storia del 24 dicembre;
  - Pista di pattinaggio;
  - Giostra dei cavalli;
  - Botteghe: copertina, scheda e articolo; sotto, i 4 caroselli con i 40 negozi già scritti (mancano le foto);
  - Sponsor;
  - Offerto da;
  - Caccia a Zenzerino;
  - Smaltiamo il panettone: post e storia;
  - Auguri: Natale e buon anno, post e storia.

## Come si avvia (una volta sola)

I plugin "in sviluppo" funzionano solo nell'**app desktop di Figma**, non dal browser.

1. Scarica l'app desktop da figma.com/downloads e accedi.
2. Crea un nuovo file di design, per esempio "Motta Natalè 2026".
3. Dal menu: **Plugins → Development → Import plugin from manifest…** e scegli il file `figma/plugin/manifest.json` di questo progetto.
4. Avvia il plugin: **Plugins → Development → Motta Natalè – template → Crea tutto (file nuovo)**.

In qualche secondo compaiono le pagine. Se manca un font, in basso compare un avviso e il plugin usa un sostituto. Bodoni Moda e Archivo sono su Google Fonts e Figma li ha già.

**Bodoni Moda robusto: installa prima i font.** Il Bodoni Moda di Figma (da Google Fonts) ha solo l'asse del peso e disegna sempre la versione da titolo, con linee troppo sottili. Per questo il plugin usa **Bodoni Moda 11pt**, una versione fissata alla dimensione ottica robusta, che va installata sul computer:
1. apri la cartella `design-system/font/`;
2. fai doppio clic su ogni file `.ttf` e scegli **Installa**;
3. chiudi e riapri Figma, poi avvia il plugin.

Se il plugin non trova Bodoni Moda 11pt, usa il Bodoni Moda di Figma e te lo segnala con un avviso. Gli stili di testo `Motta/…` già creati si aggiornano al nuovo font, e con loro i template già fatti.

"Crea tutto" si avvia **una volta per file**: ogni avvio aggiunge tutte le pagine di nuovo. Gli stili, invece, vengono aggiornati e non duplicati.

**File già fatto con una versione precedente** (con la pagina unica "Template"): usa **Aggiorna questo file**.
- Sposta ogni cornice della pagina Template nella pagina del suo tipo, riconoscendola dal nome. Le modifiche già fatte (orari, testi, foto) restano.
- Poi aggiunge solo quello che manca: gli auguri e i 40 negozi.
- Se la pagina Template resta vuota la cancella. Le cornici rinominate a mano restano lì e il plugin lo segnala.
- Si può rilanciare: non duplica niente.
- Se nel menu non vedi i comandi nuovi, reimporta `figma/plugin/manifest.json`.

## Contenuti nuovi in un file già in uso

I comandi che iniziano con **Nuovo:** non toccano niente di quello che c'è già. Creano le cornici in una pagina "Motta Natalè · Nuovi – <data>", e se la pagina esiste le mettono sotto. Da lì le sposti dove vuoi e poi cancelli la pagina.
- **Nuovo: carosello Zenzerino**: 6 pagine (copertina della caccia, le tre versioni di Zenzerino in foto, Angela a colori, "Come si fa").
- **Nuovo: post giostra dei cavalli**: un post come quello della pista. Se nel file manca l'illustrazione della giostra, la aggiunge in fondo alla pagina Componenti.
- **Nuovo: carosello sabato 12 dicembre**: copertina, pomeriggio dei bambini (dalle 15.00), concerto di Natale (ore 17.00) con il logo dell'Orchestra di Fiati della Livenza in una casella bianca.
- **Nuovo: caroselli dei giorni (6, 8, 19, 20, 23, 24)**: un carosello per giorno, ognuno nella sua pagina "Motta Natalè · <giorno>". Se la pagina c'è già, il carosello va sotto quello che contiene. I testi sono in `figma/sorgente/giorni.json`, tranne il 24, che è `GIORNO_24` in `figma/sorgente/code.template.js`.
- **Nuovo: carosello sabato 19 dicembre (con il fuoco)**: solo il carosello del 19, con la tessera del fuoco nella pagina dello spettacolo. Serve se hai già creato i giorni prima che ci fosse il simbolo. Se nel file manca la tessera, la aggiunge in fondo alla pagina Componenti.
- **Nuovo: carosello mercoledì 23 dicembre (con il percorso)**: come sopra, per il 23, con la pagina delle tappe.
- **Nuovo: carosello giovedì 24 dicembre (la Vigilia)**: il carosello della Vigilia in Piazza Luzzatti (copertina e cinque attività, casella del giorno a sinistra e marchio a destra) e la storia del 24.
- **Nuovo: copertine delle storie in evidenza**: le 12 copertine 1080×1080, una per giorno del programma, nella pagina "Motta Natalè · Storie in evidenza" (due righe da sei). Se la pagina c'è già, vanno sotto. Per esportarle: PNG, 1x.

## I 40 negozi (pagina Botteghe)

- Una riga per ogni carosello (8, 15, 22 e 29 dicembre), con copertina, schede e articoli già scritti.
- Mancano solo le foto: si mettono come al punto 4 qui sotto.
- Le cornici che finiscono con "testo da confermare" hanno un testo preso da fonti online: va fatto controllare al negozio.
- I testi si cambiano in `figma/sorgente/botteghe.json`. Dopo la modifica si rigenera il plugin con lo script (vedi in fondo), oppure si corregge direttamente in Figma.

## Come si fa un post nuovo

1. Nella pagina Template, **duplica** il template del formato che ti serve (seleziona la cornice, poi Cmd+D) e trascinalo da parte.
2. **Testi:** fai doppio clic e scrivi. Gli stili restano agganciati.
3. **Numero e colore del giorno:** cambia il numero nell'arco. Per il colore, seleziona la cornice "Arco del giorno" e scegli lo stile di colore fisso di quel giorno (vedi `design-system/design-system.md`).
4. **Foto** (vetrina, articolo, installazione): seleziona la cornice "Foto … (Fill → Image)", poi nel pannello Fill clicca il campione di colore, passa a **Image** e carica la foto. Cancella il livello "Indicazione foto (da cancellare)".
5. **Loghi degli sponsor:** trascina il logo nella casella bianca, entro il riquadro tratteggiato (al massimo il 70% della casella), poi cancella il riquadro e la scritta "logo".
6. **Marchio:** è un'istanza del componente. Per cambiarne la versione (per esempio su un fondo rosso) usa lo scambio di istanza nel pannello a destra e scegli `Marchio/panna`.
7. **Caccia a Zenzerino:** sposta la tessera Zenzerino in un punto diverso a ogni post, scambiandola con un'altra tessera.
8. **Carosello di un giorno nuovo:** duplica tutte le pagine del carosello "Il giorno" insieme, così la fascia di tessere resta continua.
   - Cambia il numero nell'arco e nella casella in alto a destra.
   - Colora l'arco e la casella con il colore fisso del giorno. Il fondo non deve mai essere lo stesso colore: se il giorno è `verde-loggia`, usa il fondo `rosso`.
   - Se servono più attività, duplica l'ultima pagina e spostala a destra di 1080 px. Poi correggi la fascia: trascina le tessere di mezza casella perché combacino con la pagina prima.

## Esportare per Instagram

Seleziona la cornice del post. In basso a destra, in **Export**, scegli **PNG**, **1x**, poi **Export**. Le cornici sono già a 1080×1350 (post) e 1080×1920 (storie).

## Se si cambia il design system

I file SVG di tessere, marchio e albero sono incorporati nel plugin. Se cambiano, rigenera il plugin dalla cartella del progetto:

```
python3 figma/sorgente/genera.py
```

Poi avvialo in un file nuovo. Per cambiare l'impaginazione si modifica `figma/sorgente/code.template.js`, non `plugin/code.js`, che viene riscritto dallo script.
