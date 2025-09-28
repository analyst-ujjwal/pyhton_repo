import pandas as pd

file_path = r"/Users/ujjwalkumar/Desktop/python/Orders 2015.csv"


df = pd.read_csv(file_path, encoding="latin1")
# df.dropna(inplace=True)
pd.options.display.max_rows = 100
x= df.mode()
df.fillna(x, inplace = True)
print(df.to_string())
