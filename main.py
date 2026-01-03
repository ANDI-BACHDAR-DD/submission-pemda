from utils.extract import extract_data
from utils.transform import transform_data
from utils.load import load_csv

def main():
    raw = extract_data()
    clean = transform_data(raw)
    load_csv(clean)

if __name__ == "__main__":
    main()
