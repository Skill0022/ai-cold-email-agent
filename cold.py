#!/usr/bin/env python3
"""Stato e testi della campagna cold email di Samuele (sequenza v4).

Non manda niente da solo. Dice chi contattare e con quale testo, e tiene il registro.
L'invio lo fa Claude con Gmail via Composio, dopo aver letto questi dati.

Comandi
  python3 cold.py next N            prossimi N lead nuovi, con oggetto e testo
  python3 cold.py due AAAA-MM-GG    solleciti da mandare quel giorno
  python3 cold.py sent EMAIL STEP THREAD AAAA-MM-GG [A|B]
                                    segna inviata l'email STEP (1, 2 o 3)
  python3 cold.py mark EMAIL STATO "nota"
                                    STATO = attivo, risposto, opt-out, rimbalzata
  python3 cold.py thread THREAD     trova il lead di una conversazione
  python3 cold.py summary           conteggi
"""
import csv
import datetime as dt
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LEADS = os.path.join(HERE, "lead.csv")
STATE = os.path.join(HERE, "stato-invii.csv")
COLS = ["email", "companyName", "categoria", "versione", "thread_id",
        "data_1", "data_2", "data_3", "stato", "note"]

COME = {"fisio": "studio come il vostro", "palestra": "palestra come la vostra",
        "estetica": "centro come il vostro"}
VAL = {
    "fisio": "Ogni paziente che torna per un ciclo di sedute vale qualche centinaio di euro, quindi anche solo dieci pazienti che tornano sono qualche migliaio di euro, senza spendere niente in pubblicità.",
    "palestra": "Ogni iscritto che rientra anche solo per tre mesi vale quasi duecento euro, quindi dieci persone che tornano sono quasi duemila euro, senza spendere niente in pubblicità.",
    "estetica": "Ogni cliente che torna vale in media più di trecento euro l'anno, quindi anche solo dieci clienti che tornano sono qualche migliaio di euro, senza spendere niente in pubblicità.",
}
OPT = "Se preferisce non ricevere altre email me lo scriva e non le scrivo più."
CTA = ("Le va se ne parliamo in chiamata, o se passo da voi, la prossima settimana? "
       "Mi faccia sapere quale giorno le è più comodo.\nGrazie,\n\nSamuele\n" + OPT)


def subject(v, name):
    return (f"I clienti che non tornano più da {name}" if v == "A"
            else f"I messaggi che arrivano a {name}")


def body1(v, cat, first_line):
    fl = first_line[0].lower() + first_line[1:]
    if v == "A":
        return (f"Salve,\n\n{fl}\nLe scrivo per una cosa semplice. In quasi ogni {COME[cat]} c'è un elenco di clienti "
                f"che sono venuti per un periodo e poi non sono più tornati, e nessuno li ha più ricontattati. {VAL[cat]}\n"
                "Mi chiamo Samuele e faccio proprio questo. Ricontatto per voi i clienti fermi da tempo, su WhatsApp o via email, "
                "con un messaggio personale, e quando rispondono un assistente propone gli orari liberi e fissa l'appuntamento.\n"
                + CTA)
    return (f"Salve,\n\n{fl}\nLe scrivo per una cosa semplice. Quando qualcuno vi scrive su WhatsApp la sera, o mentre siete "
            "con un cliente, e la risposta arriva il giorno dopo, spesso ha già prenotato da un'altra parte. Lo stesso vale per chi "
            "è venuto in passato e poi non è più tornato, perché nessuno l'ha ricontattato.\n"
            "Mi chiamo Samuele e mi occupo proprio di questo. Un assistente risponde su WhatsApp quando voi non potete e fissa "
            f"l'appuntamento, e in più ricontatto su WhatsApp o via email i clienti fermi da tempo per farli tornare. {VAL[cat]}\n"
            + CTA)


def body2(v):
    return ("Salve,\n\nriprendo la mail di qualche giorno fa, immagino sia finita sotto le altre. Bastano dieci minuti, "
            "in chiamata o da voi, per farle vedere come funziona con i vostri clienti fermi. Mi dica lei quando le è più comodo.\n"
            "Grazie,\n\nSamuele\n" + OPT)


def body3(v):
    return ("Salve,\n\nquesta è l'ultima, poi non le scrivo più. Se più avanti le venisse voglia di far tornare un po' di "
            "clienti che non vede da tempo, mi risponda pure qui e ci sentiamo.\nGrazie comunque del tempo,\n\nSamuele")


