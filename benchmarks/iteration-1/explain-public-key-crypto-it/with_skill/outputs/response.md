# La crittografia a chiave pubblica in 5 livelli

**L'idea centrale**, la stessa in tutti e cinque i livelli: due persone possono scambiarsi messaggi segreti, e firmarli, senza essersi mai accordate prima su un segreto comune. Ognuno ha due chiavi. La **pubblica** la dà a tutti e serve a chiudere (o a verificare una firma). La **privata** la tiene per sé e serve ad aprire (o a firmare). Dalla pubblica non si riesce a ricavare la privata.

Nei video di WIRED ogni livello ha un'età, ma qui i livelli misurano quanto si conosce l'argomento, non l'età di chi ascolta. Anche il livello 1 è scritto per un'adulta: cambia il grado di dettaglio, non il tono. Gli esempi vengono dal tuo mondo. Parto dall'ipotesi che su questo tema tu sia all'inizio; se non è così, salta pure avanti.

---

## Livello 1 · Il bambino: l'intuizione

*Domanda d'apertura:* come si manda un segreto a qualcuno che non si è mai incontrato?

Svetonio (*Divus Iulius* 56) racconta che nelle lettere a Cicerone e agli amici Cesare scriveva le cose riservate *per notas*: ogni lettera diventava quella tre posti più avanti, D al posto di A. Il sistema funziona solo se chi legge conosce già il trucco. Ma il trucco come glielo comunichi? Se lo affidi al messaggero, il messaggero lo legge. Fino agli anni Settanta del Novecento era così: per comunicare in segreto bisognava essersi già scambiati un segreto.

La soluzione a chiave pubblica funziona così. Distribuisci a chiunque dei **lucchetti aperti** con il tuo nome e tieni per te l'unica **chiave**. Chi vuole scriverti chiude la busta con un tuo lucchetto: per chiuderlo basta uno scatto, senza chiave. Da quel momento nemmeno il mittente può riaprirla. Solo tu puoi farlo. Il lucchetto è la chiave pubblica; la chiave vera è la privata. *(È una semplificazione: nella realtà il "lucchetto" è un numero che si copia all'infinito.)*

*Mettiti alla prova:* un collega intercetta la busta, e in tasca ha anche lui uno dei tuoi lucchetti. Può leggerla? Perché?

⤴ *Il livello 2 aggiunge:* come si fabbrica un lucchetto fatto di matematica, e il secondo uso delle due chiavi, cioè la firma.

---

## Livello 2 · L'adolescente: il meccanismo

*Domanda d'apertura:* hai mai ricevuto dalla segreteria un file **.p7m**, o visto *https* accanto all'indirizzo del registro elettronico? In entrambi i casi stai già usando la crittografia a chiave pubblica.

**Come funziona.** Le due chiavi nascono insieme e sono legate da una **funzione a senso unico con botola**: un'operazione facile da fare e difficilissima da disfare, a meno di conoscere un'informazione segreta, la "botola". Moltiplicare 61 × 53 = 3233 richiede un minuto. Risalire da 3233 a 61 e 53 richiede invece tentativi. Con numeri di più di 600 cifre la moltiplicazione resta istantanea, mentre trovare i fattori è fuori dalla portata di qualunque computer classico che conosciamo. La chiave pubblica contiene il prodotto, la privata si ricava dai fattori. *(Questo è il sistema RSA. Le curve ellittiche usate da WhatsApp sfruttano un'altra botola, ma l'idea è la stessa.)*

**I due usi.**
- **Riservatezza:** chi ti scrive cifra con la *tua* chiave pubblica, e solo la *tua* privata decifra.
- **Firma:** tu firmi con la tua privata, e chiunque verifica con la tua pubblica. È quello che contiene il .p7m. Il sigillo di ceralacca è uguale su ogni lettera; la firma digitale invece dipende dal testo esatto: se cambia una virgola, la verifica fallisce.

