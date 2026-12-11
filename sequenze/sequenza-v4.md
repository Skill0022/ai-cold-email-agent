# Sequenza v4, email e WhatsApp, bozza da approvare

27 novembre 2026. Sostituisce la v3. Nessun messaggio è partito e le bozze in Gmail sono ancora quelle vecchie.

Cosa cambia rispetto alla v3
- Si vendono due cose insieme. La riattivazione dei clienti fermi (chi è venuto e non è più tornato, e nessuno l'ha ricontattato) e l'assistente WhatsApp che risponde e fissa gli appuntamenti.
- Un solo numero piccolo per nicchia, nessun conto complicato.
- Chiusura uguale per tutti, cioè chiamata o incontro la prossima settimana (dal 30 novembre).
- Test A/B su quale problema funziona meglio. A apre con i clienti fermi, B con i messaggi a cui nessuno risponde.

## I numeri dietro, solo per Samuele

Prezzi indicativi, da fonti pubbliche e non ufficiali. Servono a parlarne al caffè, non vanno nelle email.

| Nicchia | Prezzo medio | Quanto vale un cliente che torna |
|---|---|---|
| Fisioterapia e osteopatia | seduta privata a Roma tra 35 e 60 euro, gli studi in sede di solito tra 50 e 80 | un ciclo di 5-8 sedute vale 250-400 euro |
| Palestre e studi pilates | abbonamento mensile a Roma intorno ai 60 euro | un iscritto che rientra per 3 mesi vale circa 180 euro |
| Centri estetici | trattamento tra 35 e 90 euro | chi fa trattamenti spende in media circa 320 euro l'anno |

Esempio da usare a voce. Un centro con 400 clienti in elenco, di cui 150 fermi da più di sei mesi. Se ne torna anche solo uno su dieci sono 15 clienti, cioè circa 4.800 euro l'anno per un centro estetico. Il conto va fatto con i numeri del titolare, non con i nostri.

Fisioterapia. Si ricontattano solo i pazienti che hanno dato il consenso, ed è da dire subito all'incontro (vedi `offerta-v3.md`).

Fonti. [Cronoshare](https://www.cronoshare.it/quanto-costa/sedute-fisioterapista), [idoctors.it](https://www.idoctors.it/attivita/70/1175/81/1), [combien-coute.net](https://www.combien-coute.net/fitness/italie/rome/), [Expatistan](https://expatistan.com/price/gym/rome/EUR), [Osservatorio Compass Beauty 2024](https://www.compass.it/share/pdfsni/osservatorio-compass-beauty-marzo2024.pdf), [softwarebusinessplan.it](https://www.softwarebusinessplan.it/centro-estetico-guida-pratica/).

## Variabili

- `{{companyName}}` nome dell'attività.
- `{{first_line}}` una frase vera su di loro, con l'iniziale minuscola perché viene dopo "Salve,".
- `{{come_voi}}` "studio come il vostro", "palestra come la vostra", "centro come il vostro".
- `{{valore}}`, cioè una frase per nicchia.
  - Fisioterapia. "Ogni paziente che torna per un ciclo di sedute vale qualche centinaio di euro, quindi anche solo dieci pazienti che tornano sono qualche migliaio di euro, senza spendere niente in pubblicità."
  - Palestra. "Ogni iscritto che rientra anche solo per tre mesi vale quasi duecento euro, quindi dieci persone che tornano sono quasi duemila euro, senza spendere niente in pubblicità."
  - Centro estetico. "Ogni cliente che torna vale in media più di trecento euro l'anno, quindi anche solo dieci clienti che tornano sono qualche migliaio di euro, senza spendere niente in pubblicità."
  - Regola. Mai un totale tipo "state perdendo 5.000 euro", perché non conosciamo il loro elenco. Solo il valore di un cliente e il caso piccolo di dieci persone.

## Email 1, versione A, i clienti fermi

**Oggetto** I clienti che non tornano più da {{companyName}}

Salve,

{{first_line}}
Le scrivo per una cosa semplice. In quasi ogni {{come_voi}} c'è un elenco di clienti che sono venuti per un periodo e poi non sono più tornati, e nessuno li ha più ricontattati. {{valore}}
Mi chiamo Samuele e faccio proprio questo. Ricontatto per voi i clienti fermi da tempo, su WhatsApp o via email, con un messaggio personale, e quando rispondono un assistente propone gli orari liberi e fissa l'appuntamento.
Le va se ne parliamo in chiamata, o se passo da voi, la prossima settimana? Mi faccia sapere quale giorno le è più comodo.
Grazie,

Samuele
Se preferisce non ricevere altre email me lo scriva e non le scrivo più.

## Email 1, versione B, i messaggi senza risposta

**Oggetto** I messaggi che arrivano a {{companyName}}

Salve,

{{first_line}}
Le scrivo per una cosa semplice. Quando qualcuno vi scrive su WhatsApp la sera, o mentre siete con un cliente, e la risposta arriva il giorno dopo, spesso ha già prenotato da un'altra parte. Lo stesso vale per chi è venuto in passato e poi non è più tornato, perché nessuno l'ha ricontattato.
Mi chiamo Samuele e mi occupo proprio di questo. Un assistente risponde su WhatsApp quando voi non potete e fissa l'appuntamento, e in più ricontatto su WhatsApp o via email i clienti fermi da tempo per farli tornare. {{valore}}
Le va se ne parliamo in chiamata, o se passo da voi, la prossima settimana? Mi faccia sapere quale giorno le è più comodo.
Grazie,

Samuele
Se preferisce non ricevere altre email me lo scriva e non le scrivo più.

## Email 2, giorno 3, in risposta alla prima, uguale per A e B

Salve,

riprendo la mail della settimana scorsa, immagino sia finita sotto le altre. Bastano dieci minuti, in chiamata o da voi, per farle vedere come funziona con i vostri clienti fermi. Mi dica lei quando le è più comodo.
Grazie,

Samuele
Se preferisce non ricevere altre email me lo scriva e non le scrivo più.

## Email 3, giorno 10, uguale per A e B

Salve,

questa è l'ultima, poi non le scrivo più. Se più avanti le venisse voglia di far tornare un po' di clienti che non vede da tempo, mi risponda pure qui e ci sentiamo.
Grazie comunque del tempo,

Samuele

## Primo WhatsApp, mandato a mano da Samuele dalla pagina Invia oggi

Per i lead senza email. Corto, perché su WhatsApp i messaggi lunghi non si leggono.

Salve, sono Samuele. {{first_line}} Aiuto le attività della zona a far tornare i clienti che non vengono da tempo, ricontattandoli su WhatsApp o via email, e a non perdere i messaggi che arrivano quando siete impegnati. Le va se ne parliamo dieci minuti, in chiamata o di persona, la prossima settimana?

Se non risponde entro 3-4 giorni, un solo sollecito, sempre a mano.

Salve, le riscrivo solo per sapere se le può interessare. Bastano dieci minuti, anche al telefono.
