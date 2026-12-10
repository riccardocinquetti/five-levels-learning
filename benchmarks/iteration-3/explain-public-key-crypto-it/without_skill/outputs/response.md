# La crittografia a chiave pubblica, in cinque livelli

Il format di Wired è noto: un esperto spiega la stessa idea a cinque interlocutori via via più preparati, cioè un bambino, un adolescente, uno studente universitario, un dottorando e un collega. Lo seguo, con una precisazione: i livelli bassi sono semplici nei contenuti, non nel tono. Gli esempi li prendo dal tuo campo quando calzano davvero. La matematica, quando arriva, è spiegata passo per passo, e i conti si possono saltare senza perdere il filo.

---

## Livello 1 · A un bambino: il lucchetto aperto

Vuoi passare un biglietto segreto a un'amica seduta dall'altra parte della classe. Il biglietto deve passare di mano in mano, e chiunque può aprirlo.

Potresti chiuderlo in una scatoletta con un lucchetto. Ma allora la chiave dovresti mandarla a lei, e farebbe lo stesso giro di mani curiose.

Ecco il trucco. La tua amica ti dà, prima, un lucchetto **aperto**. Tu chiudi il biglietto nella scatola e fai scattare il lucchetto: per chiuderlo non serve la chiave. Da quel momento nemmeno tu puoi più riaprire la scatola. Può farlo solo lei, con la chiave che non è mai uscita dalla sua tasca.

Il lucchetto aperto può circolare liberamente: lei potrebbe regalarne uno a chiunque. È la **chiave pubblica**. La chiave che lo apre resta a lei: è la **chiave privata**.

---

## Livello 2 · A un liceale: il problema di Cesare

