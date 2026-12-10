# La crittografia a chiave pubblica in 5 livelli

**In breve**
- **L'idea:** ognuno ha due chiavi legate. La **pubblica** la usa chiunque, per chiuderti un messaggio o verificare la tua firma; la **privata** ce l'hai solo tu: apre e firma.
- Regge perché certe operazioni sono facili in un verso e quasi impossibili da invertire, salvo per chi conosce un segreto.
- I livelli misurano la competenza, non l'età: L1 è l'intuizione, non una favola.
- **Oggi (15 minuti):** rispondi alle cinque *Verifiche* senza rileggere; soluzioni in fondo.

---

## Livello 1 · L'intuizione (il "bambino" di WIRED)

*Per cominciare:* aprendo il registro elettronico vedi un lucchetto nella barra dell'indirizzo. Il tuo computer non ha mai incontrato il server della scuola: come si parlano in segreto, con tutta la rete in ascolto?

Il problema è antico. Svetonio (*Divus Iulius* 56) racconta che Cesare, nei messaggi riservati, scriveva D al posto di A, e così via. Ma il destinatario doveva conoscere il trucco *prima*: una chiave sola, concordata di persona. Online, con siti mai visti, non si può.

L'idea nuova: distribuisci a chiunque **lucchetti aperti** col tuo nome e tieni per te l'unica chiave. Chi vuole scriverti chiude la scatola con un tuo lucchetto: uno scatto, e nemmeno lui può riaprirla. Solo tu. Il lucchetto è la **chiave pubblica**; la chiave in tasca, la **privata**.

**Verifica:** se qualcuno ruba uno dei tuoi lucchetti aperti, che danno ti fa? E se perdi la chiave?

⤴ *Il livello 2 aggiunge* il secondo uso della coppia (la firma) e perché dal lucchetto non si ricava la chiave.

## Livello 2 · Il meccanismo (l'adolescente)

*Per cominciare:* su WhatsApp hai letto che i messaggi sono "crittografati end-to-end". Che cosa c'è sotto?

- **Crittografia simmetrica** (Cesare, Enigma, un PDF protetto da password): una sola chiave segreta, la stessa per chiudere e per aprire.
- **Crittografia asimmetrica**, o a chiave pubblica: una **coppia** di chiavi generate insieme e legate da un rapporto matematico. Due usi:
  1. **Cifrare** → riservatezza. Chi ti scrive usa la tua chiave pubblica; solo la tua privata decifra.
  2. **Firmare** → autenticità e integrità. Con la privata calcoli una firma sul documento; chiunque, con la tua pubblica, verifica che viene da te e che nessuno ha toccato una virgola. È la firma digitale con smart card o firma remota.
- **Perché dalla pubblica non si ricava la privata:** funzioni "a senso unico con botola". 61 × 53 = 3233 lo fai a mano in un minuto; dato 3233, trovare i due primi richiede tentativi. Con numeri di 600 cifre non si finirebbe mai, per quanto ne sappiamo. Chi ha creato le chiavi conosce i fattori: è la sua botola.
- **Nella pratica** (WhatsApp, il browser) la chiave pubblica serve a concordare una chiave segreta comune e a dimostrare chi c'è dall'altra parte; poi i dati viaggiano in simmetrico, molto più veloce. Il lucchetto del livello 1 era quindi vero, ma parziale.

**Analogia e suo limite:** la firma digitale è come un **sigillo**: solo tu hai l'anello, tutti ne conoscono l'impronta. Ma il sigillo è identico su ogni lettera e si può staccare o ricalcare (gli archivi medievali sono pieni di falsi). La firma digitale si calcola *dal testo*: cambia per ogni documento, e basta una virgola diversa perché non verifichi più.

**Non-esempio:** la tua firma autografa scansionata e incollata in un PDF. È un'immagine: si copia, e non dipende dal testo.

**Verifica:** chi usa la chiave pubblica, e per fare che cosa? (a) il cifrario di Cesare; (b) il lucchetto del registro elettronico; (c) la firma scansionata nel PDF; (d) un verbale firmato con la smart card.

⤴ *Il livello 3 aggiunge* il nome esatto di "facile in un verso, difficile nell'altro": aritmetica modulare, RSA, funzioni hash.

## Livello 3 · Il modello formale (l'universitario)

*Per cominciare:* il cifrario di Cesare è già matematica. Con A=0, B=1 … Z=25 vale c = m + 3 (mod 26): "mod 26" vuol dire che l'alfabeto è circolare, dopo la Z si torna alla A. Invertirlo è banale, si sottrae 3. E se al posto della somma mettessimo una potenza?

