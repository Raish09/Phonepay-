import pandas as pd, mysql.connector, matplotlib.pyplot as plt

conn = mysql.connector.connect(host="localhost", user="root", password="", database="phonepe")

# Yearly Transactions
df = pd.read_sql("SELECT year, SUM(amount) as amt FROM aggregated_transaction GROUP BY year", conn)
plt.bar(df["year"], df["amt"])
plt.title("Yearly Transactions")
plt.show()

# Device Share
df2 = pd.read_sql("SELECT brand, SUM(count) as users FROM aggregated_user GROUP BY brand", conn)
plt.pie(df2["users"], labels=df2["brand"], autopct="%1.1f%%")
plt.title("Device Share")
plt.show()
