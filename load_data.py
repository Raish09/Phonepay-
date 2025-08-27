# A ama Database(XAMPP) nu Connection karyu che je apde ZIP file Dowload karu ne GITHUB per thi and ama je JSAN file Hati 
    # anu CSV convert karyu bahdu karyu che .



import mysql.connector, json, os

# ✅ MySQL Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="phonepe"
)
cursor = conn.cursor()

# 🔹 Counter dictionary for summary
counters = {
    "transaction": 0,
    "user": 0,
    "insurance": 0,
    "map_transaction": 0,
    "map_user": 0,
    "map_insurance": 0,
    "top_transaction": 0,
    "top_user": 0,
    "top_insurance": 0
}

# ✅ Helper function for loading JSON safely
def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# ==============================================================
# 1) Aggregated Transaction
# ==============================================================
base_path = r"C:\Users\HP\OneDrive\r.mansuri\OneDrive\Desktop\ML-Project\PhonePe\pulse-master\data\aggregated\transaction\country\india"
for year_folder in os.listdir(base_path):
    year_path = os.path.join(base_path, year_folder)
    if os.path.isdir(year_path) and year_folder.isdigit():
        for file in os.listdir(year_path):
            if file.endswith(".json"):
                data = load_json(os.path.join(year_path, file))
                year = int(year_folder)
                quarter = int(file.replace(".json",""))

                txns = data.get("data", {}).get("transactionData")
                if txns:
                    for txndata in txns:
                        txn_type = txndata["name"]
                        pi = txndata.get("paymentInstruments", [])
                        if pi and isinstance(pi, list):
                            count = pi[0].get("count", 0)
                            amount = pi[0].get("amount", 0)
                        else:
                            count, amount = 0, 0

                        cursor.execute("""
                        INSERT INTO aggregated_transaction (state, year, quarter, transaction_type, count, amount)
                        VALUES (%s, %s, %s, %s, %s, %s)
                        """, ("india", year, quarter, txn_type, count, amount))
                        counters["transaction"] += 1


# ==============================================================
# 2) Aggregated User
# ==============================================================
base_path = r"C:\Users\HP\OneDrive\r.mansuri\OneDrive\Desktop\ML-Project\PhonePe\pulse-master\data\aggregated\user\country\india"
for year_folder in os.listdir(base_path):
    year_path = os.path.join(base_path, year_folder)
    if os.path.isdir(year_path) and year_folder.isdigit():
        for file in os.listdir(year_path):
            if file.endswith(".json"):
                data = load_json(os.path.join(year_path, file))
                year = int(year_folder)
                quarter = int(file.replace(".json",""))

                users = data.get("data", {}).get("usersByDevice")
                if users:
                    for u in users:
                        brand = u.get("brand", "Unknown")
                        count = u.get("count", 0)
                        percentage = u.get("percentage", 0.0)

                        cursor.execute("""
                        INSERT INTO aggregated_user (state, year, quarter, brand, count, percentage)
                        VALUES (%s, %s, %s, %s, %s, %s)
                        """, ("india", year, quarter, brand, count, percentage))
                        counters["user"] += 1


# ==============================================================
# 3) Aggregated Insurance
# ==============================================================
base_path = r"C:\Users\HP\OneDrive\r.mansuri\OneDrive\Desktop\ML-Project\PhonePe\pulse-master\data\aggregated\insurance\country\india"
for year_folder in os.listdir(base_path):
    year_path = os.path.join(base_path, year_folder)
    if os.path.isdir(year_path) and year_folder.isdigit():
        for file in os.listdir(year_path):
            if file.endswith(".json"):
                data = load_json(os.path.join(year_path, file))
                year = int(year_folder)
                quarter = int(file.replace(".json",""))

                insdata = data.get("data", {}).get("insuranceData")
                txns = data.get("data", {}).get("transactionData")
                if txns:
                    for txndata in txns:
                        pi = txndata.get("paymentInstruments", [])
                        if pi and isinstance(pi, list):
                            count = pi[0].get("count", 0)
                            amount = pi[0].get("amount", 0)
                        else:
                            count, amount = 0, 0

                        cursor.execute("""
                        INSERT INTO aggregated_insurance (state, year, quarter, count, amount)
                        VALUES (%s, %s, %s, %s, %s)
                        """, ("india", year, quarter, count, amount))
                        counters["insurance"] += 1



