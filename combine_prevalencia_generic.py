import os
import logging
import argparse
import pandas as pd
from glob import glob

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def combine_health_data(directory):
    """Combines Spanish health prevalence data from all CSV files found in the specified directory.

    Args:
        directory (str): The directory where CSV files are located.

    Returns:
        DataFrame: Combined DataFrame containing all health data.

    Raises:
        FileNotFoundError: If no CSV files are found in the directory.
    """
    logging.info(f"Starting data combination in directory: {directory}")

    # Use glob to find all csv files in the specified directory
    file_pattern = os.path.join(directory, "*.csv")
    all_files = glob(file_pattern)

    if not all_files:
        logging.error("No CSV files found in the specified directory.")
        raise FileNotFoundError("No CSV files found in the specified directory.")

    # Combine all data into a single DataFrame
    combined_data = pd.concat((pd.read_csv(f) for f in all_files), ignore_index=True)
    logging.info("Data combination complete.")
    return combined_data

def save_combined_data(data, output_file):
    """Saves the combined DataFrame to a CSV file.

    Args:
        data (DataFrame): The DataFrame to save.
        output_file (str): The output file path where the combined data will be saved.
    """
    data.to_csv(output_file, index=False)
    logging.info(f"Combined data saved to {output_file}")

def main():
    # Set up argument parser
    parser = argparse.ArgumentParser(description="Combine Spanish health prevalence data from CSV files.")
    parser.add_argument('directory', type=str, help="The directory where CSV files are located.")
    parser.add_argument('--output', type=str, default='combined_health_data.csv', help="Output file name (default: combined_health_data.csv)")

    args = parser.parse_args()

    try:
        combined_data = combine_health_data(args.directory)
        save_combined_data(combined_data, args.output)
    except Exception as e:
        logging.error(f"An error occurred: {e}")

if __name__ == "__main__":
    main()