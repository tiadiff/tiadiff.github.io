"""The calculators for riders, in Italian.

The formulas are those of the two Windows programs:
https://github.com/tiadiff/IT_Deliveroo-Rider-P.IVA
https://github.com/tiadiff/IT_Deliveroo-Rider-PrestazioneOccasionale
The rates are written here once: build.py passes them to the page, and rider.js reads them from there.
"""

CHECKED = "2026-12-30"

# Regime forfettario, ATECO 53.20.00
PROFIT = 0.67
INPS_FULL = 0.2607
INPS_REDUCED = 0.24
TAX_START = 0.05
TAX_FULL = 0.15

# Prestazione occasionale
WITHHOLDING = 0.20

APP_VAT = "https://github.com/tiadiff/IT_Deliveroo-Rider-P.IVA"
APP_OCCASIONAL = "https://github.com/tiadiff/IT_Deliveroo-Rider-PrestazioneOccasionale"

SOURCES_VAT = [
    ("Agenzia delle Entrate: il regime forfetario", "https://www.agenziaentrate.gov.it/portale/regime-forfetario-le-regole-2020-/infogen-regime-forfetario-le-regole-2020-"),
    ("INPS: gestione separata, aliquote 2026", "https://www.inps.it/it/it/inps-comunica/notizie/dettaglio-news-page.news.2026.02.gestione-separata-le-aliquote-contributive-per-il-2026.html"),
    ("Ministero del Lavoro: il decreto sul lavoro tramite piattaforme", "https://lavoro.gov.it/notizie/pagine/lavoro-su-piattaforme-recepita-la-direttiva-ue"),
    ("RegimeForfettario.it: partita IVA rider", "https://www.regimeforfettario.it/partita-iva-rider/"),
    ("FlexTax: partita IVA per rider", "https://flextax.it/partita-iva-rider/"),
]

