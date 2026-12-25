# Travel and Tourism

Travel and Tourism is an interactive web app for exploring travel data.
It is designed for users who want to view travel statistics, manage
records and ask AI questions. It also has Cyber and IT consoles.


## Run it

```
python -m pip install -r requirements.txt
python fetch_data.py      # get the data
python load_data.py       # put it in the database
streamlit run main.py     # start the app
```

To use the Ask AI page, add your API key to your local secrets file
(never upload that file).


## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | Gets the travel data |
| `load_data.py` | Loads the data into the database |
| `main.py` | Starts the Streamlit app |
| `auth.py` | Handles login and passwords |
| `pages/` | Contains the app pages |
| `app_model/` | Contains classes and functions |
| `DATA/` | Contains datasets |
| `tests/` | Contains automated tests |


## How to Use

1. Download the project from GitHub.
2. Install the required packages using `python -m pip install -r requirements.txt`.
3. Run `python load_data.py` to load the travel data into the database.
4. Start the website using `streamlit run main.py`.
5. Register a new account or log in.
6. Explore the Data and Dashboard pages, manage travel records, and use the Ask AI, Cyber Console and IT Console features.

**Note:** An API key is required to use the Ask AI feature.

