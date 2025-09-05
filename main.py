import pandas as pd

# CSV = Comma Seperated Values
# JSON = JavaScript Object Notation

df = pd.read_csv("data.csv")

# To read a json file

dfjson = pd.read_json("pokemon.json")


# Printing a DataFrame directly will provide the first 5 rows and the last 5 rows
# Data will be truncated if too large

# To print the ENTIRE DataFrame, use .to_string()

# NaN = Not a Number

print(dfjson.to_string())




