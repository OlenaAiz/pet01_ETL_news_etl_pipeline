from pipeline import extract
from transform import transform
from load import load

def main():
    raw_data = extract()
    clean_data = transform(raw_data)
    load(clean_data)

if __name__ == "__main__":
    main()
