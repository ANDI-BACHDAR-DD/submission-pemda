def load_csv(df, filename="products.csv"):
    try:
        df.to_csv(filename, index=False)
    except IOError as e:
        print(f"Load error: {e}")
