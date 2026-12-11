# Agente AI per cold email con report su Telegram

Campagna di cold email B2B per Velox AI (palestre, studi di fisioterapia, centri estetici), gestita da un agente AI che gira ogni mattina dei giorni feriali con Claude Code. L'agente manda i nuovi contatti e i solleciti, legge le risposte, prepara le bozze e alla fine manda un riepilogo su Telegram. **Nessuna risposta a un lead parte senza la mia approvazione.**

## Il flusso di ogni giorno

```
9:15  task programmato (Claude Code)
  1. risposte   Gmail ──> classifica la risposta (skill-risposte-lead) ──> bozza nel thread + avviso Telegram
  2. solleciti  cold.py due OGGI ──> invio via Gmail (Composio) ──> cold.py sent ...
  3. nuovi      cold.py next 20  ──> invio con pausa casuale 2-3 minuti tra un'email e l'altra
  4. CRM        una scheda ClickUp per ogni nuovo contattato
  5. report     telegram.py ──> riepilogo (risposte, opt-out, invii, lead rimasti, bozze da controllare)

ogni 10 minuti, anche a pc spento
  AvvisiCold.gs (Google Apps Script) ──> etichette Gmail + avviso Telegram per risposte, opt-out e rimbalzi
```

## File

| File | Cosa fa |
|---|---|
| [`cold.py`](cold.py) | Registro della campagna e testi. Dice chi contattare oggi e con quale email, segna invii, risposte, opt-out e rimbalzi. Non invia niente da solo. Solo libreria standard di Python. |
| [`sequenze/`](sequenze/) | Le quattro versioni della sequenza da 3 email, con il ragionamento dietro ogni cambio (PAS, A/B test tra due oggetti, valore in euro per nicchia, opt-out in chiaro). |
| [`agente/task-giornaliero.md`](agente/task-giornaliero.md) | Il prompt del task programmato che esegue tutto il giro. |
| [`skill-risposte-lead/`](skill-risposte-lead/) | Skill di Claude Code che classifica le risposte (interessato, obiezione vera, condizione, persona sbagliata, no secco, stop) e scrive la bozza giusta. Le obiezioni frequenti sono in `references/obiezioni.md`. |
| [`apps-script/AvvisiCold.gs`](apps-script/AvvisiCold.gs) | Script Google che controlla la posta ogni 10 minuti e avvisa su Telegram. |
| [`telegram.py`](telegram.py) | Invio del report su Telegram. Legge token e chat id da un file di variabili locale, non li stampa mai. |
| [`lead.esempio.csv`](lead.esempio.csv) | Formato della lista lead, con due attività inventate. |

## Regole di sicurezza dell'agente

- Massimo 20 email nuove al giorno, pause casuali tra gli invii, stop automatico con più di 2 rimbalzi o errori di limite
- Testi solo dalla sequenza approvata, l'agente non ne inventa di nuovi
- Ogni email ha l'opt-out e chi lo chiede non viene più contattato
- Le risposte ai lead restano bozze finché non le approvo io

## Provarlo

```bash
cp lead.esempio.csv lead.csv
python3 cold.py next 1     # prossimo lead con oggetto e testo
python3 cold.py summary    # conteggi
```

Le liste di lead vere e il registro degli invii non sono nella repo (`.gitignore`). ID di account, liste ClickUp e indirizzi sono stati sostituiti con segnaposto.
