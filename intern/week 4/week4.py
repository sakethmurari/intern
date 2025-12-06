import pandas as pd
import matplotlib.pyplot as plt


df=pd.read_csv("data1.csv")   

plt.figure()
plt.bar(df['Month'], df['Food'])
plt.title("Food Expenses per Month")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.show()

plt.figure()
plt.plot(df['Month'], df['Transport'], marker='o')
plt.title("Transport Expense Trend")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.show()
