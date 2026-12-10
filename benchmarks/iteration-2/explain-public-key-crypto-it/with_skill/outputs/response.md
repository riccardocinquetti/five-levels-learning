# La crittografia a chiave pubblica in 5 livelli

**In breve**
- **L'idea:** ognuno ha due chiavi legate tra loro. Quella pubblica si può regalare a tutti; quella privata non esce mai di casa. Ciò che si chiude con la pubblica si apre solo con la privata, e dalla pubblica è praticamente impossibile ricavare la privata.
- **Da dove parto:** presumo che tu la usi ogni giorno (il lucchetto del browser, WhatsApp, la firma digitale) senza conoscerne il meccanismo. Nei video i livelli hanno un'età; qui misurano solo quanto si sa del tema, quindi anche il primo è scritto per un'adulta.
- **Gli esempi** vengono dal tuo mestiere: Svetonio, *Amleto*, Manzoni.
- **Da fare oggi (15 minuti):** rifai a mano il mini-RSA del livello 3 (bastano moltiplicazioni) e rispondi alle domande «Mettiti alla prova». L'ultimo livello a cui rispondi senza esitare è il tuo punto di partenza. Le soluzioni sono in fondo.

---

## Livello 1 · L'intuizione *(nel video: il bambino)*

*Domanda d'apertura:* Svetonio racconta che Cesare scriveva le cose riservate spostando le lettere: D al posto di A, e così via (*Vita di Cesare*, 56). Ma il destinatario doveva conoscere il trucco. E il trucco come glielo fai arrivare, senza che qualcuno lo intercetti?

Per duemila anni il vincolo è stato questo: per scriversi in segreto bisognava essersi già scambiati un segreto.

La crittografia a chiave pubblica lo scioglie. Fai fabbricare cento lucchetti identici, lasciati aperti: una volta chiusi, solo la tua chiave li riapre. Li distribuisci a chiunque, anche a chi non ti è simpatico. Chi vuole scriverti chiude la lettera in una scatola con uno dei tuoi lucchetti: da quel momento non può riaprirla nemmeno lui. Solo tu. Il lucchetto aperto è la **chiave pubblica**; la chiave che tieni in tasca è la **chiave privata**.

*Mettiti alla prova:* un collega malintenzionato ha uno dei tuoi lucchetti. Che cosa può fare, e che cosa no?

⤴ *Il livello 2 aggiunge* la **firma** e il problema che il lucchetto non risolve: sapere *chi* ti scrive.

## Livello 2 · Il meccanismo *(nel video: l'adolescente)*

*Domanda d'apertura:* WhatsApp dice «crittografia end-to-end»; il dirigente firma digitalmente le circolari. Che cosa succede, davvero?

Le due chiavi fanno due lavori opposti:
- **Riservatezza:** chi ti scrive *cifra* con la tua chiave pubblica; solo la tua privata *decifra*.
- **Firma:** tu fai un calcolo sul documento con la tua chiave privata; chiunque, con la tua pubblica, *verifica* che l'hai firmato tu e che non è cambiata una virgola. Il Codice dell'amministrazione digitale definisce la firma digitale proprio così, come una coppia di chiavi correlate.

*Il sigillo di Amleto* (atto V, scena 2): il principe apre l'ordine di Claudio che lo condanna a morte, lo riscrive con i nomi di Rosencrantz e Guildenstern e lo richiude con il sigillo del padre. La ceralacca imprime lo stesso segno su qualunque testo; la firma digitale invece è calcolata *sul contenuto*, quindi non si trapianta da un documento all'altro. Ma chi possiede la chiave privata, come Amleto il sigillo, può firmare qualunque cosa: la firma vale quanto la custodia della chiave.

*Non-esempi:* la password del registro elettronico è un segreto condiviso, non una chiave pubblica. Il cifrario di Cesare usa la stessa chiave per chiudere e per aprire: è crittografia **simmetrica**.