**Un'analogia, e dove non regge.** Nel *Simposio* (191d) Aristofane dice che ciascuno di noi è un *sýmbolon*: una metà che combacia solo con l'altra. Le due chiavi sono proprio così: due metà nate insieme. *Ma l'analogia cede nel punto decisivo.* Guardando metà di una tessera si può intagliare l'altra, mentre la chiave pubblica si mostra a tutto il mondo e nessuno riesce lo stesso a ricostruire la privata. L'invenzione sta tutta in questa asimmetria: per questo la si chiama anche crittografia *asimmetrica*.

**Un non-esempio.** Penelope mette alla prova Odisseo con il segreto del letto costruito sul tronco d'ulivo. È un'autenticazione con un **segreto condiviso**, come il cifrario di Cesare o la password del registro: per dimostrare di conoscerlo, Odisseo deve pronunciarlo, e da quel momento il segreto non è più tale. Con una firma digitale, invece, dimostri di possedere la chiave privata senza mai mostrarla.

**Il caso che sorprende.** E se qualcuno mettesse in giro lucchetti con il *tuo* nome, tenendo lui la chiave? È l'*Anfitrione* di Plauto: Alcmena non distingue Giove dal marito. In rete si chiama attacco *man-in-the-middle*, ed è il motivo per cui esistono i **certificati**: un'autorità di fiducia firma la dichiarazione "questa chiave pubblica appartiene a Maria Rossi". Per la firma digitale italiana queste autorità sono i certificatori qualificati elencati da AgID.

*Mettiti alla prova:* quale chiave, e di chi, serve per (a) mandare a un collega un voto riservato; (b) dimostrare che una circolare l'ha firmata davvero la dirigente?

⤴ *Il livello 3 aggiunge:* la matematica esatta e che cosa vuol dire, con precisione, "difficile".

---

## Livello 3 · Lo studente universitario: il modello formale

*Domanda d'apertura:* rendiamo esatta la storia del lucchetto, con **RSA** (Rivest, Shamir, Adleman, 1977) e i numeri del livello 2. Qui *a* mod *n* indica il resto della divisione di *a* per *n*, come sul quadrante dell'orologio (15 mod 12 = 3).

**Chiavi.** Si scelgono due primi segreti, p = 61 e q = 53, e si calcola n = 3233. Poi φ(n) = (p − 1)(q − 1) = 3120: per calcolarlo bisogna conoscere p e q, e la botola è questa. Si sceglie e = 17, primo con 3120, e si trova d tale che e · d ≡ 1 (mod 3120). Risulta d = 2753, perché 17 · 2753 = 46801 = 15 · 3120 + 1. **Chiave pubblica (3233, 17); chiave privata 2753.**

**Cifrare e decifrare** m = 1265, l'anno di nascita di Dante:
- c = 1265¹⁷ mod 3233 = **1818**
- 1818²⁷⁵³ mod 3233 = **1265** ✓

Il conto torna per il teorema di Eulero: se e · d = 1 + k · φ(n), allora m^(e·d) ≡ m (mod n).

**Ipotesi.** Trovare d conoscendo solo (n, e) equivale a fattorizzare n. Che fattorizzare sia difficile, però, è una *congettura*, non un teorema. Nella pratica n ha 2048 bit, cioè 617 cifre. Il record pubblico di fattorizzazione che conosco è RSA-250 (829 bit, 2020).

**Dove crolla il modello da manuale: una prova da filologa.** Cifriamo il quadrato del SATOR lettera per lettera (A = 1, B = 2, …):
- SATOR → 615 · 1 · 3023 · 3031 · 2100
- ROTAS → 2100 · 3031 · 3023 · 1 · 615
- TENET → 3023 · 3086 · 2549 · 3086 · 3023

Il palindromo resta palindromo e la A diventa sempre 1. RSA "nudo" è **deterministico**: equivale a una sostituzione monoalfabetica, e il Legrand dello *Scarabeo d'oro* di Poe lo romperebbe contando le frequenze delle lettere. Per questo nella pratica:
1. si aggiunge casualità al messaggio (*padding* OAEP). La sicurezza richiesta si chiama **indistinguibilità**: chi attacca non deve capire nemmeno quale di due messaggi, scelti da lui, è stato cifrato;
2. la chiave pubblica serve solo a concordare una **chiave di sessione** (con lo scambio di Diffie–Hellman del 1976, o con la sua versione sulle curve ellittiche). Il testo viaggia poi con un cifrario simmetrico veloce come AES, un "Cesare" moderno e robusto. È la **cifratura ibrida**;
3. firmare *non* vuol dire "cifrare con la privata": si firma un'impronta del testo (*hash*) con schemi dedicati (RSA-PSS, ECDSA, Ed25519);
4. i certificati formano una catena (**PKI**): il browser si fida di poche autorità radice, che garantiscono per le altre.

