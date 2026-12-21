# Portfolio Analytics
## Manuale Utente

Versione 2.x

---

# Introduzione

Portfolio Analytics è una piattaforma per il monitoraggio e l'analisi di portafogli finanziari.

Le principali funzionalità includono:

- Monitoraggio delle posizioni
- Analisi delle performance
- Gestione dividendi
- Gestione liquidità
- Benchmark personalizzati
- Frontiera Efficiente
- Simulazioni Monte Carlo
- Portafogli personalizzati tramite formule

---

# Struttura del file Excel

L'applicazione legge uno o più fogli Excel. Dalla pagina help si può scaricare un file excel demo modificabile poi con i propri dati.
I dati demo possono essere anche utilizzati direttamente per esplorare le funzionalità dell'applicazione.
Di seguito la documentazione dei possibili fogli del file e le relative colonne sia opzionali che obbligatorie.

## Operazioni

Foglio principale contenente acquisti e vendite.

### Colonne minime richieste

| Colonna | Obbligatoria |
|----------|----------|
| Data | Sì |
| Ticker | Sì |
| Quantita | Sì |
| Prezzo | Sì |

### Colonne supportate

- ID
- Intermediario
- Conto
- Data
- Ticker
- Quantita
- Prezzo
- Cambio
- FlussoNetto
- Valuta
- Nome
- Tipo
- Area
- Settore
- Emittente
- Moltiplicatore

---

## DividendiCedole

Foglio dedicato a dividendi e cedole.

Colonne supportate:

- ID
- Data
- DividendoNetto
- DividendoTotale
- Nome
- Valuta

> Nota
>
> Per la corretta correlazione dei Dividendi o Cedole si deve definire l'ID nel foglio Operazioni in modo da assicurarne il legame univoco.
> Se si hanno gli stessi asset su intermediari o conti diversi usare id diversi.
---

## MovimentiCash

Foglio opzionale per la gestione della liquidità.

Colonne supportate:

- Data
- Valuta
- Importo
- Descrizione

Esempi:

- Bonifico
- Deposito
- Prelievo
- Giroconto
- Trasferimento tra conti

---

## Start

Foglio opzionale utilizzato per caricare posizioni iniziali già esistenti.

Utile quando si vuole iniziare l'analisi da una situazione preesistente senza importare tutta la cronologia.

## ValoriManuali

Foglio opzionale per inserire le valorizzazioni storiche di strumenti non disponibili su Yahoo Finance, come polizze assicurative, fondi pensione e altri investimenti.

Colonne supportate:

- Data
- Ticker
- Valore
- Valuta (optionale, utilizza EUR come default )

### Interpolazione dei valori

Tra due valorizzazioni disponibili, l'applicazione utilizza un'interpolazione lineare basata sul tempo per ricostruire i valori giornalieri.

I valori intermedi sono stimati e non rappresentano quotazioni effettive.

Dopo l'ultima valorizzazione disponibile viene mantenuto l'ultimo valore noto.

L'interpolazione consente di costruire una serie storica continua, ma può influenzare le statistiche di rendimento, volatilità e rischio.

Per ottenere analisi più rappresentative, si consiglia di aggiornare periodicamente le valorizzazioni manuali.

---
# Funzionalità dell'Applicazione

# Dashboard

La Dashboard fornisce una vista sintetica del portafoglio.

Le principali metriche disponibili includono:

- Valore del portafoglio
- Capitale investito
- Profitto e perdita totale
- Profitto e perdita percentuale
- TWR
- CAGR
- Liquidità
- Benchmark

---

# Posizioni

La sezione Posizioni mostra le posizioni attualmente aperte.

Informazioni disponibili:

- Prezzo attuale
- Prezzo locale
- Quantità
- Valore
- Costo medio
- Profitto e perdita
- Profitto e perdita percentuale
- Profitto e perdita giornaliero
- Profitto e perdita a 7 giorni
- Profitto e perdita a 30 giorni

La colonna Prezzo Locale viene visualizzata solo per gli strumenti non denominati in Euro.

---

# Operazioni

Visualizza tutte le operazioni registrate nel tempo.

Filtri disponibili:

- Solo posizioni attive
- Intermediario
- Conto
- Tipo
- Operazione

---

# Multi Conto

L'app supporta più conti appartenenti allo stesso intermediario.

Esempi:

- IBKR Trading
- IBKR Investimenti
- PIR
- Conto ETF
- Conto Titoli

