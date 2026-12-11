---
name: velox-risposte-lead
description: Gestisce le risposte dei lead alle cold email di Velox (Gmail di Velox). Legge ogni risposta, capisce se è un interessato, un'obiezione vera, una condizione ("ripassi a gennaio"), una domanda, un no o una richiesta di non essere più contattato, prepara in italiano la bozza che risponde all'obiezione e propone 2-3 orari liberi presi dal Calendar Velox, aggiorna stato-invii.csv e avvisa Samuele su Telegram. Non invia mai senza l'ok di Samuele su quel testo esatto. Usala ogni volta che arriva o si controlla una risposta a una cold email Velox, quando Samuele chiede "chi ha risposto", "rispondi al lead", "cosa gli scrivo", "come rispondo a questa obiezione", "fissami la call con chi ha risposto", e dentro il task mattutino velox-cold-email-giornaliero.
---

# Risposte ai lead Velox

Le cold email di Velox partono da mittente@esempio.it, una sequenza da 3 email (testi in `acquisizione-clienti/cold-email/sequenza-v4.md`, stato in `acquisizione-clienti/cold-email/stato-invii.csv`, comandi in `cold.py`). Questa skill copre quello che succede dopo, cioè quando qualcuno risponde. L'obiettivo di ogni risposta è uno solo, una chiamata di 10-15 minuti o un passaggio di Samuele in studio. Non si vende il servizio per email.

Una risposta è rara (3 su circa 70 nella prima settimana), quindi ognuna vale molto. Meglio una bozza ottima al giorno che dieci mediocri, e meglio non rispondere che insistere con chi ha detto no. Un titolare dei Castelli che si sente inseguito lo racconta ai colleghi.

## Passi

1. **Trova le risposte nuove.** Con Composio, `GMAIL_FETCH_EMAILS` sull'account `<ACCOUNT_GMAIL_COMPOSIO>`, query `in:inbox -from:me -from:mailer-daemon after:AAAA/MM/GG` dal giorno dell'ultimo controllo. Leggi il testo intero, non solo l'anteprima. Ignora newsletter e servizi (Groq, Google e simili). Per ogni risposta trova il lead con `python3 cold.py thread THREAD_ID`. Attenzione, i solleciti sono partiti come email nuove, quindi il thread della risposta spesso non è quello salvato. Se non lo trovi, cerca la riga con `grep -i "indirizzo" stato-invii.csv`. I rimbalzi (mailer-daemon, 550) si segnano `rimbalzata` e basta.

2. **Capisci che tipo di risposta è.** Leggi tutta la risposta e chiediti cosa c'è sotto, non solo cosa dice. Le categorie e cosa fare per ognuna sono in `references/obiezioni.md`, leggilo ogni volta che c'è una risposta da classificare. In breve.
   - **Interessato o domanda** ("mi dica di più", "quanto costa?", "come funziona?"). Rispondi alla domanda per prima cosa, poi proponi gli orari.
   - **Obiezione vera**, cioè specifica e sulla loro situazione ("ho già una segretaria", "costa troppo", "i clienti vogliono una persona"). Un solo tentativo, con la risposta adatta da `references/obiezioni.md`, chiusa da una domanda corta.
   - **Condizione** ("ripassi a gennaio", "siamo in ristrutturazione", "maternità"). Non è un'obiezione, è un fatto. Nessuna bozza commerciale. Segna la data nella nota e chiedi a Samuele se vuole un ringraziamento di una riga.
   - **Persona sbagliata**. Bozza di una riga che chiede a chi scrivere.
   - **No secco o di riflesso** ("non mi interessa", "no grazie" senza motivo). Nessuna risposta. Si chiude.
   - **Stop, spam, rabbia, "come ha avuto la mia email"**. Nessun tentativo di convincere. Segna opt-out, e solo per "come ha avuto la mia email" o "è spam" prepara una riga di scuse con la fonte (sito o scheda Google pubblica) e la conferma che non riceverà altro. Avvisa Samuele come priorità.