*Mettiti alla prova:* con p = 5, q = 11, e = 3, calcola n, φ(n) e d, poi cifra m = 4. La soluzione è in fondo.

⤴ *Il livello 4 aggiunge:* dove anche il modello corretto cade nel mondo reale.

---

## Livello 4 · Il dottorando: lo specialista

*Domanda d'apertura:* il livello 3 dà per scontate tre cose: un'implementazione che non lascia trapelare nulla, numeri davvero casuali, un problema che resta difficile. Tutte e tre sono cadute, in casi documentati.

1. **L'implementazione parla.** Kocher (1996) mostrò come ricavare chiavi private misurando i *tempi* di calcolo. Bleichenbacher (1998) mostrò come decifrare messaggi RSA osservando solo se il server rispondeva "padding corretto" o "padding errato", e lo stesso attacco è ricomparso nel 2017 (ROBOT). Le definizioni formali di sicurezza (IND-CCA2) servono proprio a questo.
2. **La casualità si inceppa.** Nel 2012 due gruppi di ricerca (Heninger e colleghi; Lenstra e colleghi) raccolsero milioni di chiavi RSA pubbliche da Internet. Molte, generate soprattutto da router e altri dispositivi con poca casualità, condividevano un fattore primo: bastava un massimo comun divisore per romperle.
3. **La difficoltà non è eterna.** Su un computer quantistico grande e corretto dagli errori, l'algoritmo di Shor (1994) rompe RSA, Diffie–Hellman e le curve ellittiche. Per questo esiste la **crittografia post-quantistica**: algoritmi che girano sui computer di oggi, basati su problemi che non si sanno risolvere nemmeno con un computer quantistico. Nell'agosto 2024 il NIST ha pubblicato FIPS 203 (ML-KEM, per lo scambio di chiavi, basato sui reticoli), FIPS 204 (ML-DSA, firme su reticoli) e FIPS 205 (SLH-DSA, firme basate solo su funzioni hash). Nel marzo 2025 ha scelto HQC (basato sui codici correttori) come riserva di ML-KEM.

**Come sappiamo che un algoritmo è sicuro?** Come per un'attribuzione filologica: per consenso, dopo anni di tentativi pubblici di confutarla. E a volte il consenso crolla. Nel 2022 SIKE, arrivato al quarto round del NIST, fu rotto da Castryck e Decru con un attacco classico su un comune computer. Lo stesso anno cadde la firma Rainbow, una delle finaliste (Beullens, *Breaking Rainbow takes a weekend on a laptop*).

**Il dibattito aperto: ibrido o puro?** Google, Cloudflare e le agenzie di sicurezza tedesca (BSI) e francese (ANSSI) affiancano un algoritmo classico e uno post-quantistico (in TLS: X25519MLKEM768). Per rompere la connessione bisogna rompere entrambi, e dopo SIKE è un'assicurazione sensata. L'agenzia statunitense NSA (CNSA 2.0) accetta invece ML-KEM da solo: l'ibrido aggiunge complessità, e quindi spazio per errori come quelli del punto 1.

**Perché migrare adesso: le lettere di Maria Stuarda.** Una cinquantina di lettere cifrate che Maria scrisse in prigionia tra il 1578 e il 1584 sono rimaste per secoli alla Bibliothèque nationale de France, catalogate in modo errato. Le hanno decifrate solo nel 2022–23 Lasry, Biermann e Tomokiyo (*Cryptologia*, 2023). È *harvest now, decrypt later* in versione storica: chi oggi registra traffico cifrato potrà leggerlo quando avrà un computer quantistico. La disuguaglianza di Mosca lo riassume così: se gli anni in cui un dato deve restare segreto, più gli anni necessari per migrare, superano gli anni che mancano al computer quantistico, si è già in ritardo.

