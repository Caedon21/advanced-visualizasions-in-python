import seaborn as sns
import matplotlib.pyplot as plt

# ---- PART 1: Bar Plot and Count Plot ----

df = sns.load_dataset('tips')
df = df.dropna()
print(df.head())
print(df.info())

sns.barplot(x='day', y='total_bill', hue='sex', data=df)
plt.title('Average Total Bill per Day by Gender')
plt.xlabel('Day')
plt.ylabel('Average Total ($)')
plt.show()

sns.countplot(x='day', hue='sex', data=df)
plt.title('Number of Diners per Day by Gender')
plt.xlabel('Day')
plt.ylabel('Count')
plt.show()

# ---- PART 2: Box Plot, Strip Plot and Swarm Plot ----

sns.boxplot(x='day', y='total_bill', data=df)
plt.title('spread of total bill per day')
plt.xlabel('Day')
plt.ylabel('Total Bill ($)')
plt.show()

sns.stripplot(x='day', y='total_bill', data=df, jitter=True)
plt.title('Every bill amount per day (strip plot)')
plt.xlabel('Day')
plt.ylabel('Total Bill ($)')
plt.show()

sns.swarmplot(x='day', y='total_bill', data=df)
plt.title('Every bill amount per day (swarm plot)')
plt.xlabel('Day')
plt.ylabel('Total Bill ($)')
plt.show()

# ---- PART 3: Join Plot ----
sns.joinplot(x='total_bill', y='tip', data=df)
plt.suptitle('total bill vs tip', y=1.02)
plt.show()

sns.jointplot(x='total_bill', y='tip', data=df, kind='kde')
plt.suptitle('total bill vs tip - KDE Joint Plot', y=1.02)
plt.show()

# ---- PART 4: Pair Plot ----
sns.pairplot(df[['total_bill', 'tip', 'size']])
plt.suptitle('Pair Plot - bill, tip and party size', y=1.02)
plt.show()

# ---- PART 5: Point Plot and Implot

sns.pointplot(x='day', y='total_bill', hue='sex', data=df)
plt.title('Average bill per day by gender')
plt.xlabel('Day')
plt.ylabel('Average bill ($)')
plt.show()

sns.Implot(x='total_bill', y='tip', data=df)
plt.title('Total bill vs tip - trend line')
plt.show()