import pandas as pd

df = pd.read_csv("../data/bank-full.csv", sep=';')

print(df.head())

print("\nShape:")
print(df.shape)

print("\nConversions:")
print(df['y'].value_counts())

total_contacts = len(df)
conversions = len(df[df['y'] == 'yes'])

conversion_rate = round(
    (conversions / total_contacts) * 100,
    2
)

print("\nTotal Contacts:", total_contacts)
print("Conversions:", conversions)
print("Conversion Rate:", conversion_rate, "%")