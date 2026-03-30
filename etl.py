import os
import json
import pandas as pd
import mysql.connector

# =========================
# DATABASE CONNECTION
# =========================
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Shiva@1002",
    database="phonepe"
)

cursor = conn.cursor()

# =========================
# GENERIC INSERT FUNCTION
# =========================
def insert_df(df, table):
    cols = ",".join(df.columns)
    placeholders = ",".join(["%s"] * len(df.columns))
    
    query = f"INSERT INTO {table} ({cols}) VALUES ({placeholders})"
    
    for i, row in df.iterrows():
        cursor.execute(query, tuple(row))
    
    conn.commit()


# =========================
# 1. AGGREGATED TRANSACTION
# =========================
def aggregated_transaction(path):
    data = []
    for state in os.listdir(path):
        for year in os.listdir(f"{path}/{state}"):
            for file in os.listdir(f"{path}/{state}/{year}"):

                with open(f"{path}/{state}/{year}/{file}") as f:
                    d = json.load(f)

                    for item in d['data']['transactionData']:
                        data.append([
                            state, int(year), int(file.strip(".json")),
                            item['name'],
                            item['paymentInstruments'][0]['count'],
                            item['paymentInstruments'][0]['amount']
                        ])

    df = pd.DataFrame(data, columns=[
        "state","year","quarter","transaction_type","count","amount"
    ])
    insert_df(df, "aggregated_transaction")


# =========================
# 2. AGGREGATED USER
# =========================
def aggregated_user(path):
    data = []
    for state in os.listdir(path):
        for year in os.listdir(f"{path}/{state}"):
            for file in os.listdir(f"{path}/{state}/{year}"):

                with open(f"{path}/{state}/{year}/{file}") as f:
                    d = json.load(f)

                    try:
                        for item in d['data']['usersByDevice']:
                            data.append([
                                state, int(year), int(file.strip(".json")),
                                item['brand'],
                                item['count'],
                                item['percentage']
                            ])
                    except:
                        pass

    df = pd.DataFrame(data, columns=[
        "state","year","quarter","brand","count","percentage"
    ])
    insert_df(df, "aggregated_user")


# =========================
# 3. AGGREGATED INSURANCE
# =========================
def aggregated_insurance(path):
    data = []
    for state in os.listdir(path):
        for year in os.listdir(f"{path}/{state}"):
            for file in os.listdir(f"{path}/{state}/{year}"):

                with open(f"{path}/{state}/{year}/{file}") as f:
                    d = json.load(f)

                    for item in d['data']['transactionData']:
                        data.append([
                            state, int(year), int(file.strip(".json")),
                            item['name'],
                            item['paymentInstruments'][0]['count'],
                            item['paymentInstruments'][0]['amount']
                        ])

    df = pd.DataFrame(data, columns=[
        "state","year","quarter","insurance_type","count","amount"
    ])
    insert_df(df, "aggregated_insurance")


# =========================
# 4. MAP TRANSACTION
# =========================
def map_transaction(path):
    data = []

    for year in os.listdir(path):
        year_path = f"{path}/{year}"

        for file in os.listdir(year_path):

            if not file.endswith(".json"):
                continue

            with open(f"{year_path}/{file}") as f:
                d = json.load(f)

                for item in d['data']['hoverDataList']:
                    data.append([
                        "India",
                        int(year),
                        int(file.strip(".json")),
                        item['name'],
                        item['metric'][0]['count'],
                        item['metric'][0]['amount']
                    ])

    df = pd.DataFrame(data, columns=[
        "state","year","quarter","district",
        "count","amount"
    ])

    insert_df(df, "map_transaction")

# =========================
# 5. MAP USER
# =========================
def map_user(path):
    data = []

    for year in os.listdir(path):
        year_path = f"{path}/{year}"

        for file in os.listdir(year_path):

            # ✅ Skip folders
            if not file.endswith(".json"):
                continue

            file_path = f"{year_path}/{file}"

            with open(file_path) as f:
                d = json.load(f)

                for district, val in d['data']['hoverData'].items():
                    data.append([
                        "India",  # state not available
                        int(year),
                        int(file.strip(".json")),
                        district,
                        val['registeredUsers'],
                        val['appOpens']
                    ])

    df = pd.DataFrame(data, columns=[
        "state","year","quarter","district",
        "registered_users","app_opens"
    ])

    insert_df(df, "map_user")