*Mettiti alla prova (esercizio critico):* "Finché non esiste un computer quantistico, RSA è sicuro." Che cosa c'è di vero, e che cosa manca?

⤴ *Il livello 5 aggiunge:* le domande ancora aperte.

---

## Livello 5 · L'esperto: conversazione tra pari

*Domanda d'apertura:* secondo te la questione aperta più importante è matematica, ingegneristica o politica? *(Ho verificato i fatti recenti con ricerche web il 9 dicembre 2026; alcune notizie hanno pochi giorni.)*

- **Le fondamenta.** Che esistano funzioni a senso unico è un'ipotesi non dimostrata: se esistono, allora P ≠ NP, e anche quella resta una questione aperta. Della fattorizzazione non si sa nemmeno se sia NP-difficile. I reticoli offrono garanzie teoriche più forti (Ajtai 1996; Regev 2005), ma gli standard usano reticoli *strutturati*, più efficienti e con garanzie più deboli.
- **La notizia di questi giorni.** Il 30 novembre 2026 Anthropic ha pubblicato quattro articoli teorici, con dimostrazioni verificate al computer in Lean 4 e, secondo gli autori, trovate con l'aiuto dell'IA. Il principale è *Galactic quasi-polynomial quantum algorithms for integral and module lattices*: descrive algoritmi quantistici per alcuni reticoli strutturati che diventano veloci solo al crescere di un parametro che ML-KEM e ML-DSA tengono fisso. Ai parametri reali questi attacchi sono "galattici", cioè molto più lenti di quelli già noti. Cloudflare (*Post-quantum cryptography is still safe*, 1° dicembre 2026) conclude che gli standard reggono. Cala però la fiducia *a lungo termine* nei reticoli strutturati, e crescono le ragioni per diversificare (HQC, SLH-DSA) e per saper cambiare algoritmo in fretta. Due avvertenze: gli articoli non sono ancora passati per la revisione tra pari, e io sono un modello di Anthropic, quindi leggi anche commenti indipendenti. C'è un precedente: nell'aprile 2024 un preprint di Yilei Chen annunciò un attacco quantistico ai reticoli, ma un errore fu trovato in una decina di giorni.
- **Quando arriverà il "Q-day"?** Le stime scendono. Per rompere RSA-2048, nel 2019 si stimavano 20 milioni di qubit e 8 ore; secondo Gidney (maggio 2025) ne basterebbe meno di un milione, per meno di una settimana. Per le curve ellittiche a 256 bit, Google Quantum AI (marzo 2026) stima meno di mezzo milione di qubit e pochi minuti. Sono stime teoriche, non attacchi riusciti. Nel 2025 Google ricordava che le macchine con errori abbastanza bassi avevano solo da 100 a 1000 qubit.
- **La migrazione.** Secondo Cloudflare, al 1° dicembre 2026 il 73% del traffico umano verso la sua rete usava uno scambio di chiavi post-quantistico. Firme e certificati sono più indietro, perché pesano di più: una firma ML-DSA-44 occupa 2420 byte, una Ed25519 solo 64. La roadmap UE (giugno 2025) chiede di avviare la transizione entro il 2026, di proteggere le infrastrutture critiche entro il 2030 e di completarla entro il 2035. Il NIST (IR 8547, proposto nel 2024) prevede di deprecare dal 2030 le versioni più deboli di RSA e delle curve ellittiche e di vietarle tutte dal 2035.
- **I valori.** La cifratura *end-to-end* protegge giornalisti, dissidenti e anche i tuoi studenti, ma complica le indagini, comprese quelle sugli abusi sui minori. La proposta europea del 2022 detta "Chat Control" pone esattamente questa domanda: si può analizzare un messaggio sul telefono prima che venga cifrato e mantenere la promessa di riservatezza? La tecnica dice che cosa è possibile e a quale prezzo; la scelta resta politica. *(Non ho potuto verificare a che punto sia oggi il negoziato.)*
- **Una domanda per te.** Lorenzo Valla smascherò la Donazione di Costantino con la critica del testo. Un documento firmato oggi resta dimostrabilmente autentico finché regge l'algoritmo. Come se ne proverà l'autenticità nel 2080, quando RSA sarà rotto? Le risposte di oggi (marche temporali, firme rinnovate nel tempo, conservazione digitale a norma) sono soluzioni d'archivio più che matematiche. È un problema in cui servono crittografi quanto archivisti e filologi.

