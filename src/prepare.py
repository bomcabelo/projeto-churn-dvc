import os
import pandas as pd
from sklearn.model_selection import train_test_split
from pandas.errors import EmptyDataError

RAW_PATH = "data/raw/churn.csv"
OUT_DIR = "data/processed"


def main():
    try:
        df = pd.read_csv(RAW_PATH)
    except FileNotFoundError:
        raise FileNotFoundError(f"Arquivo não encontrado: {RAW_PATH}")
    except EmptyDataError:
        raise ValueError(f"O arquivo '{RAW_PATH}' está vazio (sem colunas).")

    # Preencher NaNs nas colunas numéricas com a mediana
    df = df.fillna(df.median(numeric_only=True))

    train, test = train_test_split(df, test_size=0.2, random_state=42)

    os.makedirs(OUT_DIR, exist_ok=True)
    train.to_csv(f"{OUT_DIR}/train.csv", index=False)
    test.to_csv(f"{OUT_DIR}/test.csv", index=False)

    print("[OK] prepare: gerou train.csv e test.csv")


if __name__ == "__main__":
    main()
