import pandas as pd
import os

def clean_data(df):
    df.columns = df.columns.str.strip()
    cols_to_drop = ['Index', 'Address', 'ERC20 most sent token type', 'ERC20_most_rec_token_type']
    df = df.drop(columns=cols_to_drop, errors='ignore')
    df = df.fillna(0)
    zero_var_cols = df.select_dtypes(include='number').columns[df.select_dtypes(include='number').var() == 0]
    df = df.drop(columns=zero_var_cols)
    return df.drop_duplicates()

if __name__ == "__main__":
    input_path = "namadataset_raw/transaction_dataset.csv"
    output_dir = "preprocessing/namadataset_preprocessing"
    output_path = os.path.join(output_dir, "cleaned_ethereum_data.csv")

    df_raw = pd.read_csv(input_path)
    df_clean = clean_data(df_raw)

    os.makedirs(output_dir, exist_ok=True)
    df_clean.to_csv(output_path, index=False)