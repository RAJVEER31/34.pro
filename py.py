import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('Company Sales Data.csv')

print(data.head())

plt.figure(figsize=(10, 5))
plt.plot(data['month_number'], data['total_profit'], linestyle=':', marker='o', color='blue', linewidth=3, markerfacecolor='black', markeredgecolor='black')
plt.title('Month-wise Profit of the Company')
plt.xlabel('Month')
plt.ylabel('Profit')
plt.grid()
plt.show()

plt.figure(figsize=(10, 5))
plt.plot(data['month'], data['facecream'], marker='o', linewidth=3, label='Face Cream')
plt.plot(data['month'], data['facewash'], marker='o', linewidth=3, label='Face Wash')
plt.plot(data['month'], data['toothpaste'], marker='o', linewidth=3, label='Toothpaste')
plt.plot(data['month'], data['bathingsoap'], marker='o', linewidth=3, label='Bathing Soap')
plt.plot(data['month'], data['shampoo'], marker='o', linewidth=3, label='Shampoo')
plt.plot(data['month'], data['moisturizer'], marker='o', linewidth=3, label='Moisturizer')
plt.title('Month-wise Sales Data for All Products')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.legend()
plt.grid()
plt.show()

import numpy as np
bar_width = 0.35
index = np.arange(len(data['month']))
plt.figure(figsize=(10, 5))
plt.bar(index, data['facecream'], bar_width, label='Face Cream', color='b')
plt.bar(index + bar_width, data['facewash'], bar_width, label='Face Wash', color='r')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.title('Sales Comparison of Face Cream and Face Wash per Month')
plt.xticks(index + bar_width / 2, data['month'])
plt.legend()
plt.show()