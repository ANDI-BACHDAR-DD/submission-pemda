import pandas as pd

def transform_data(raw_data):
    try:
        df = pd.DataFrame(raw_data)

        # 1. Filter out invalid titles
        df = df[~df["Title"].isin(["Unknown Product"])]
        
        # 2. Clean Price
        # Remove "Price Unavailable" rows
        df = df[df["Price"] != "Price Unavailable"]
        # Remove "$" and convert to float, then to IDR
        df["Price"] = (
            df["Price"]
            .str.replace("$", "", regex=False)
            .astype(float)
            * 16000
        )

        # 3. Clean Rating
        # Remove "Invalid Rating" and "Not Rated"
        df = df[~df["Rating"].str.contains("Invalid Rating|Not Rated", regex=True)]
        # Extract the number (e.g., "3.9" from "⭐ 3.9 / 5")
        df["Rating"] = (
            df["Rating"]
            .str.extract(r"(\d\.\d)")
            .astype(float)
        )

        # 4. Clean Colors
        # Extract number from "5 Colors"
        df["Colors"] = (
            df["Colors"]
            .str.extract(r"(\d+)")
            .astype(int)
        )

        # 5. Clean Size
        df["Size"] = df["Size"].str.replace("Size: ", "", regex=False)
        
        # 6. Clean Gender
        df["Gender"] = df["Gender"].str.replace("Gender: ", "", regex=False)

        # Drop duplicates
        df = df.drop_duplicates()
        
        # Drop any remaining nulls
        df = df.dropna()

        return df

    except Exception as e:
        print(f"Transform error: {e}")
        return pd.DataFrame()
