import pandas as pd

def load_data(filepath):
    df = pd.read_csv(filepath)
    df = df.dropna()
    return df