def load_state():
    if not os.path.exists(STATE):
        return []
    return list(csv.DictReader(open(STATE, encoding="utf-8")))


def save_state(rows):
    with open(STATE, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(rows)


def bdays(a, b):
    """giorni lavorativi tra a (escluso) e b (incluso)"""
    d, n = a, 0
    while d < b:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            n += 1
    return n


def cmd_next(n):
    st = load_state()
    done = {r["email"].lower() for r in st}
    leads = [x for x in csv.DictReader(open(LEADS, encoding="utf-8"))
             if x["email"] and x["first_line"] and x["email"].lower() not in done]
    leads.sort(key=lambda x: (x["priorita"], x["zona"] != "Castelli", -int(float(x["recensioni"] or 0))))
    a = sum(1 for r in st if r["versione"] == "A")
    b = sum(1 for r in st if r["versione"] == "B")
    out = []
    for x in leads[:n]:
        v = "A" if a <= b else "B"
        a, b = (a + 1, b) if v == "A" else (a, b + 1)
        out.append({"email": x["email"], "companyName": x["companyName"], "categoria": x["categoria"],
                    "paese": x["paese"], "versione": v, "subject": subject(v, x["companyName"]),
                    "body": body1(v, x["categoria"], x["first_line"])})
    print(json.dumps(out, ensure_ascii=False, indent=1))


def cmd_due(day):
    today = dt.date.fromisoformat(day)
    out = []
    for r in load_state():
        if r["stato"] != "attivo" or not r["data_1"]:
            continue
        d1 = dt.date.fromisoformat(r["data_1"])
        if not r["data_2"] and bdays(d1, today) >= 2:
            step, body = 2, body2(r["versione"])
        elif r["data_2"] and not r["data_3"] and bdays(d1, today) >= 7:
            step, body = 3, body3(r["versione"])
        else:
            continue
        out.append({"email": r["email"], "companyName": r["companyName"], "step": step,
                    "thread_id": r["thread_id"], "subject": "Re: " + subject(r["versione"], r["companyName"]),
                    "body": body})
    print(json.dumps(out, ensure_ascii=False, indent=1))


def cmd_sent(email, step, thread, day, versione=""):
    st = load_state()
    row = next((r for r in st if r["email"].lower() == email.lower()), None)
    if row is None:
        lead = next(x for x in csv.DictReader(open(LEADS, encoding="utf-8")) if x["email"].lower() == email.lower())
        a = sum(1 for r in st if r["versione"] == "A")
        b = sum(1 for r in st if r["versione"] == "B")
        row = {c: "" for c in COLS}
        row.update(email=lead["email"], companyName=lead["companyName"], categoria=lead["categoria"],
                   versione=versione or ("A" if a <= b else "B"), stato="attivo")
        st.append(row)
    row[f"data_{step}"] = day
    if step == "1" and thread:
        row["thread_id"] = thread
    save_state(st)
    print("ok", row["companyName"], "step", step)


def cmd_mark(email, stato, nota):
    st = load_state()
    for r in st:
        if r["email"].lower() == email.lower():
            r["stato"] = stato
            r["note"] = (r["note"] + "; " if r["note"] else "") + nota
            save_state(st)
            print("ok", r["companyName"], stato)
            return
    print("non trovato", email)


def cmd_thread(t):
    print(json.dumps([r for r in load_state() if r["thread_id"] == t], ensure_ascii=False))


def cmd_summary():
    st = load_state()
    leads = [x for x in csv.DictReader(open(LEADS, encoding="utf-8")) if x["email"] and x["first_line"]]
    from collections import Counter
    print(json.dumps({"lead_con_email": len(leads), "contattati": len(st),
                      "da_contattare": len(leads) - len(st),
                      "stati": Counter(r["stato"] for r in st),
                      "versioni": Counter(r["versione"] for r in st)}, ensure_ascii=False))


if __name__ == "__main__":
    c = sys.argv[1] if len(sys.argv) > 1 else "summary"
    if c == "next":
        cmd_next(int(sys.argv[2]))
    elif c == "due":
        cmd_due(sys.argv[2])
    elif c == "sent":
        cmd_sent(*sys.argv[2:7])
    elif c == "mark":
        cmd_mark(*sys.argv[2:5])
    elif c == "thread":
        cmd_thread(sys.argv[2])
    else:
        cmd_summary()