VAT = {
    "path": "calcolo-tasse-rider",
    "title": "Calcolo tasse rider con partita IVA: quanto resta in tasca",
    "description": "Inserisci incasso e chilometri: il calcolatore toglie carburante, INPS e imposta del regime forfettario. Per rider di Deliveroo, Glovo e Uber Eats.",
    "h1": "Rider con partita IVA: quanto ti resta in tasca?",
    "lead": "Scrivi l'incasso e i chilometri. Il calcolatore toglie carburante, contributi INPS e imposta del regime forfettario. Vale per un giorno, un mese o un anno intero.",
    "body": """
<h2>Come fa i conti</h2>
<div class="table"><table>
<thead><tr><th>Voce</th><th>Calcolo</th></tr></thead>
<tbody>
<tr><th>Carburante</th><td>chilometri ÷ consumo × prezzo al litro</td></tr>
<tr><th>Reddito imponibile</th><td>incasso × 67%</td></tr>
<tr><th>INPS, gestione separata</th><td>imponibile × 26,07%</td></tr>
<tr><th>Imposta sostitutiva</th><td>(imponibile − INPS) × 5% oppure 15%</td></tr>
<tr><th>Netto</th><td>incasso − carburante − INPS − imposta</td></tr>
</tbody></table></div>
<p>Il 67% è il coefficiente di redditività del codice ATECO <strong>53.20.00</strong>, quello delle consegne a domicilio. Il vecchio 82.99.99, usato per anni dai rider, ha lo stesso coefficiente. Lo Stato considera spese il restante 33%, qualunque cosa tu abbia speso davvero.</p>

<h2>Quanto resta, in cifre</h2>
<p>Incasso di un mese, prima del carburante, con la gestione separata al 26,07%:</p>
{examples}
<p>In pratica conviene mettere da parte <strong>circa 20 euro ogni 100</strong> incassati se paghi il 5%, e <strong>circa 25</strong> se paghi il 15%.</p>

<h2>5% o 15%?</h2>
<p>L'imposta è del 15%. Scende al 5% per i primi cinque anni, se nei tre anni prima non hai avuto un'altra attività in proprio e se quella nuova non è la semplice continuazione di un lavoro precedente. Il regime forfettario vale fino a 85.000 euro di incassi all'anno.</p>

<h2 id="contributi">Quali contributi INPS paghi davvero</h2>
<p>È la parte più delicata, perché dipende da come sei inquadrato e non solo dal codice ATECO:</p>
<ul>
<li><strong>Gestione separata:</strong> paghi una percentuale di quanto guadagni. Nel 2026 è il 26,07%, oppure il 24% se hai già un'altra previdenza, per esempio da dipendente, o una pensione.</li>
<li><strong>Artigiani e commercianti:</strong> con l'iscrizione alla Camera di commercio paghi dei contributi minimi, anche se incassi poco. In questo caso scegli la terza voce e scrivi quanto versi.</li>
</ul>
<p>Per le consegne i consulenti danno indicazioni diverse. Chiedi a un commercialista, a un CAF o a un patronato quale vale per te, prima di aprire la partita IVA.</p>

<h2 id="regole-2026">Le regole nuove del 2026</h2>
<p>Quest'anno il lavoro dei rider è cambiato. Se è la piattaforma a dirigerlo e a controllarlo, anche con un algoritmo, il rapporto si presume da dipendente, e tocca alla piattaforma dimostrare il contrario. Per i rider lo prevede già il decreto lavoro (D.L. 62/2026). Dal 2 dicembre 2026 il D.Lgs. 208/2026 lo estende a chi lavora con le altre piattaforme.</p>
<p>Se il tuo rapporto diventa da dipendente questo calcolatore non serve più: tasse e contributi li trattiene l'azienda in busta paga.</p>
""",
    "faq": [
        ("Posso scaricare la benzina?", "No. Nel regime forfettario le spese vere non contano: il 33% dell'incasso è già considerato spesa. Il carburante però lo paghi, perciò il calcolatore lo toglie da quello che ti resta."),
        ("Quando si pagano imposta e contributi?", "Di norma il saldo e il primo acconto entro il 30 giugno, e il secondo acconto entro il 30 novembre. Il primo anno non versi niente, poi arriva tutto insieme: per questo conviene mettere i soldi da parte subito."),
        ("Le mance e i bonus contano?", "Le somme che passano dalla piattaforma sono legate alle consegne e vanno sommate all'incasso. In caso di dubbio guarda il riepilogo mensile della piattaforma e chiedi a chi ti segue."),
        ("I dati che scrivo vengono inviati?", "No. I conti si fanno nel tuo browser, e i numeri restano sul tuo telefono o computer."),
    ],
    "sources": SOURCES_VAT,
    "app_title": "Vuoi tenere lo storico delle giornate?",
    "app_text": "C'è anche un programma gratuito per Windows, con le stesse formule. Registra ogni giornata e fa i totali per mese e anno. I dati restano sul tuo PC.",
    "app_link": APP_VAT,
    "app_image": "app-partita-iva.png",
    "app_size": (999, 514),
    "app_alt": "Il programma per Windows: riepilogo annuale di un rider con partita IVA, con incasso, carburante, tasse da accantonare e guadagno netto",
    "other_text": "Lavori senza partita IVA, con la ritenuta d'acconto?",
    "other_link": "Usa il calcolatore per la prestazione occasionale",
}