# ==============================================================
# 4) Map Transaction
# ==============================================================
base_path = r"C:\Users\HP\OneDrive\r.mansuri\OneDrive\Desktop\ML-Project\PhonePe\pulse-master\data\map\transaction\hover\country\india"
for year_folder in os.listdir(base_path):
    year_path = os.path.join(base_path, year_folder)
    if os.path.isdir(year_path) and year_folder.isdigit():
        for file in os.listdir(year_path):
            if file.endswith(".json"):
                data = load_json(os.path.join(year_path, file))
                year = int(year_folder)
                quarter = int(file.replace(".json",""))

                hover = data.get("data", {}).get("hoverDataList")
                if hover:
                    for d in hover:
                        district = d.get("name", "Unknown")
                        metric = d.get("metric", [])
                        if metric and isinstance(metric, list):
                            count = metric[0].get("count", 0)
                            amount = metric[0].get("amount", 0)
                        else:
                            count, amount = 0, 0

                        cursor.execute("""
                        INSERT INTO map_transaction (state, year, quarter, district, count, amount)
                        VALUES (%s, %s, %s, %s, %s, %s)
                        """, ("india", year, quarter, district, count, amount))
                        counters["map_transaction"] += 1


# ==============================================================
# 5) Map User
# ==============================================================
base_path = r"C:\Users\HP\OneDrive\r.mansuri\OneDrive\Desktop\ML-Project\PhonePe\pulse-master\data\map\user\hover\country\india"
for year_folder in os.listdir(base_path):
    year_path = os.path.join(base_path, year_folder)
    if os.path.isdir(year_path) and year_folder.isdigit():
        for file in os.listdir(year_path):
            if file.endswith(".json"):
                data = load_json(os.path.join(year_path, file))
                year = int(year_folder)
                quarter = int(file.replace(".json",""))

                hover = data.get("data", {}).get("hoverData")
                if hover:
                    for d, val in hover.items():
                        registeredUsers = val.get("registeredUsers", 0)
                        appOpens = val.get("appOpens", 0)

                        cursor.execute("""
                        INSERT INTO map_user (state, year, quarter, district, registeredUsers, appOpens)
                        VALUES (%s, %s, %s, %s, %s, %s)
                        """, ("india", year, quarter, d, registeredUsers, appOpens))
                        counters["map_user"] += 1


# ==============================================================
# 6) Map Insurance
# ==============================================================
base_path = r"C:\Users\HP\OneDrive\r.mansuri\OneDrive\Desktop\ML-Project\PhonePe\pulse-master\data\map\insurance\hover\country\india"
for year_folder in os.listdir(base_path):
    year_path = os.path.join(base_path, year_folder)
    if os.path.isdir(year_path) and year_folder.isdigit():
        for file in os.listdir(year_path):
            if file.endswith(".json"):
                data = load_json(os.path.join(year_path, file))
                year = int(year_folder)
                quarter = int(file.replace(".json",""))

                hover = data.get("data", {}).get("hoverDataList")
                if hover:
                    for d in hover:
                        district = d.get("name", "Unknown")
                        metric = d.get("metric", {})

                        # ✅ handle dict OR list
                        if isinstance(metric, list):
                            if len(metric) > 0:
                                count = metric[0].get("count", 0)
                                amount = metric[0].get("amount", 0)
                            else:
                                count, amount = 0, 0
                        elif isinstance(metric, dict):
                            count = metric.get("count", 0)
                            amount = metric.get("amount", 0)
                        else:
                            count, amount = 0, 0

                        cursor.execute("""
                        INSERT INTO map_insurance (state, year, quarter, district, count, amount)
                        VALUES (%s, %s, %s, %s, %s, %s)
                        """, ("india", year, quarter, district, count, amount))
                        counters["map_insurance"] += 1


