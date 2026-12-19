# CSV to MySQL (Pipeline ETL)

Progetto Python che implementa una semplice pipeline **ETL** (**E**xtract, **T**ransform, **L**oad) per estrarre dati da un file CSV, pulirli e caricarli in un database MySQL/MariaDB.

## Funzionalità

- **Extract (`extract`)**: legge il file `data/order.csv` tramite `pandas`, gestendo eventuali righe malformate con `on_bad_lines="warn"`.
- **Transform (`transform`)**:
  - rimuove le righe con valori mancanti in `email` o `amount`;
  - normalizza le email (rimozione spazi superflui e conversione in minuscolo);
  - converte `amount` in formato numerico scartando i valori non validi (`errors="coerce"`);
  - filtra gli importi mantenendo solo quelli positivi (`> 0`);
  - elimina i duplicati.
- **Load (`load`)**:
  - legge le credenziali dal file `.env`;
  - crea automaticamente il database e la tabella `orders` eseguendo `schemes.sql`;
  - inserisce o aggiorna i dati puliti tramite query parametrizzata (`INSERT ... ON DUPLICATE KEY UPDATE`) per garantire l'idempotenza, con gestione degli errori (`try / except / finally`) e `rollback` in caso di problemi.

## Struttura del progetto

```text
CSV_to_mysql/
├── data/
│   └── order.csv        # File CSV di input
├── .env                 # Variabili d'ambiente (non tracciato da Git)
├── .gitignore           # File e cartelle esclusi da Git
├── main.py              # Script principale ETL
├── requirements.txt     # Dipendenze Python
└── schemes.sql          # Schema SQL per database e tabella
```

## Requisiti

- Python 3.x
- MySQL / MariaDB (es. tramite XAMPP)

## Installazione e utilizzo

1. **Clona il repository** e spostati nella cartella del progetto.

2. **Crea e attiva un ambiente virtuale**:
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

3. **Installa le dipendenze**:
   ```powershell
   pip install -r requirements.txt
   ```

4. **Configura le variabili d'ambiente**:
   Crea un file `.env` nella cartella principale con i parametri di connessione al tuo server MySQL:
   ```env
   DB_HOST=localhost
   DB_USER=root
   DB_PASSWORD=
   ```

5. **Avvia MySQL** (es. da XAMPP Control Panel) ed **esegui lo script**:
   ```powershell
   python main.py
   ```