Il filtro Conto viene mostrato automaticamente solo quando esistono almeno due conti differenti.

---

# Dividendi

La sezione Dividendi consente di monitorare:

- Dividendi netti
- Cedole
- Totali incassati
- Storico distribuzioni

I dividendi vengono considerati nelle metriche complessive del portafoglio.

---

# Benchmark

È possibile confrontare il portafoglio con uno o più benchmark.

Metriche disponibili:

- Performance
- CAGR
- Volatilità
- Max Drawdown
- Sharpe Ratio

---

# Analisi Storica

L'applicazione calcola automaticamente:

- Performance cumulata
- TWR
- CAGR
- Crescita del capitale
- Performance annuali
- Performance YTD

---

# Metriche Avanzate

Sono disponibili diverse metriche di rischio e rendimento.

## Performance

Rendimento totale del portafoglio.

## CAGR

Tasso di crescita composto annualizzato.

## Volatilità

Misura della variabilità dei rendimenti.

## Max Drawdown

Massima perdita registrata tra un massimo e un minimo successivo.

## Sharpe Ratio

Indicatore del rapporto tra rendimento e rischio.

---

# Migliori e Peggiori Periodi

L'app calcola automaticamente:

## Migliori Giorni

Le giornate con i rendimenti più elevati.

## Peggiori Giorni

Le giornate con i rendimenti più negativi.

Queste informazioni possono essere utilizzate per analizzare la stagionalità del portafoglio.

---

# Simulazione Monte Carlo

La simulazione Monte Carlo consente di valutare possibili scenari futuri del portafoglio.

Obiettivi:

- Analizzare l'incertezza
- Simulare migliaia di percorsi possibili
- Valutare il rischio
- Stimare possibili risultati futuri

Output principali:

- Scenario pessimistico
- Scenario centrale
- Scenario ottimistico
- Distribuzione dei risultati

La simulazione non rappresenta una previsione ma un insieme di possibili evoluzioni future.

---

# Frontiera Efficiente

La Frontiera Efficiente genera migliaia di allocazioni possibili.

Per ogni portafoglio vengono stimati:

- Rendimento atteso
- Volatilità
- Sharpe Ratio

---

## Portafoglio Min Vol

Portafoglio con volatilità minima.

---

## Portafoglio Max Sharpe

Portafoglio con il miglior rapporto rischio/rendimento.

---

## Portafoglio Selezionato

Ogni punto della frontiera può essere selezionato per analisi dettagliate.

Sono disponibili:

- Allocazione del portafoglio
- Confronto storico
- Metriche comparative

---

# Confronto Storico Frontiera

Per il portafoglio selezionato vengono mostrati:

- Grafico storico comparativo
- Confronto con il portafoglio attuale
- Confronto con benchmark

Metriche disponibili:

- Performance
- CAGR
- Volatilità
- Max Drawdown
- Sharpe Ratio

---

# Allocazioni

La tabella allocazioni mostra:

- Portafoglio attuale
- Portafoglio Min Vol
- Portafoglio Max Sharpe
- Portafoglio selezionato

---

# Formula Portafoglio

L'app genera automaticamente formule compatibili con il simulatore.

Esempio:

CSSPX.MI*60 + EIMI.MI*20 + AGGH.MI*20

Sono disponibili:

- Formula del portafoglio attuale
- Formula del portafoglio selezionato

Le formule possono essere copiate e riutilizzate direttamente nelle simulazioni.

---

# Portafogli Personalizzati

È possibile costruire portafogli tramite formule testuali.

Esempi:

CSSPX.MI*100

CSSPX.MI*60 + EIMI.MI*40

VWCE.DE*70 + AGGH.MI*30

I pesi sono espressi in percentuale.

---

# Note

- I risultati dipendono dalla qualità dei dati disponibili.
- Alcuni strumenti possono avere uno storico limitato.
- La Frontiera Efficiente e la simulazione Monte Carlo non costituiscono raccomandazioni di investimento.
- Le performance passate non garantiscono risultati futuri.

---

# Changelog

## Versione 2.x

Principali novità:

- Supporto multi conto
- Filtro conto dinamico
- Prezzo locale per strumenti esteri
- Grafico comparativo della Frontiera Efficiente
- Formula del portafoglio attuale
- Formula del portafoglio selezionato
- Metriche avanzate della Frontiera Efficiente
- Miglioramenti benchmark
- Miglioramenti del motore performance

---

Buona analisi!
