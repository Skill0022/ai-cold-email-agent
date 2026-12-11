# AI Cold Email Agent

**A B2B cold email campaign run every weekday morning by an AI agent: it sends, follows up, reads replies, drafts answers and reports to me on Telegram. No reply to a lead ever leaves without my approval.**
Built for Velox AI's outreach to gyms, physiotherapy studios and beauty centres around Rome, Italy. Solo founder project by Samuele Selvazzo, designed and built with Claude Code.

> 🇮🇹 La versione italiana è più sotto: [vai all'italiano](#italiano).

## The problem

Cold email for a one-person business is a daily chore: send a few new emails, chase the follow-ups that are due, catch every reply, opt-out and bounce, keep the CRM up to date. Skip a day and leads go cold. Automate it badly and you burn your domain or send something embarrassing.

## How it works

```mermaid
flowchart TD
    T[Weekdays 9:15<br/>Claude Code scheduled task] --> R[1 · Replies<br/>Gmail search + classification skill]
    R -->|draft in the thread| G[Gmail drafts]
    T --> F[2 · Follow-ups due today<br/>cold.py due]
    T --> N[3 · Up to 20 new leads<br/>cold.py next, random 2-3 min pauses]
    F --> S[Gmail via Composio]
    N --> S
    S --> L[cold.py sent · campaign log]
    N --> CU[ClickUp CRM card]
    T --> TG[4 · Telegram report]
    AS[Apps Script every 10 min<br/>even with the laptop off] -->|labels + instant alert| TG
```

1. **Replies**: every answer is read and classified (interested, real objection, condition like "call me in January", wrong person, flat no, stop or anger). The agent writes the right draft in the Gmail thread, with free time slots from my calendar, and alerts me.
2. **Follow-ups**: a 3-email sequence; only leads still `active` get the next step.
3. **New leads**: max 20 per day, one at a time, with random pauses between sends.
4. **Report**: replies and from whom, opt-outs, emails sent, leads left, drafts waiting for me.

## What is in this repository

| Area | What | Where |
|---|---|---|
| **Campaign engine** | Campaign state and copy: who to contact today and with which text, logging of sends, replies, opt-outs and bounces. Never sends by itself. Python standard library only | [`cold.py`](cold.py) |
| **Copy** | Four iterations of the 3-email sequence with the reasoning behind each change: PAS structure, A/B test on two subject lines, euro value per niche, clear opt-out | [`sequenze/`](sequenze/) |
| **Agent prompt** | The daily scheduled task that runs the whole loop, with safety stops | [`agente/task-giornaliero.md`](agente/task-giornaliero.md) |
| **Reply skill** | Claude Code skill that classifies replies and drafts the right answer; objection playbook | [`skill-risposte-lead/`](skill-risposte-lead/) |
| **Always-on alerts** | Google Apps Script that labels replies, opt-outs and bounces and pings Telegram every 10 minutes | [`apps-script/AvvisiCold.gs`](apps-script/AvvisiCold.gs) |
| **Telegram** | Report sender, reads token and chat id from a local `.env`, never prints them | [`telegram.py`](telegram.py) |
| **Sample data** | Lead file format with two fictional businesses | [`lead.esempio.csv`](lead.esempio.csv) |

## Guardrails

- Max 20 new emails per day, random pauses, automatic stop on rate-limit errors or more than 2 bounces in a day.
- The agent only uses the approved copy and never invents new emails.
- Every email has a plain opt-out, and an opt-out is permanent.
- Replies to leads stay as drafts until I approve them.
- The sender identity is checked before follow-ups go out.

## Run it

```bash
cp lead.esempio.csv lead.csv
python3 cold.py next 1      # next lead with subject and body
python3 cold.py due 2026-12-15
python3 cold.py summary
```

Sending, Gmail search and ClickUp run through the agent prompt with [Composio](https://composio.dev/) tools.

## Status (December 2026)

- Campaign live since late November 2026 on the v4 sequence, running every weekday.
- Real lead lists and the send log are kept out of the repo (`.gitignore`).

## Stack

Claude Code (scheduled tasks, skills) · Composio (Gmail, Google Calendar, ClickUp) · Python · Google Apps Script · Telegram Bot API

---

## Italiano

**Agente AI per cold email** che ogni mattina dei giorni feriali gestisce da solo la campagna di Velox AI. Legge le risposte, le classifica e prepara la bozza giusta nel thread, manda i solleciti dovuti e fino a 20 email nuove con pause casuali, aggiorna il CRM su ClickUp e alla fine mi manda un riepilogo su Telegram. Uno script Google controlla la posta ogni 10 minuti anche a pc spento e mi avvisa subito. **Nessuna risposta a un lead parte senza il mio ok.**

**Cosa trovi qui**
- `cold.py` il motore della campagna (chi contattare, con quale testo, registro degli invii).
- `sequenze/` le quattro versioni della sequenza con il ragionamento dietro ogni modifica.
- `agente/` il prompt del task giornaliero, `skill-risposte-lead/` la skill che classifica le risposte.
- `apps-script/` gli avvisi sempre attivi, `telegram.py` il report.

**Regole di sicurezza**. Massimo 20 email nuove al giorno, stop automatico con errori o troppi rimbalzi, solo testi approvati, opt-out definitivo. Liste lead e registro invii non sono nella repo.

---

*© 2026 Samuele Selvazzo. All rights reserved. Shared as a portfolio project; account IDs and personal data have been replaced with placeholders.*
