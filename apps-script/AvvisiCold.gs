/**
 * Avvisi Telegram per le risposte alle cold email di Samuele.
 * Progetto Apps Script A PARTE (script.google.com > Nuovo progetto), con l'account mittente@esempio.it.
 * Non tocca il ponte dell'assistente né la demo di riattivazione.
 *
 * Gira sui server di Google ogni 10 minuti, anche a pc spento. Per ogni email nuova in arrivo:
 * - risposta a una cold email: avviso su Telegram con il testo, etichetta "velox-cold/risposta";
 * - richiesta di non essere più contattato: avviso, etichetta "velox-cold/opt-out";
 * - email rimbalzata: avviso con l'indirizzo, etichetta "velox-cold/rimbalzata".
 * Non risponde e non manda email a nessuno. Il controllo del mattino legge le etichette e aggiorna il registro.
 *
 * Attivazione una volta sola: incolla, salva, scegli "attivaAvvisi" e premi Esegui, poi autorizza.
 */

var TELEGRAM_BOT_TOKEN = ''; // lo riempie Claude nella copia da incollare, non scriverlo in chat
var TELEGRAM_CHAT_ID = '';

var OGGETTI_COLD = ['I clienti che non tornano più da', 'I messaggi che arrivano a'];
var PAROLE_OPT_OUT = [
  'non scriv', 'non ricevere', 'non contatt', 'cancell', 'rimuov', 'togliete', 'toglietemi',
  'unsubscribe', 'no grazie', 'non mi interessa', 'non ci interessa', 'non siamo interessat',
  'non sono interessat', 'non interessat',
];
var MITTENTI_RIMBALZO = ['mailer-daemon', 'postmaster', 'mail delivery'];

function controllaRisposte() {
  var props = PropertiesService.getScriptProperties();
  var ultimo = Number(props.getProperty('ULTIMO') || 0);
  var dopo = Math.floor(ultimo / 1000) - 60;
  var io = Session.getEffectiveUser().getEmail().toLowerCase();
  var threads = GmailApp.search('in:inbox after:' + dopo, 0, 50);
  var massimo = ultimo;

  threads.forEach(function (t) {
    var primoOggetto = t.getFirstMessageSubject() || '';
    t.getMessages().forEach(function (m) {
      var quando = m.getDate().getTime();
      if (quando <= ultimo) return;
      if (quando > massimo) massimo = quando;
      var da = m.getFrom() || '';
      if (da.toLowerCase().indexOf(io) !== -1) return;

      var testo = pulisci_(m.getPlainBody() || '');
      var link = 'https://mail.google.com/mail/#all/' + t.getId();

      if (eRimbalzo_(da, m.getSubject())) {
        var dest = (testo.match(/[\w.+-]+@[\w-]+(\.[\w-]+)+/g) || []).filter(function (e) {
          return e.toLowerCase() !== io && e.indexOf('google') === -1;
        })[0] || 'indirizzo non trovato';
        etichetta_(t, 'velox-cold/rimbalzata');
        telegram_('📭 Email rimbalzata\n' + dest + '\nNon riceverà altre email.\n' + link);
        return;
      }

      var eCold = OGGETTI_COLD.some(function (o) { return primoOggetto.indexOf(o) !== -1; });
      if (!eCold) return;

      var risposta = testo.split(/\n\s*(Il giorno .* ha scritto|On .* wrote|> Il giorno|-----)/)[0].trim();
      var basso = risposta.toLowerCase();
      var optOut = PAROLE_OPT_OUT.some(function (p) { return basso.indexOf(p) !== -1; });
      etichetta_(t, optOut ? 'velox-cold/opt-out' : 'velox-cold/risposta');
      telegram_(
        (optOut ? '🚫 Non vuole altre email\n' : '📩 Ha risposto un lead\n') +
          da + '\n' + primoOggetto + '\n\n' + risposta.slice(0, 1500) + '\n\n' +
          (optOut ? 'Segnato, niente solleciti.\n' : 'Non ho risposto io, decidi tu.\n') + link
      );
    });
  });

  props.setProperty('ULTIMO', String(massimo || Date.now()));
}

function eRimbalzo_(da, oggetto) {
  var d = da.toLowerCase();
  var o = String(oggetto || '').toLowerCase();
  return MITTENTI_RIMBALZO.some(function (x) { return d.indexOf(x) !== -1; }) ||
    o.indexOf('delivery status notification') !== -1 || o.indexOf('undeliverable') !== -1 ||
    o.indexOf('mancato recapito') !== -1;
}

function pulisci_(s) {
  return s.replace(/\r/g, '').replace(/\n{3,}/g, '\n\n');
}

function etichetta_(thread, nome) {
  var l = GmailApp.getUserLabelByName(nome) || GmailApp.createLabel(nome);
  thread.addLabel(l);
}

function telegram_(testo) {
  var p = PropertiesService.getScriptProperties();
  var token = p.getProperty('TELEGRAM_BOT_TOKEN');
  var chat = p.getProperty('TELEGRAM_CHAT_ID');
  if (!token || !chat) throw new Error('Telegram non impostato, esegui attivaAvvisi');
  UrlFetchApp.fetch('https://api.telegram.org/bot' + token + '/sendMessage', {
    method: 'post',
    payload: { chat_id: chat, text: testo.slice(0, 4000), disable_web_page_preview: 'true' },
    muteHttpExceptions: true,
  });
}

/** Da eseguire una volta. Salva le chiavi, parte da adesso (non riavvisa le email vecchie), crea il controllo ogni 10 minuti. */
function attivaAvvisi() {
  var p = PropertiesService.getScriptProperties();
  if (TELEGRAM_BOT_TOKEN) p.setProperty('TELEGRAM_BOT_TOKEN', TELEGRAM_BOT_TOKEN);
  if (TELEGRAM_CHAT_ID) p.setProperty('TELEGRAM_CHAT_ID', TELEGRAM_CHAT_ID);
  if (!p.getProperty('ULTIMO')) p.setProperty('ULTIMO', String(Date.now()));
  ScriptApp.getProjectTriggers().forEach(function (tr) {
    if (tr.getHandlerFunction() === 'controllaRisposte') ScriptApp.deleteTrigger(tr);
  });
  ScriptApp.newTrigger('controllaRisposte').timeBased().everyMinutes(10).create();
  telegram_('✅ Avvisi cold email attivi. Controllo la posta di ' + Session.getEffectiveUser().getEmail() + ' ogni 10 minuti, anche a pc spento.');
}

/** Per spegnere gli avvisi. */
function spegniAvvisi() {
  ScriptApp.getProjectTriggers().forEach(function (tr) {
    if (tr.getHandlerFunction() === 'controllaRisposte') ScriptApp.deleteTrigger(tr);
  });
}