3. **Prendi gli orari** solo se la bozza propone una chiamata o una visita. Calendar business di Samuele, Composio account `<ACCOUNT_CALENDAR_COMPOSIO>`, strumento `GOOGLECALENDAR_EVENTS_LIST_ALL_CALENDARS` con `calendar_ids: ["primary"]`. Non usare la ricerca degli spazi liberi, perché le giornate feriali sono tutte occupate dai blocchi fissi della routine e risulterebbe libera solo la pausa pranzo. I posti giusti sono dentro due blocchi che si ripetono ogni giorno feriale.
   - **"Demo, call e costruzione demo"**, 10:30-12:30, per le chiamate.
   - **"Visite e contatti (blocco clienti 2)"**, 13:45-15:30, per passare in studio.
   Cerca dal giorno lavorativo dopo per 4 giorni lavorativi, slot da 20 minuti dentro questi blocchi, mai sopra un altro evento che non sia il blocco fisso (un'altra call, una demo, un appuntamento). Scegli 2 o 3 orari in giorni diversi e scrivili come li direbbe una persona, "giovedì alle 11 o venerdì alle 11:30". Non inventare mai un orario che non hai controllato. Se il Calendar non risponde, la bozza chiede a loro quando preferiscono e lo dici a Samuele.

4. **Scrivi la bozza** con le regole qui sotto e la voce di Samuele (skill `samuele-brand-voice` se disponibile).

5. **Aggiorna il registro.** `python3 cold.py mark EMAIL STATO "GG/MM cosa ha detto, cosa si è deciso"`. Gli stati sono `risposto` (conversazione aperta, niente più solleciti automatici), `opt-out` (non scrivere più), `rimbalzata`. Nella nota scrivi "Non riscrivere" quando la conversazione è chiusa. Segnare `risposto` serve anche a fermare i solleciti, perché `cold.py due` salta chi non è `attivo`.

6. **Salva e avvisa.** Crea la bozza in Gmail nel thread della loro risposta (`GMAIL_CREATE_EMAIL_DRAFT` con `thread_id`, destinatario il lead, `include_signature` false), così Samuele la trova nelle Bozze già al posto giusto e può mandarla lui con un tocco. Poi scrivi il messaggio Telegram in un file nella tua scratchpad e lancialo con `python3 -I acquisizione-clienti/cold-email/telegram.py FILE`. Per ogni risposta mettici l'attività, la loro frase parola per parola, la categoria, la bozza intera, gli orari proposti, le cifre di prezzo se ce ne sono e la riga "È nelle Bozze di Gmail, mandala tu oppure dimmi ok in chat". Per i no e gli opt-out basta una riga nel riepilogo.

7. **Invio.** Il modo normale è che Samuele apre la bozza in Gmail e la manda lui. Se invece dice ok in chat con Claude per quella bozza (anche "ok manda a Fisiomed"), mandala tu nello stesso thread (`GMAIL_REPLY_TO_THREAD` con il thread della loro risposta) e cancella la bozza. Se cambia qualcosa, rimostra il testo esatto prima di inviare. Nel thread il mittente esce con il nome del profilo Google ("Velox AI") finché Samuele non lo cambia su myaccount.google.com, quindi ricordaglielo. Dopo l'invio aggiorna la nota con `cold.py mark`. Un task automatico, senza Samuele davanti, si ferma al passo 6.

8. **Se dicono sì a un orario**, prepara l'evento sul Calendar Velox (titolo "Chiamata Samuele x NOME ATTIVITÀ", 20 minuti, Meet o indirizzo dello studio, il lead come invitato) e la riga di conferma, poi chiedi l'ok per tutti e due. Data piena detta a Samuele prima di creare ("giovedì 10 dicembre alle 11, giusto?"). Nota `risposto` con "call fissata GG/MM".

## Come scrivere la bozza

Il lead deve pensare che l'ha scritta Samuele dal telefono tra un impegno e l'altro.

- Del Lei. Saluto in base all'ora di invio prevista, "Salve," la mattina o se l'ora non è certa, "Buon pomeriggio," dalle 13 alle 18, "Buonasera," dopo. Mai "Buongiorno".
- Riga vuota solo dopo il saluto e prima della firma, nessuna riga vuota tra i paragrafi del corpo. Firma "Samuele", niente Velox AI.
- Corta, sotto le 80 parole. Se loro hanno scritto una riga, la bozza è di due o tre righe.
- Se hanno fatto una domanda, la prima frase la risponde. Niente giri.
- Una sola domanda o una sola proposta alla fine.
- Niente due punti come motore della frase, niente trattini lunghi, niente punti esclamativi, niente elenchi, niente "ottima domanda", "capisco perfettamente", "volevo solo", "mi permetto".
- Riprendi una loro parola o un dettaglio della loro risposta, così si vede che l'hai letta.
- Solo fatti veri, presi da `acquisizione-clienti/offerta-v3.md` e da questa skill. Nessun cliente, risultato, recensione, sconto o scadenza inventati. Samuele non ha ancora clienti attivi, quindi la prova onesta è "ho una demo che può provare dal suo telefono", mai "i miei clienti".
- Se chiedono se è un bot o un'automazione, la risposta è vera. Le email le scrive e le approva Samuele.

Esempio di forma, dopo un "Mi spieghi meglio come funziona?" ricevuto la mattina.

```
Salve,

in pratica prendo l'elenco dei pazienti che non vengono da qualche mese e gli scrivo su WhatsApp a nome vostro, con un messaggio personale. Chi risponde trova gli orari liberi e prenota, voi vedete solo gli appuntamenti nuovi.
Le va se glielo faccio vedere in dieci minuti, giovedì alle 11 o venerdì alle 11:30?

Samuele
```

## Cosa non fa

- Non invia, non crea eventi e non segna "call fissata" senza l'ok di Samuele su quel testo e quell'evento. Le bozze in Gmail invece le crea da sola, perché non partono finché Samuele non le manda.
- Non risponde due volte alla stessa obiezione. Se dopo la prima risposta ribadiscono il no, si chiude con grazie o in silenzio.
- Non risponde a chi ha detto no, a chi ha chiesto di non essere contattato, a chi è arrabbiato.
- Non manda la riattivazione o la demo per email. Il servizio si definisce dopo l'incontro.