**RSA** (Rivest, Shamir, Adleman, 1977; Clifford Cocks, al GCHQ, l'intelligence britannica delle comunicazioni, ci era arrivato in segreto nel 1973, ma si seppe solo nel 1997):
1. Scegli due primi p, q. Calcola n = p·q e φ(n) = (p−1)(q−1).
2. Scegli e senza fattori comuni con φ(n); calcola d tale che e·d ≡ 1 (mod φ(n)).
3. Chiave pubblica: (n, e). Chiave privata: d (e i fattori p, q).
4. Cifrare: c = mᵉ mod n. Decifrare: m = cᵈ mod n. Funziona grazie al teorema di Eulero: m^(e·d) ≡ m (mod n).

*Esempio a mano:* p = 3, q = 11 → n = 33, φ = 20; e = 3, d = 7 (3·7 = 21 ≡ 1 mod 20). Messaggio m = 4: c = 4³ = 64 ≡ 31 (mod 33). Decifro: 31 ≡ −2, e (−2)⁷ = −128 ≡ 4 (mod 33). Torna. Per calcolare d serve φ(n), cioè i fattori di n: con 33 è un gioco; con un n di 2048 bit (617 cifre) nessun algoritmo classico noto ci riesce in tempi umani.

**Firma.** Si firma l'**impronta** (hash) del documento, un numero corto h calcolato dal testo: s = hᵈ mod n, e chiunque verifica che sᵉ ≡ h (mod n). Nell'RSA da manuale firmare *somiglia* a "cifrare con la privata", ma è una coincidenza di RSA, non la definizione: in altri schemi non è così.

*Analogia e suo limite:* nel 1610 Galileo mandò a Keplero "smaismrmilmepoetaleumibunenugttauiras", anagramma di *Altissimum planetam tergeminum observavi*: fissava la priorità senza rivelare la scoperta, come un'impronta. Ma l'anagramma conserva le lettere, quindi frasi diverse possono condividerlo (Keplero, con una lettera di scarto, ci lesse un annuncio sulle lune di Marte). Un hash cambia del tutto per una virgola, e trovare due testi con la stessa impronta è praticamente impossibile.

**Ipotesi del modello:** fattorizzare è difficile (nessuno l'ha dimostrato); l'RSA da manuale è deterministico, quindi nella realtà si usa sempre con un riempimento casuale (*padding*); la chiave pubblica deve essere davvero del destinatario.

**Verifica:** con la stessa chiave (n = 33, e = 3) cifra m = 5, poi decifra con d = 7. Quale ipotesi crolla se qualcuno ti passa una chiave pubblica falsa?

⤴ *Il livello 4 aggiunge* dove il modello del manuale si rompe: fiducia, implementazioni, computer quantistici.

## Livello 4 · Lo specialista (il dottorando)

- **La fiducia.** La matematica garantisce che una firma corrisponde a una chiave, non che la chiave sia di Maria Rossi. Se qualcuno si mette in mezzo e ti passa la sua chiave al posto di quella del destinatario, legge tutto (attacco *man-in-the-middle*). Le soluzioni: **autorità di certificazione** che firmano certificati, documenti che legano una chiave a un'identità (è il modello del web e della firma digitale qualificata europea, regolamento eIDAS); oppure il controllo diretto tra persone, come il "codice di sicurezza" che WhatsApp ti fa confrontare con un contatto. Chi certifica il certificatore? Alla fine, un atto di fiducia.
- **Le implementazioni.** Gli attacchi riusciti colpiscono di rado la matematica, spesso il contorno. Bleichenbacher (1998) decifrava messaggi RSA interrogando un server e osservando i suoi errori di *padding*; la stessa famiglia di attacchi è riemersa nel 2017 (l'attacco ROBOT). Kocher (1996) mostrò che si può ricavare una chiave misurando i *tempi* di calcolo (attacchi "a canale laterale").
- **Il computer quantistico.** L'algoritmo di Shor (1994) fattorizzerebbe in modo efficiente su un computer quantistico grande e corretto dagli errori, che oggi non esiste: RSA e curve ellittiche cadrebbero. Simmetrica e hash reggono allungando le chiavi. Il rischio concreto è "raccogli oggi, decifra domani". La risposta è la **crittografia post-quantistica**: algoritmi classici basati su altri problemi (reticoli, hash), standardizzati dal NIST, l'ente americano degli standard, nell'agosto 2024 (ML-KEM per lo scambio di chiavi; ML-DSA e SLH-DSA per le firme). Da non confondere con la "crittografia quantistica", che usa la fisica.

**Verifica:** un collega dice: "Con il quantistico tutta la crittografia è morta". Che cosa c'è di vero e che cosa di falso?

⤴ *Il livello 5 aggiunge* ciò che nessuno sa ancora.

## Livello 5 · Tra pari (l'esperto)

Qui non si spiega, si discute. Quattro questioni aperte a dicembre 2026:

- **Le fondamenta sono congetture.** Nessuno ha dimostrato che esistano funzioni a senso unico: implicherebbe P ≠ NP, il più famoso problema aperto dell'informatica teorica. Ci fidiamo della fattorizzazione perché resiste da decenni a sforzi enormi, non perché sia provata.
- **Il calendario quantistico.** Le stime scendono: Gidney (Google, maggio 2025) calcola RSA-2048 in meno di una settimana con meno di un milione di qubit (bit quantistici) "rumorosi" (nel 2019 ne servivano 20 milioni); stime del 2026, con ipotesi ancora da dimostrare, scendono a decine di migliaia. Le macchine reali hanno centinaia o poche migliaia di qubit. La roadmap UE (giugno 2025) e il NIST convergono: prime scadenze nel 2030, abbandono di RSA e curve ellittiche entro il 2035. Ma le nuove ipotesi sono giovani: SIKE, ancora in gara al NIST, fu rotta nel 2022 in circa un'ora su un portatile (Castryck e Decru). Per questo si migra in modo **ibrido**, classico più post-quantistico (Chrome lo fa di default dal 2024).
- **La politica.** Il regolamento UE sugli abusi sui minori online (detto "Chat Control") discute da anni la scansione dei messaggi cifrati; nel novembre 2025 il Consiglio ha ripiegato sulla scansione volontaria, e in autunno 2026 il nodo dei messaggi privati restava aperto. Per la maggior parte dei crittografi, qualunque scansione del contenuto svuota la garanzia end-to-end.
- **Il ponte con il tuo mestiere: la diplomatica digitale.** Una firma vale finché la chiave resta segreta, il certificato è valido e l'algoritmo regge. Come si conserva per un secolo l'autenticità di un atto firmato oggi, se fra vent'anni RSA sarà rotto? Rinnovando marche temporali e firme d'archivio: un problema su cui archivisti e diplomatisti (il progetto InterPARES di Luciana Duranti) lavorano da oltre vent'anni. Lorenzo Valla smascherò la Donazione di Costantino (1440) con la filologia; la firma digitale prova l'autenticità con la matematica, ma solo finché la matematica regge.

**Verifica (da pari):** se dovessi garantire per cent'anni l'autenticità di un documento firmato oggi, ti fideresti della firma, dell'archivio o di entrambi? Qual è l'argomento più forte contro la tua scelta?

*La mia conoscenza ha una data limite e questa frontiera si muove in fretta: per aggiornarti cerca "post-quantum migration 2027", "NIST PQC" e "Chat Control trilogue".*

---

## Il filo, gli equivoci, il prossimo passo

**Il filo:** a ogni livello è la stessa asimmetria. Due chiavi; un'operazione che chiunque fa facilmente in un verso e che solo chi ha il segreto sa invertire. Cambia la risoluzione: lucchetto → coppia di chiavi e botola → RSA e aritmetica modulare → fiducia, implementazioni, quantistico → congetture e scelte politiche.

**L'equivoco tipico a ogni gradino**
- L1→L2: "la chiave pubblica va tenuta nascosta" (è fatta per essere distribuita).
- L2→L3: "la firma digitale è l'immagine della firma"; "con la chiave pubblica si cifra tutto il messaggio".
- L3→L4: "firmare = cifrare con la chiave privata"; "l'RSA del manuale è sicuro così com'è".
- L4→L5: "il quantistico rompe tutta la crittografia"; "post-quantistico = quantistico".

**Per andare avanti:** Simon Singh, *Codici & segreti* (BUR Rizzoli; orig. *The Code Book*, 1999): la storia della crittografia raccontata da narratore, da Maria Stuarda alla Lineare B, fino alla chiave pubblica e al GCHQ. Con poco tempo, leggi solo il capitolo sulla chiave pubblica (un paio d'ore).

**Se vuoi continuare** posso collocarti sulla scala con cinque domande, costruirti il ponte al livello successivo (per esempio L2→L3: aritmetica modulare e RSA a mano in tre settimane) o interrogarti, una domanda alla volta. E una prova da insegnante: spiega il livello 1 a una classe in tre minuti; spiegare un livello più in basso è il test più severo.

### Soluzioni delle verifiche
- **L1.** Nessun danno: i lucchetti aperti sono fatti per girare, e servono solo a chiudere qualcosa *per te*. Se perdi la chiave, nessuno, nemmeno tu, riaprirà le scatole già chiuse.
- **L2.** (a) No, è simmetrico. (b) Sì: per concordare una chiave segreta e dimostrare l'identità del server. (c) No: è un'immagine. (d) Sì: firma.
- **L3.** c = 5³ = 125 ≡ 26 (mod 33), e 26⁷ mod 33 = 5. Con una chiave falsa crolla l'ipotesi che (n, e) sia del destinatario: stai cifrando per l'impostore.
- **L4.** Vero: un computer quantistico abbastanza grande romperebbe RSA e curve ellittiche, anche a posteriori sul traffico registrato. Falso: simmetrica e hash reggono con chiavi più lunghe, e gli standard post-quantistici esistono dal 2024.
- **L5.** Nessuna risposta unica; una buona risposta tocca marche temporali rinnovate, catena di custodia, fiducia nell'archivio.

*Fonti:* date e dati recenti verificati con ricerche web in questa sessione; il resto sono classici citati a memoria; i conti RSA ricontrollati con un programma.
