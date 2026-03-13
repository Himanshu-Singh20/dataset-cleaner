import pandas as pd


def clean_dataset(input_file, output_file):
    try:
        print("Loading dataset...")
        df = pd.read_csv(input_file)

        print("Original shape:", df.shape)

        # Remove duplicate rows
        df = df.drop_duplicates()

        # Normalize column names
        df.columns = df.columns.str.lower().str.replace(" ", "_")

        # Fill missing values
        df = df.fillna("N/A")

        # Remove leading/trailing spaces from text
        df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)

        print("Cleaned shape:", df.shape)

        # Save cleaned dataset
        df.to_csv(output_file, index=False)

        print("Clean dataset saved to:", output_file)

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":

    input_file = input("Enter input CSV file: ")
    output_file = input("Enter output CSV file name: ")

    clean_dataset(input_file, output_file)