*(Questo, credo, è il livello che potresti portare in classe così com'è.)*

Svetonio racconta che Cesare, quando doveva scrivere qualcosa di riservato, sostituiva ogni lettera con quella che la segue di tre posti nell'alfabeto: D al posto di A, E al posto di B, e così via (*Divus Iulius* 56). Augusto si accontentava di spostarle di un posto solo (*Divus Augustus* 88).

È un sistema ingenuo, ma ha la stessa struttura di tutti quelli venuti dopo per quasi duemila anni, dal disco cifrante di Leon Battista Alberti fino a Enigma. C'è una regola segreta, la **chiave** (qui: "sposta di tre"), e chi scrive e chi legge devono conoscere la stessa. È la crittografia **simmetrica**.

Il suo punto debole non è la regola. È che la chiave va concordata *prima*, e in segreto: per parlarsi in segreto bisogna essersi già parlati in segreto. Cesare poteva istruire i suoi generali prima che partissero. Tu invece, quando compri un libro online, quella libreria non l'hai mai incontrata, e il numero della tua carta viaggia attraverso decine di computer sconosciuti. È la condizione di Renzo nel capitolo XXVII: le sue lettere passano per uno scrivano che le interpreta a modo suo e arrivano ad Agnese attraverso il cugino Alessio, che gliele legge. Con tanti intermediari, come ci si scambia una chiave?

Nel 1976 due ricercatori americani, Whitfield Diffie e Martin Hellman, propongono un'idea che ha l'aria di un ossimoro: chiavi che nascono **in coppia**. Quello che una chiude, solo l'altra apre. Una la rendi pubblica, come un indirizzo, e l'altra la custodisci. Chiunque può cifrare un messaggio per te con la tua chiave pubblica, ma solo tu, con la privata, puoi leggerlo. Non serve nessun incontro preliminare.

La stessa coppia permette anche il percorso inverso, cioè la **firma digitale**. Se "chiudo" un documento con la mia chiave privata, chiunque può aprirlo con la mia chiave pubblica, quindi il contenuto non è segreto. Però il fatto che si apra proprio con la *mia* chiave pubblica dimostra che l'ho chiuso io. È il sigillo di ceralacca: tutti possono riconoscerlo, uno solo può imprimerlo.

Il lucchetto accanto all'indirizzo nel browser vuol dire esattamente questo: la pagina ti arriva cifrata, e il sito ha "firmato" per dimostrare di essere chi dice di essere.

---

## Livello 3 · A uno studente universitario: un senso unico con una botola

La domanda giusta, a questo punto, è questa: se le due chiavi sono legate matematicamente, perché dalla pubblica non si risale alla privata?

Perché si usano operazioni facili in un verso e difficilissime nell'altro. L'esempio classico è che moltiplicare è facile, mentre scomporre in fattori no. 61 × 53 si calcola a mano in un minuto: fa 3233. Ma se ti do 3233 e ti chiedo quali due numeri primi lo generano, puoi solo procedere per tentativi. Con quattro cifre è una seccatura. Con i numeri di 617 cifre usati oggi (2048 bit), nessun computer esistente ci riesce in tempi utili. Il record pubblico è un numero di 250 cifre, scomposto nel 2020 con l'equivalente di circa 2.700 anni di lavoro di un singolo processore. Gauss lo sapeva già nel 1801, quando nelle *Disquisitiones Arithmeticae* metteva la scomposizione in fattori primi *ad gravissima ac utilissima totius arithmeticae*, tra i problemi più importanti e più utili di tutta l'aritmetica.

Un'immagine: mescolare due tempere è immediato, ma separare un verde nel giallo e nel blu esatti da cui è nato è impossibile. Questa è una **funzione a senso unico**.

Il senso unico puro però non basta, perché il destinatario deve poter tornare indietro. Serve una **botola** (in gergo *trapdoor*), cioè un'informazione segreta che rende facile l'inversione a chi la possiede. Il labirinto di Cnosso funziona così: entrare è facile per tutti, uscire è facile solo per chi ha il filo di Arianna. Nel sistema RSA, che prende il nome dalle iniziali di Rivest, Shamir e Adleman (1977), il filo è la conoscenza dei due fattori primi.

**Come funziona, in concreto.** Si lavora con l'aritmetica dell'orologio. Sul quadrante 9 + 5 non fa 14 ma 2, perché arrivati in fondo si ricomincia. Qui il quadrante, invece di 12 posizioni, ne ha 3233.

- **Chiave pubblica:** il quadrante, n = 3233, più un esponente, e = 17.
- **Chiave privata:** un altro esponente, d = 2753. Si calcola facilmente *se* si sa che 3233 = 61 × 53. Altrimenti no.
- **Cifrare:** il messaggio è il numero 65 (nei computer, il codice della lettera "A"). Si eleva 65 alla 17 e si guarda dove si ferma la lancetta sul quadrante: 2790. È questo che viaggia in rete.
- **Decifrare:** si eleva 2790 alla 2753, sullo stesso quadrante, e la lancetta torna su 65.

Che i due esponenti si annullino a vicenda è garantito da un teorema di Eulero del Settecento, nato come teoria dei numeri pura. Ancora nel 1940 G. H. Hardy, nell'*Apologia di un matematico*, si compiaceva che nessuno avesse trovato un uso bellico per la teoria dei numeri.

**La variante di Diffie e Hellman.** Nel 1976 Diffie e Hellman, riprendendo un'intuizione di Ralph Merkle, avevano proposto in realtà qualcosa di diverso: non cifrare messaggi, ma **costruire una chiave comune parlando in pubblico**. Torniamo alle tempere. Anna e Bruno concordano ad alta voce un colore di partenza, il giallo. Ciascuno ci aggiunge di nascosto un proprio colore segreto e manda all'altro la miscela. Poi ciascuno aggiunge il proprio colore segreto alla miscela ricevuta. Alla fine entrambi hanno la stessa tinta (giallo + segreto di Anna + segreto di Bruno). Chi ha origliato tutto conosce solo il giallo e le due miscele intermedie, e non sa "smescolarle". Nella versione vera, al posto dei colori ci sono potenze sull'orologio.

**Nella pratica, un sistema ibrido.** La crittografia a chiave pubblica è molto più lenta di quella simmetrica. Perciò la si usa solo per mettersi d'accordo su una chiave simmetrica, e il resto della conversazione si cifra con quella. Lo standard simmetrico di oggi è l'AES, un "Cesare" enormemente più robusto. La chiave pubblica serve a consegnare in sicurezza la chiave della cassaforte, non a trasportare tutto il carico.

---

## Livello 4 · A un dottorando: dove il manuale semplifica troppo

A questo livello si scopre che molto di quello che ho detto finora, preso alla lettera, è insicuro.

**L'RSA "da manuale" non si usa così.** Intanto è deterministico: lo stesso messaggio, con la stessa chiave, dà sempre lo stesso cifrato. Se i messaggi possibili sono pochi, per esempio un voto "sì" o "no", l'avversario cifra lui stesso le due risposte con la chiave pubblica e confronta. Inoltre è *malleabile*. Chi intercetta il nostro 2790 può moltiplicarlo per la cifratura del numero 2 e ottenere la cifratura di 130, il doppio del messaggio originale, senza averlo mai letto. Per questo, prima di cifrare, il messaggio viene "imbottito" con dati casuali e una struttura di controllo. È il *padding*, per esempio lo schema OAEP. E la sicurezza si definisce in termini formali: un avversario non deve saper distinguere quale di due messaggi scelti da lui sia stato cifrato, nemmeno potendo farsi decifrare a piacere qualunque altro testo (la nozione si chiama IND-CCA2). Non è pedanteria accademica. Nel 1998 Daniel Bleichenbacher mostrò che un server che si limitava a rispondere "formato non valido" ai messaggi manipolati permetteva di decifrare una comunicazione intera con circa un milione di tentativi. Varianti dello stesso attacco funzionavano ancora su grandi siti nel 2017.

**Di chi è questa chiave?** La chiave pubblica risolve la segretezza, ma sposta il problema sull'autenticità. Supponi che qualcuno si metta in mezzo e ti consegni la *sua* chiave, spacciandola per quella della tua banca. Tu cifrerai diligentemente per lui, e lui ricifrerà e inoltrerà senza che nessuno se ne accorga. È l'attacco detto "uomo nel mezzo". Il precedente illustre è del 1586. Thomas Phelippes, il decifratore di Walsingham, leggeva la corrispondenza cifrata fra Maria Stuarda e i congiurati di Babington. A una lettera della regina aggiunse un poscritto falso, nello stesso cifrario, che chiedeva i nomi dei sei congiurati.

La soluzione moderna sono i **certificati**. Un certificato è una chiave pubblica firmata da un'autorità di cui ti fidi già. La chiave di quell'autorità è a sua volta firmata da un'altra, e così via fino a poche decine di organizzazioni ("autorità radice") preinstallate nel sistema operativo e nel browser. È una catena di lettere di presentazione: la fiducia non si crea dal nulla, si delega. E ogni anello può cedere. Nel 2011 l'autorità olandese DigiNotar fu violata e rilasciò certificati falsi a nome di Google, usati per spiare utenti iraniani.

**La firma non è "cifrare con la chiave privata".** L'ho detto al livello 2, ma è vero solo per l'RSA da manuale. Gli schemi di firma usati oggi (ECDSA, Ed25519) non sono cifrature rovesciate, e anche con RSA si firma un'impronta del documento (un *hash*), con un padding apposito. Soprattutto, una firma garantisce che chi l'ha apposta possiede la chiave privata, non che sia chi dice di essere. Lo sa bene Amleto, che riscrive l'ordine di Claudio e lo risigilla perché ha in tasca il sigillo del padre, *which was the model of that Danish seal* (V, 2). Così Rosencrantz e Guildenstern portano in Inghilterra, con un sigillo autentico, la propria condanna a morte. Il sigillo vale quanto la custodia dell'anello.

**Curve ellittiche e segretezza nel tempo.** Oggi al posto di RSA si usano soprattutto le curve ellittiche. La logica è la stessa (un problema facile in un verso e difficile nell'altro), ma le chiavi sono molto più corte: 256 bit su curva ellittica danno una sicurezza paragonabile a circa 3072 bit di RSA. Inoltre i protocolli moderni (TLS 1.3, quello del lucchetto nel browser) generano per ogni connessione una coppia di chiavi Diffie-Hellman usa e getta. Se domani qualcuno ruba la chiave privata del server, le conversazioni passate restano illeggibili (*forward secrecy*). La chiave a lungo termine del sito serve solo a firmare, cioè a dire "sono proprio io".

---

## Livello 5 · A un collega: su che cosa poggia tutto questo

A un esperto direi tre cose.

**È un edificio fondato su congetture.** Nessuno ha dimostrato che scomporre in fattori sia difficile, né che le funzioni a senso unico esistano davvero. Se esistessero, ne seguirebbe P ≠ NP, che è a sua volta un problema aperto. Le "dimostrazioni di sicurezza" sono riduzioni, del tipo "se sai rompere questo schema, sai risolvere quel problema", che riteniamo difficile. Nel 1995 Russell Impagliazzo ha descritto cinque mondi possibili a seconda di quali congetture si rivelino vere, e li ha battezzati come regni di un romanzo fantastico: Algorithmica, Heuristica, Pessiland, Minicrypt, Cryptomania. La crittografia simmetrica esiste già a Minicrypt, dove bastano le funzioni a senso unico. La cifratura a chiave pubblica e lo scambio di chiavi esistono solo a Cryptomania, perché richiedono una struttura matematica abbastanza ricca da ospitare una botola. E la struttura è anche ciò che un attaccante può sfruttare. C'è un'eccezione curiosa: le firme digitali, pur essendo "a chiave pubblica", stanno già a Minicrypt, perché si possono costruire con le sole funzioni hash. Il punto tornerà utile fra poco. Per quanto ne sappiamo viviamo a Cryptomania, ma è una convinzione ben motivata, non un teorema.

**Il calcolatore quantistico.** Nel 1994 Peter Shor ha mostrato che un computer quantistico abbastanza grande e affidabile scomporrebbe i numeri e calcolerebbe i logaritmi discreti in tempi ragionevoli. Cadrebbero insieme RSA, Diffie-Hellman e curve ellittiche. Quella macchina non esiste. La stima più recente, di Craig Gidney (Google, 2025), è che per RSA-2048 basterebbe meno di un milione di qubit "rumorosi" per circa una settimana. È venti volte meno di quanto si stimava nel 2019, ma resta molto oltre i dispositivi attuali, che hanno qubit troppo pochi e troppo instabili. Il problema però è già attuale, per la logica del "raccogli oggi, decifra domani": chi registra adesso traffico cifrato potrà leggerlo quando la macchina ci sarà, e certi segreti devono durare decenni.

Da qui la **crittografia post-quantistica**. Nell'agosto 2024 il NIST americano ha pubblicato i primi standard: ML-KEM per lo scambio di chiavi, ML-DSA e SLH-DSA per le firme. Il primo e il secondo si basano su reticoli. SLH-DSA si basa solo su funzioni hash, ed è proprio la scommessa "da Minicrypt" di cui sopra: la più conservativa possibile. Nel 2025 il NIST ha scelto anche HQC, basato su codici correttori, come alternativa di riserva. I principali browser negoziano già di default uno scambio **ibrido**, che combina la curva ellittica classica e ML-KEM. Secondo Cloudflare, ormai più di metà del traffico web generato da persone che passa per la sua rete lo usa.

Si va sull'ibrido per prudenza, e la prudenza ha le sue ragioni. Nel 2022 SIKE, uno dei candidati ancora in gara nella selezione del NIST, è stato rotto da Wouter Castryck e Thomas Decru in circa un'ora, su un solo core di un normale processore. Non è servito un computer quantistico, ma matematica nuova: un teorema di geometria algebrica di Ernst Kani, del 1997. Le ipotesi su cui poggiano i nuovi standard, come il problema *Learning With Errors* sui reticoli, hanno alle spalle qualche decennio di studio. La fattorizzazione ne ha più di due secoli, da Gauss in poi. Stiamo rifacendo le fondamenta di un edificio abitato, con materiali meno collaudati.

**La scoperta è avvenuta due volte.** Nel 1997 il GCHQ, il servizio britannico di intelligence delle comunicazioni, ha rivelato tre scoperte tenute segrete. James Ellis aveva concepito la "cifratura non segreta" nel 1970, Clifford Cocks aveva trovato l'equivalente di RSA nel 1973 e Malcolm Williamson quello di Diffie-Hellman nel 1974. Tutto rimase classificato per un quarto di secolo, ed Ellis morì meno di un mese prima dell'annuncio pubblico. È un caso esemplare di scoperta multipla, con un'ironia che credo ti piacerà: l'idea che ha reso possibile il segreto fra sconosciuti è rimasta, per anni, un segreto di Stato.

---

## In una riga per livello

| Livello | L'idea |
|---|---|
| 1 | Un lucchetto aperto può chiuderlo chiunque, ma aprirlo solo chi ha la chiave. |
| 2 | La crittografia classica richiede un segreto concordato in anticipo. Quella a chiave pubblica no, e in più permette di firmare. |
| 3 | Funziona grazie a operazioni facili in un verso e difficili nell'altro, con una "botola" nota solo al destinatario. |
| 4 | Le versioni da manuale sono insicure. Servono padding, definizioni formali e soprattutto un modo per sapere di chi è una chiave. |
| 5 | Tutto poggia su congetture non dimostrate, e una di queste ha una scadenza: il calcolatore quantistico. |

Se ti venisse voglia di portarla in classe, ci sono tre agganci pronti:

- Svetonio si presta a un esercizio di traduzione con cifratura annessa.
- *Lo scarabeo d'oro* di Poe mostra perché un cifrario a sostituzione cade: con l'analisi della frequenza delle lettere.
- La vicenda di Maria Stuarda, o la scena del sigillo in *Amleto*, fanno capire che segretezza e autenticità sono due problemi diversi.

Per la storia c'è un libro scritto apposta per chi non è del mestiere: Simon Singh, *Codici & segreti* (Rizzoli). Racconta Cesare, Maria Stuarda, Enigma e la vicenda del GCHQ.

**Fonti consultate per i dettagli**
- Svetonio: [*Divus Iulius* 56.6](https://lexundria.com/suet_jul/56.6), [*Divus Augustus* 88](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Suetonius/12Caesars/Augustus*.html)
- Manzoni: [*I promessi sposi*, cap. XXVII (Wikisource)](https://it.wikisource.org/wiki/I_promessi_sposi_(1840)/Capitolo_XXVII)
- Shakespeare: [*Hamlet*, testo completo (MIT)](https://shakespeare.mit.edu/hamlet/full.html)
- Babington e il poscritto falso: [British Library, "The gallows letter"](https://www.bl.uk/stories/blogs/posts/the-gallows-letter), [Wikipedia](https://en.wikipedia.org/wiki/Babington_Plot)
- GCHQ: [James Ellis](https://www.gchq.gov.uk/person/james-ellis), [Malcolm Williamson](https://www.gchq.gov.uk/person/malcolm-williamson)
- Record di fattorizzazione: [RSA-250 (Schneier)](https://www.schneier.com/blog/archives/2020/04/rsa-250_factore.html)
- Impagliazzo: [i cinque mondi](https://blog.computationalcomplexity.org/2004/06/impagliazzos-five-worlds.html)
- Quantistica: [Gidney 2025, arXiv:2505.15917](https://arxiv.org/abs/2505.15917)
- Standard post-quantistici: [NIST PQC](https://csrc.nist.gov/projects/post-quantum-cryptography), [Federal Register, FIPS 203/204/205](https://www.govinfo.gov/content/pkg/FR-2024-08-14/html/2024-17956.htm)
- SIKE: [Castryck e Decru, IACR ePrint 2022/975](https://eprint.iacr.org/2022/975)
- Diffusione dello scambio ibrido: [Cloudflare Radar](https://radar.cloudflare.com/post-quantum)
