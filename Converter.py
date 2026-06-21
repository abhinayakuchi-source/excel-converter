import pandas as pd
import argparse
import logging

logging.basicConfig(
    filename="converter.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def convert_csv_to_excel(input_file, output_file):
    try:
        df = pd.read_csv(input_file)

        # Remove extra spaces
        df.columns = df.columns.str.strip()

        # Fill missing values
        df = df.fillna("N/A")

        # Convert date columns if present
        for col in df.columns:
            try:
                df[col] = pd.to_datetime(df[col], errors='coerce')
            except:
                pass

        # Rename columns
        df.columns = [col.title() for col in df.columns]

        # Save to Excel
        df.to_excel(output_file, index=False)

        logging.info(f"Successfully converted {input_file} to {output_file}")
        print("Conversion completed successfully!")

    except Exception as e:
        logging.error(str(e))
        print("Error:", e)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="CSV to Excel Converter")
    parser.add_argument("-i", "--input", required=True, help="Input CSV file")
    parser.add_argument("-o", "--output", required=True, help="Output Excel file")

    args = parser.parse_args()

    convert_csv_to_excel(args.input, args.output)