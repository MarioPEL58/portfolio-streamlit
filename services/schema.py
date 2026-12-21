COLUMN_ALIASES = {
    "ID": ["id"],
    "Intermediario": ["intermediario", "broker", "banca", "bank"],
    "Conto": ["conto", "account", "portfolio", "subaccount", "sub-account"],
    "Ticker": ["ticker", "symbol", "simbolo"],
    "ISIN": ["isin"],
    "Data": ["data", "date"],
    "Quantita": ["quantità", "quantita", "quantity", "qty", "qta"],
    "Prezzo": ["prezzo", "price"],
    "SpeseEuro": ["spese euro", "spese", "commissioni", "fees", "fee"],
    "Tassa": ["tassa", "tax"],
    "Cambio": ["cambio", "fx", "exchange rate"],
    "FlussoNetto": ["flusso netto", "cash flow", "net cash flow"],
    "Prezzo medio s/carico": ["prezzo medio", "pmc", "average price"],
    "Nome": ["nome", "name", "descrizione"],
    "Tipo": ["tipo", "type", "categoria"],
    "Area": ["area", "region", "geografia"],
    "Settore": ["settore", "sector", "industry"],
    "Emittente": ["emittente", "issuer", "provider"],
    "Valuta": ["valuta", "currency"],
        # NUOVA
    "Moltiplicatore": ["moltiplicatore","multiplier","contract multiplier","contract size"],
}
DIVIDEND_ALIASES = {
    "ID": ["id"],
    "Data": ["data", "date"],
    "DividendoNetto": [
        "dividendi euro netti",
        "dividendo netto",
        "net dividend"
    ],
    "DividendoTotale": [
        "dividendi totali euro",
        "dividendo totale",
        "gross dividend"
    ],
    "Nome": ["nome", "name"],
    "Valuta": ["valuta", "currency"]
}
REQUIRED_OPERATION_COLUMNS = ["Ticker", "Data", "Quantita","Prezzo"]
REQUIRED_DIVIDEND_COLUMNS = ["Data", "DividendoNetto"]
REQUIRED_START_COLUMNS = ["Data", "Ticker", "Quantita", "Prezzo"]
REQUIRED_CASH_COLUMNS = ["Data","Valuta","Importo",]
REQUIRED_MANUAL_PRICE_COLUMNS = ["Data","Ticker","Valore",]

SHEET_ALIASES = {
    "Operazioni": [
        "operazioni",
        "operations",
        "trades",
        "movimenti",
        "transactions",
        "orders"
    ],

    "DividendiCedole": [
        "dividendi cedole",
        "dividendi",
        "cedole",
        "dividends",
        "coupons",
        "income"
    ],
    # ✅ NUOVO
    "Start": [
        "start",
        "iniziale",
        "posizioni iniziali",
        "portafoglio iniziale",
        "baseline",
        "opening"
    ],
    "MovimentiCash": [
        "movimenticash",
        "movimenti cash",
        "cash",
        "cashflow",
        "cash flow",
        "cash movements",
        "cashmovements",
        "liquidita",
        "liquidità",
        "movimenti conto",
        "trasferimenti",
        "cash transfer",
        "cash transfers",
    ],
        "ValoriManuali": [
        "valorimanuali",
        "valori manuali",
        "manual_prices",
        "manual price",
        "manual prices",
        "prices manual",
        "prezzi manuali",
    ],
}
OPTION_TYPE_ALIASES = [
    "opzioni",
    "options",
    "option",
    "opt",
]

CASH_ALIASES = {
    "Data": [
        "data",
        "date",
        "date/time",
        "datetime",
    ],

    "Valuta": [
        "valuta",
        "currency",
        "currencyprimary",
    ],

    "Importo": [
        "importo",
        "amount",
        "net amount",
    ],

    "Descrizione": [
        "descrizione",
        "description",
    ],
}

MANUAL_PRICE_ALIASES = {
    "Data": [
        "data",
        "date",
    ],

    "Ticker": [
        "ticker",
        "symbol",
        "simbolo",
    ],

    "Valore": [
        "valore",
        "value",
        "close",
        "prezzo",
        "price",
        "nav",
    ],

    "Valuta": [
        "valuta",
        "currency",
    ],
}