# =========================
# 6. MAP INSURANCE
# =========================
def map_insurance(path):
    data = []

    for year in os.listdir(path):
        year_path = f"{path}/{year}"

        for file in os.listdir(year_path):

            # ✅ Skip folders
            if not file.endswith(".json"):
                continue

            file_path = f"{year_path}/{file}"

            with open(file_path) as f:
                d = json.load(f)

                for item in d['data']['hoverDataList']:
                    data.append([
                        "India",  # state not available
                        int(year),
                        int(file.strip(".json")),
                        item['name'],
                        item['metric'][0]['count'],
                        item['metric'][0]['amount']
                    ])

    df = pd.DataFrame(data, columns=[
        "state","year","quarter","district",
        "count","amount"
    ])

    insert_df(df, "map_insurance")

# =========================
# 7. TOP TRANSACTION
# =========================
def top_transaction(path):
    data = []
    for state in os.listdir(path):
        for year in os.listdir(f"{path}/{state}"):
            for file in os.listdir(f"{path}/{state}/{year}"):

                with open(f"{path}/{state}/{year}/{file}") as f:
                    d = json.load(f)

                    for item in d['data']['pincodes']:
                        data.append([
                            state, int(year), int(file.strip(".json")),
                            item['entityName'],
                            item['metric']['count'],
                            item['metric']['amount']
                        ])

    df = pd.DataFrame(data, columns=[
        "state","year","quarter","entity_name","count","amount"
    ])
    insert_df(df, "top_transaction")


# =========================
# 8. TOP USER
# =========================
def top_user(path):
    data = []
    for state in os.listdir(path):
        for year in os.listdir(f"{path}/{state}"):
            for file in os.listdir(f"{path}/{state}/{year}"):

                with open(f"{path}/{state}/{year}/{file}") as f:
                    d = json.load(f)

                    for item in d['data']['pincodes']:
                        data.append([
                            state, int(year), int(file.strip(".json")),
                            item['name'],
                            item['registeredUsers']
                        ])

    df = pd.DataFrame(data, columns=[
        "state","year","quarter","entity_name","registered_users"
    ])
    insert_df(df, "top_user")


# =========================
# 9. TOP INSURANCE
# =========================
def top_insurance(path):
    data = []
    for state in os.listdir(path):
        for year in os.listdir(f"{path}/{state}"):
            for file in os.listdir(f"{path}/{state}/{year}"):

                with open(f"{path}/{state}/{year}/{file}") as f:
                    d = json.load(f)

                    for item in d['data']['pincodes']:
                        data.append([
                            state, int(year), int(file.strip(".json")),
                            item['entityName'],
                            item['metric']['count'],
                            item['metric']['amount']
                        ])

    df = pd.DataFrame(data, columns=[
        "state","year","quarter","entity_name","count","amount"
    ])
    insert_df(df, "top_insurance")


# =========================
# RUN ALL FUNCTIONS
# =========================
if __name__ == "__main__":

    base = "data"

    aggregated_transaction(f"{base}/aggregated/transaction/country/india/state")
    aggregated_user(f"{base}/aggregated/user/country/india/state")
    aggregated_insurance(f"{base}/aggregated/insurance/country/india/state")

    map_transaction(f"{base}/map/transaction/hover/country/india")
    map_user(f"{base}/map/user/hover/country/india")
    map_insurance(f"{base}/map/insurance/hover/country/india")

    top_transaction(f"{base}/top/transaction/country/india/state")
    top_user(f"{base}/top/user/country/india/state")
    top_insurance(f"{base}/top/insurance/country/india/state")

    print("✅ ALL DATA INSERTED SUCCESSFULLY")