*L'analogia e il suo limite:* il lucchetto spiega la riservatezza, ma non la firma. E nasconde un fatto: la privata *si potrebbe* ricavare dalla pubblica, solo che servirebbero tempi di calcolo astronomici. La sicurezza è questione di tempo, non di impossibilità.

*Mettiti alla prova:* una circolare ha una firma digitale valida. Che cosa ti garantisce? E che cosa no?

⤴ *Il livello 3 aggiunge* i numeri: che cos'è un'operazione facile da fare e difficile da disfare?

## Livello 3 · Il modello formale *(nel video: lo studente universitario)*

Il cuore è una **funzione unidirezionale con botola** (*trapdoor*): facile da calcolare, difficilissima da invertire, a meno di conoscere un segreto (la botola). RSA (Rivest, Shamir e Adleman, 1977) usa la moltiplicazione: moltiplicare due numeri primi è un attimo, ma ritrovarli partendo dal prodotto è durissimo quando sono enormi. (I servizi segreti britannici c'erano arrivati prima, ma lo svelarono solo nel 1997: la storia, da Maria Stuarda a internet, è in *Codici & segreti* di Simon Singh, BUR Rizzoli.)

**Mini-RSA a mano** (A = 1, B = 2, C = 3, D = 4: omaggio a Cesare). «mod n» indica il resto della divisione per n, come l'aritmetica dell'orologio.
1. Due primi segreti: p = 3 e q = 11. Il prodotto n = 33 è pubblico.
2. φ(n) = (p − 1)(q − 1) = 20. Si calcola facilmente solo se conosci p e q: è la botola.
3. Esponente pubblico e = 3 (non ha fattori in comune con 20). Esponente privato d = 7, perché 3 · 7 = 21 = 20 + 1, cioè e · d ≡ 1 (mod 20).
4. Chiave pubblica: (n, e) = (33, 3). Chiave privata: d = 7.

- **Cifrare «D» = 4:** c = 4³ mod 33 = 64 mod 33 = **31**.
- **Decifrare:** 31⁷ mod 33. Siccome 31 ≡ −2 (mod 33), si ha (−2)⁷ = −128 ≡ −128 + 132 = **4**, cioè D.

Perché torna: per il teorema di Eulero, m^(e·d) ≡ m (mod n) quando e · d ≡ 1 (mod φ(n)).

**Firmare** usa la stessa coppia al contrario, su un'*impronta* del testo: una funzione di hash (per esempio SHA-256) riduce qualunque documento a un numero di lunghezza fissa, che cambia del tutto se cambi una virgola. La firma è s = impronta^d mod n; chiunque verifica che s^e mod n restituisca l'impronta.

**Diffie–Hellman (1976)** è l'altra grande idea: due persone costruiscono una chiave segreta comune scambiandosi solo messaggi pubblici (g^a e g^b mod p; entrambi arrivano a g^(ab)). Il browser lo fa all'inizio di ogni connessione HTTPS (quella del lucchetto), poi passa a un cifrario simmetrico veloce: è la **cifratura ibrida**.

*Le ipotesi del modello:* (1) fattorizzare è difficile, ma nessuno l'ha dimostrato: è una scommessa ben fondata; (2) la chiave privata resta segreta; (3) la chiave pubblica appartiene davvero a chi credi. Nella pratica n ha di solito almeno 2048 bit, cioè 617 cifre. A fine 2026 il record pubblico di fattorizzazione con computer classici è di circa 900 bit, molto lontano. *Semplificazione dichiarata:* questo «RSA da manuale», usato così com'è, è insicuro. Al livello 4 vediamo perché.

*Mettiti alla prova:* con p = 5, q = 11 ed e = 3, calcola n, φ(n) e d. Poi cifra m = 2.

⤴ *Il livello 4 aggiunge* dove il modello si rompe nel mondo reale. Quasi mai è colpa della matematica.

## Livello 4 · Lo specialista *(nel video: il dottorando)*

*Domanda d'apertura:* se la matematica regge, perché i sistemi cadono?

- **Il RSA da manuale è deterministico e malleabile.** Lo stesso messaggio dà sempre lo stesso cifrato: se le risposte possibili sono «sì» e «no», l'avversario le cifra entrambe e confronta. E il prodotto di due cifrati è il cifrato del prodotto. Serve casualità strutturata, il *padding* (OAEP); la nozione moderna di sicurezza nasce con Goldwasser e Micali (1982). Un padding più vecchio, mal gestito, ha permesso l'attacco di Bleichenbacher (1998).
- **Segreti che scadono.** Chi ruba oggi la chiave privata di un server che trasportava le chiavi con RSA può decifrare anche il traffico registrato anni prima. Per questo TLS 1.3 (2018), il protocollo dietro HTTPS, ha abolito il trasporto di chiavi con RSA e usa Diffie–Hellman *effimero*, con chiavi usa e getta (*forward secrecy*).
- **Implementazione e caso.** Il tempo di calcolo può tradire la chiave: sono gli attacchi a canale laterale (Kocher, 1996). Nel 2012 si scoprì che molte chiavi RSA in rete condividevano un fattore primo, per colpa di generatori casuali difettosi: bastava un massimo comun divisore per romperle.
- **L'intermediario.** Nel capitolo XXVII dei *Promessi sposi* le lettere tra Renzo e Agnese passano per letterati di paese che «parte intende, parte frantende», aggiustano e tagliano; e anche chi le riceve deve farsele leggere. In rete l'intermediario può fare di peggio: se ti rifila il *suo* lucchetto spacciandolo per quello di Agnese, legge tutto e poi richiude con quello vero (attacco *man-in-the-middle*). Perciò tutto regge su chi certifica a chi appartiene una chiave: le autorità di certificazione (CA). Quando una CA viene violata crolla la catena: nel 2011 l'olandese DigiNotar emise certificati falsi per Google, usati contro utenti iraniani. Da qui i registri pubblici dei certificati (*Certificate Transparency*) e i modelli alternativi: la «rete di fiducia» di PGP (Pretty Good Privacy, 1991) o il confronto dei codici di sicurezza in Signal e WhatsApp.

*Distinzione chiave:* il lucchetto del browser protegge il tragitto fino al server, ma il server legge; l'end-to-end tiene fuori anche lui. La prima ti protegge dal postino, la seconda anche dallo scrivano. *Il dibattito vivo:* affidare la fiducia a istituzioni (CA, Stati) o a relazioni tra pari? Ogni modello sposta il rischio, nessuno lo elimina.

*Mettiti alla prova:* un sito mostra il lucchetto. Elenca tre cose che quel lucchetto *non* dimostra.

⤴ *Il livello 5 aggiunge* le domande che nessuno ha ancora chiuso.

## Livello 5 · Tra pari *(nel video: l'esperto)*

Qui non si spiega più: si discute.

- **Esiste davvero?** Nessuno ha dimostrato che esistano funzioni unidirezionali, e dimostrarlo implicherebbe P ≠ NP, il più celebre problema aperto dell'informatica. Impagliazzo (1995) descrisse cinque mondi possibili, una geografia immaginaria quasi alla Calvino: Algorithmica, Heuristica, Pessiland, Minicrypt, Cryptomania. La crittografia a chiave pubblica esiste solo nell'ultimo. Scommettiamo tutti di abitarci.
- **Il quantistico.** L'algoritmo di Shor (1994) romperebbe RSA e le curve ellittiche su un computer quantistico abbastanza grande. Per RSA-2048 le stime sono scese da circa 20 milioni di qubit (Gidney ed Ekerå, 2019) a meno di un milione (Gidney, maggio 2025); nel 2026 alcune proposte per hardware diverso scendono sotto i centomila qubit fisici. Sono stime teoriche: nessuna macchina reale ci si avvicina. Ma il traffico registrato oggi potrebbe essere letto domani («raccogli ora, decifra dopo»).
- **La transizione.** Ad agosto 2024 il NIST, l'ente statunitense per gli standard, ha pubblicato i primi standard post-quantistici: ML-KEM (FIPS 203, basato sui reticoli), ML-DSA (FIPS 204) e SLH-DSA (FIPS 205, basato su funzioni di hash). FN-DSA (FIPS 206), per quanto ho potuto verificare, non è ancora definitivo. La roadmap UE del giugno 2025 chiede di avviare la migrazione entro fine 2026 e di completarla per gli usi ad alto rischio entro il 2030. Secondo Cloudflare, già a marzo 2025 oltre un terzo del traffico web umano sulla sua rete usava uno scambio di chiavi ibrido, classico più ML-KEM.
- **Ipotesi fragili.** Nel 2022 SIKE, ancora in gara al NIST, fu rotto da Castryck e Decru in circa un'ora su un normale computer; Rainbow da Beullens «in un weekend su un portatile». Di qui gli schemi ibridi e la «cripto-agilità».
- **Fattorizzare nell'era dell'IA.** Nel settembre 2026 due numeri della storica sfida RSA (862 e 896 bit) sono caduti a sedici giorni di distanza, con GPU e agenti di IA che hanno adattato il software esistente. Nessuna matematica nuova, ma le chiavi da 1024 bit ancora in uso sembrano meno lontane.
- **La politica.** L'end-to-end è al centro dello scontro tra privacy e indagini: il regolamento UE detto «Chat Control» è ancora in negoziato a fine 2026; secondo la stampa i contenuti cifrati sarebbero stati esclusi, ma non ho trovato un testo finale.

*Domanda da collega a collega:* oggi il punto debole è la matematica, il software o le istituzioni che custodiscono e certificano le chiavi?

*(Le mie conoscenze arrivano a metà 2026; i fatti del 2026 li ho controllati con ricerche web a dicembre. Il quadro cambia in fretta: per aggiornarti cerca «NIST FIPS 206 status» e «post-quantum TLS adoption».)*

---

**Il filo che non cambia:** un'operazione che chiunque può fare in un verso e che solo chi custodisce un segreto può disfare. Prima è un lucchetto, poi una potenza modulo n, oggi un reticolo.

**L'equivoco tipico a ogni gradino**
- L1 → L2: «se la chiave è pubblica, non è sicura». La pubblica serve solo a chiudere e a verificare.
- L2 → L3: «la firma nasconde il messaggio». Garantisce autore e integrità, non segretezza. E «firmare = cifrare con la privata» vale solo per il RSA da manuale.
- L3 → L4: «basta una chiave lunga». Padding, implementazione e certificati contano quanto i bit.
- L4 → L5: «il quantistico renderà inutile tutta la crittografia». Colpisce RSA e curve ellittiche; i cifrari simmetrici reggono con chiavi più lunghe, e gli standard post-quantistici esistono già.

**Soluzioni**
- **L1:** può chiuderti messaggi; non può aprirli, né aprire quelli degli altri. E non dimostra chi è: il lucchetto ce l'hanno tutti.
- **L2:** che il testo è stato firmato con la chiave del dirigente e non è cambiato. Non lo rende riservato, non garantisce che il contenuto sia vero, non dice se la chiave è stata custodita bene.
- **L3:** n = 55, φ(n) = 40, d = 27 (3 · 27 = 81 = 2 · 40 + 1), c = 2³ mod 55 = 8.
- **L4** (tre fra le possibili): che il sito sia onesto; che sia quello che credi (anche un sito truffa con un indirizzo simile può avere un certificato valido); che i tuoi dati siano al sicuro una volta arrivati sul server.

**E adesso?** Mandami le tue risposte: ti colloco sulla scala e ti preparo il ponte al livello successivo (letture, esercizi, un test finale senza aiuti), oppure ti interrogo un livello alla volta. E se volessi portarlo in classe, i livelli 1 e 2 con Svetonio e *Amleto* diventano facilmente un'attività per gli studenti.
