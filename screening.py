from rapidfuzz import fuzz
import pandas as pd

customers = pd.read_csv("customers.csv")
sanctions = pd.read_csv("sanctions.csv")

def check_name(name):
    for s in sanctions['name']:
        if fuzz.ratio(name, s) > 85:
            return "Match"
    return "Clear"

customers['status'] = customers['name'].apply(check_name)

print(customers)