OCCASIONAL = {
    "path": "calcolo-tasse-rider/prestazione-occasionale",
    "title": "Rider con prestazione occasionale: calcolo netto e ritenuta",
    "description": "Quanto arriva sul conto dopo la ritenuta d'acconto del 20%, e quanto resta tolto il carburante. Calcolatore gratuito per rider con prestazione occasionale.",
    "h1": "Rider con prestazione occasionale: quanto arriva sul conto?",
    "lead": "Scrivi l'incasso e i chilometri. Il calcolatore toglie la ritenuta d'acconto del 20% e il carburante, e ti dice quanto potresti recuperare con la dichiarazione dei redditi.",
    "body": """
<h2>Come fa i conti</h2>
<div class="table"><table>
<thead><tr><th>Voce</th><th>Calcolo</th></tr></thead>
<tbody>
<tr><th>Ritenuta d'acconto</th><td>incasso × 20%</td></tr>
<tr><th>Bonifico</th><td>incasso − ritenuta</td></tr>
<tr><th>Carburante</th><td>chilometri ÷ consumo × prezzo al litro</td></tr>
<tr><th>Netto subito</th><td>bonifico − carburante</td></tr>
</tbody></table></div>
<p><strong>Un esempio.</strong> Con 169 euro di incasso e 41,18 euro di carburante, la ritenuta è di 33,80 euro e il bonifico di 135,20. Restano 94,02 euro.</p>

<h2>Che fine fa la ritenuta</h2>
<p>La ritenuta non è una spesa persa: è un anticipo sulle tue imposte. La piattaforma la versa allo Stato al posto tuo. Con la dichiarazione dei redditi può tornarti indietro, in tutto o in parte, secondo quanto hai guadagnato in totale nell'anno. Conserva la Certificazione Unica che la piattaforma ti manda.</p>

<h2>Il limite dei 5.000 euro</h2>
<p>I 5.000 euro all'anno riguardano solo i contributi. Fino a quella cifra non ne devi all'INPS. Su quello che la supera si pagano i contributi della gestione separata: un terzo è a tuo carico e due terzi di chi ti paga. Il calcolatore non li comprende.</p>
<p>Non è invece il limite che separa la prestazione occasionale dalla partita IVA. Conta come lavori: se fai consegne con continuità, la partita IVA può servire anche sotto i 5.000 euro.</p>

<h2 id="regole-2026">Le regole nuove del 2026</h2>
<p>Se è la piattaforma a dirigere e a controllare il tuo lavoro, anche con un algoritmo, il rapporto si presume da dipendente. Per i rider lo prevede il decreto lavoro (D.L. 62/2026), e dal 2 dicembre 2026 il D.Lgs. 208/2026 lo estende alle altre piattaforme. Se il tuo rapporto diventa da dipendente, questi conti non valgono più.</p>
""",
    "faq": [
        ("La ritenuta torna sempre indietro?", "No, dipende dal reddito di tutto l'anno. Se le consegne sono il tuo unico guadagno ed è basso, di solito ne recuperi buona parte. Per saperlo bisogna fare la dichiarazione dei redditi."),
        ("Vado in bici. Che cosa scrivo?", "Spunta <em>Bici o mezzo elettrico</em>: il carburante non viene contato."),
        ("I dati che scrivo vengono inviati?", "No. I conti si fanno nel tuo browser, e i numeri restano sul tuo telefono o computer."),
    ],
    "sources": [
        ("Ministero del Lavoro: il decreto sul lavoro tramite piattaforme", "https://lavoro.gov.it/notizie/pagine/lavoro-su-piattaforme-recepita-la-direttiva-ue"),
        ("RegimeForfettario.it: quando serve la partita IVA a un rider", "https://www.regimeforfettario.it/partita-iva-rider/"),
        ("FlexTax: la prestazione occasionale per i rider", "https://flextax.it/partita-iva-rider/"),
    ],
    "app_title": "Vuoi tenere lo storico delle giornate?",
    "app_text": "C'è anche un programma gratuito per Windows, con le stesse formule. Registra ogni giornata, fa i totali e tiene il conto delle ritenute. I dati restano sul tuo PC.",
    "app_link": APP_OCCASIONAL,
    "app_image": "app-prestazione-occasionale.png",
    "app_size": (811, 489),
    "app_alt": "Il programma per Windows: riepilogo della giornata di un rider con prestazione occasionale, con lordo, bonifico, ritenuta e guadagno netto",
    "other_text": "Hai la partita IVA?",
    "other_link": "Usa il calcolatore per il regime forfettario",
}

LABELS = {
    "gross": "Incasso lordo",
    "distance": "Chilometri percorsi",
    "economy": "Quanti km fai con un litro",
    "price": "Prezzo del carburante",
    "electric": "Bici o mezzo elettrico",
    "hours": "Ore di lavoro",
    "hours_hint": "Facoltativo, per sapere quanto guadagni all'ora",
    "tax": "Imposta sostitutiva",
    "tax_start": "5%, primi cinque anni",
    "tax_full": "15%",
    "inps": "Contributi INPS",
    "inps_full": "Gestione separata, 26,07%",
    "inps_reduced": "Gestione separata, 24%: ho già un'altra previdenza o la pensione",
    "inps_fixed": "Artigiani e commercianti: scrivo io quanto verso",
    "inps_amount": "Contributi versati in questo periodo",
    "result": "Ti restano",
    "set_aside": "Da mettere da parte",
    "transfer": "Arriva sul conto",
    "row_gross": "Incasso",
    "row_fuel": "Carburante",
    "row_inps": "INPS",
    "row_tax": "Imposta",
    "row_withholding": "Ritenuta d'acconto, forse recuperabile",
    "row_net": "Netto",
    "per_hour": "all'ora",
    "reset": "Ricomincia",
    "estimate": "È una stima per organizzarti. Per la dichiarazione rivolgiti a un commercialista o a un CAF.",
    "no_script": "Per usare il calcolatore serve JavaScript. Qui sotto trovi le formule e degli esempi.",
}