# ==============================================================
# 7) Top Transaction
# ==============================================================
base_path = r"C:\Users\HP\OneDrive\r.mansuri\OneDrive\Desktop\ML-Project\PhonePe\pulse-master\data\top\transaction\country\india"
for year_folder in os.listdir(base_path):
    year_path = os.path.join(base_path, year_folder)
    if os.path.isdir(year_path) and year_folder.isdigit():
        for file in os.listdir(year_path):
            if file.endswith(".json"):
                data = load_json(os.path.join(year_path, file))
                year = int(year_folder)
                quarter = int(file.replace(".json",""))

                pincodes = data.get("data", {}).get("pincodes")
                if pincodes:
                    for e in pincodes:
                        pincode = e.get("entityName", "NA")
                        metric = e.get("metric", {})
                        count = metric.get("count", 0)
                        amount = metric.get("amount", 0)

                        cursor.execute("""
                        INSERT INTO top_transaction (state, year, quarter, pincode, count, amount)
                        VALUES (%s, %s, %s, %s, %s, %s)
                        """, ("india", year, quarter, pincode, count, amount))
                        counters["top_transaction"] += 1


# ==============================================================
# 8) Top User
# ==============================================================
base_path = r"C:\Users\HP\OneDrive\r.mansuri\OneDrive\Desktop\ML-Project\PhonePe\pulse-master\data\top\user\country\india"
for year_folder in os.listdir(base_path):
    year_path = os.path.join(base_path, year_folder)
    if os.path.isdir(year_path) and year_folder.isdigit():
        for file in os.listdir(year_path):
            if file.endswith(".json"):
                data = load_json(os.path.join(year_path, file))
                year = int(year_folder)
                quarter = int(file.replace(".json",""))

                pincodes = data.get("data", {}).get("pincodes")
                if pincodes:
                    for e in pincodes:
                        pincode = e.get("name", "NA")
                        registeredUsers = e.get("registeredUsers", 0)

                        cursor.execute("""
                        INSERT INTO top_user (state, year, quarter, pincode, registeredUsers)
                        VALUES (%s, %s, %s, %s, %s)
                        """, ("india", year, quarter, pincode, registeredUsers))
                        counters["top_user"] += 1


# ==============================================================
# 9) Top Insurance (if dataset exists)
# ==============================================================
base_path = r"C:\Users\HP\OneDrive\r.mansuri\OneDrive\Desktop\ML-Project\PhonePe\pulse-master\data\top\insurance\country\india"
if os.path.exists(base_path):
    for year_folder in os.listdir(base_path):
        year_path = os.path.join(base_path, year_folder)
        if os.path.isdir(year_path) and year_folder.isdigit():
            for file in os.listdir(year_path):
                if file.endswith(".json"):
                    data = load_json(os.path.join(year_path, file))
                    year = int(year_folder)
                    quarter = int(file.replace(".json",""))

                    pincodes = data.get("data", {}).get("pincodes")
                    if pincodes:
                        for e in pincodes:
                            pincode = e.get("entityName", "NA")
                            metric = e.get("metric", {})
                            count = metric.get("count", 0)
                            amount = metric.get("amount", 0)

                            cursor.execute("""
                            INSERT INTO top_insurance (state, year, quarter, pincode, count, amount)
                            VALUES (%s, %s, %s, %s, %s, %s)
                            """, ("india", year, quarter, pincode, count, amount))
                            counters["top_insurance"] += 1


# ✅ Commit & Close
conn.commit()
conn.close()

# ✅ Summary Print
print("\n✅ Data Inserted Successfully!")
for k, v in counters.items():
    print(f"   {k}: {v}")
