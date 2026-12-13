import sys
import pandas as pd

print('arguments', sys.argv)

month = int(sys.argv[1])

df = pd.DataFrame({"number_of_items": [1, 2], "days": ['wednesday', 'friday']})
df['month'] = month

df.to_parquet(f"output_{month}.parquet")

print(df.head())
print(f'hello pipeline, month={month}')