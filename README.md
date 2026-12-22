# Travel and Tourism

This application allows users to explore travel destinations, compare
travel costs, view tourism statistics and manage travel records.
It also includes an AI assistant, a Cyber Security Console and an
IT Operations Console.

**Data:** Three synthetic datasets generated using ChatGPT and stored
in the `DATA/` folder.

| Dataset | Description |
|---|---|
| `raw.csv` | Travel and tourism data |
| `cyber_security_incidents.csv` | Cyber security incident data |
| `it_operations.csv` | IT system performance data |

## Run it

```bash
python -m pip install -r requirements.txt
python load_data.py
python -m streamlit run main.py
```

To use the Ask AI page, add your Groq API key to
`.streamlit/secrets.toml` (never upload that file).

## Pages

| Page | Purpose |
|---|---|
| Main | User registration and login |
| Data | Browse, search and filter travel packages |
| Dashboard | View travel statistics and charts |
| Manage | Add, update and delete travel records |
| Ask AI | Ask questions about the travel dataset |
| Cyber Console | Monitor security events and assess potential threats |
| IT Console | Monitor system performance and assess system health |

## What is in it

| File | Job |
|---|---|
| `DATA/` | Contains the three datasets |
| `load_data.py` | Loads the datasets into the database |
| `main.py`, `pages/` | The Streamlit application |
| `app_model/` | Database, users, records, login state and AI |
| `app_model/console_records.py` | Database operations for the Cyber and IT consoles |
| `requirements.txt` | Required Python libraries |
| `README.md` | Project description and instructions |