---

## Il filo comune

A ogni livello torna la stessa idea, con più dettaglio: chiudere è facile per tutti, aprire è possibile solo a chi conosce la botola. Al livello 1 è il lucchetto; al 2 la moltiplicazione; al 3 φ(n), che si calcola solo conoscendo p e q. Al 4 ci si chiede se la botola regga nel mondo reale, al 5 se le botole esistano davvero.

**L'errore tipico a ogni passaggio**
- **Da L1 a L2:** "se la chiave è pubblica, non è sicuro". È il contrario: l'unico segreto è la chiave privata.
- **Da L2 a L3:** "firmare vuol dire cifrare con la chiave privata". Vale solo per l'RSA da manuale.
- **Da L3 a L4:** "sicuro in teoria vuol dire sicuro in pratica". Le chiavi si rubano anche dai tempi di calcolo, dai messaggi d'errore e dai numeri poco casuali.
- **Da L4 a L5:** "il computer quantistico romperà tutta la crittografia". AES-256 regge, e la crittografia post-quantistica gira sui computer di oggi. Non va confusa con la crittografia quantistica (QKD).

**Soluzione dell'esercizio del livello 3:** n = 55, φ(n) = 40, d = 27 (3 · 27 = 81 = 2 · 40 + 1), c = 4³ mod 55 = **9**. Controllo: 9²⁷ mod 55 = 4.

## Da fare adesso (10 minuti)

1. Senza rileggere, spiega a voce, in tre frasi, a uno studente immaginario perché il cifrario di Cesare non basta e che cosa cambia con i lucchetti. Poi confronta con il livello 1: spiegare a un livello più semplice è il modo migliore per fissare quello che hai capito.
2. Apri il registro elettronico, clicca sull'icona a sinistra dell'indirizzo e cerca il **certificato**. Chi l'ha emesso?

**Una sola lettura, se ti va:** Simon Singh, *Codici & segreti* (Rizzoli). È una storia della crittografia che si apre con Maria Stuarda e arriva alla chiave pubblica, compresi i britannici del GCHQ che l'avevano scoperta in segreto prima del 1976. *(Non ho potuto verificare quale edizione sia oggi in commercio.)*

**Come possiamo continuare:** posso capire a che livello sei con quattro domande brevi; costruirti il percorso verso il livello successivo, con le risorse; interrogarti sul livello 2 o 3; oppure trasformare tutto in una lezione per la tua classe, da Cesare alla firma digitale, con l'esperimento del SATOR.

---

**Fonti per i dati recenti e per gli esempi storici**
- Svetonio, *Divus Iulius* 56 (trad. Rolfe): https://lexundria.com/suet_jul/56/r
- Le lettere di Maria Stuarda: NPR, 10/2/2023, https://www.npr.org/2023/02/10/1155701113/mary-queen-of-scots-ciphers-prison-letters · articolo su *Cryptologia*: doi:10.1080/01611194.2022.2160677
- HQC scelto dal NIST (marzo 2025): https://www.securityweek.com/nist-announces-hqc-as-fifth-standardized-post-quantum-algorithm/
- Gidney (2025): https://arxiv.org/abs/2505.15917
- Google Quantum AI e altri, curve ellittiche (2026): https://eprint.iacr.org/2026/625 · https://research.google/blog/safeguarding-cryptocurrency-by-disclosing-quantum-vulnerabilities-responsibly/
- Roadmap UE (giugno 2025): https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography
- Cloudflare (1/12/2026): https://blog.cloudflare.com/pq-is-still-safe/
- Gli articoli di Anthropic sui reticoli, sintesi indipendente: https://quantumcomputingreport.com/anthropic-publishes-ai-discovered-quasi-polynomial-quantum-algorithm-for-structured-lattices/ · formalizzazione: https://github.com/anthropics/formal-math
