# Dataset Cleaner (with Python)


A simple Python tool to clean messy CSV datasets automatically.

## Features

- Remove duplicate rows
- Normalize column names
- Fill missing values
- Trim extra spaces in text
- Export cleaned dataset

## Technologies

- Python
- Pandas

## Installation

Install dependencies:

```
pip install pandas
```

## Usage

Run the script:

```
python dataset_cleaner.py
```

Enter the input CSV file and output file name.

Example:


Enter input CSV file: sample_data.csv
Enter output CSV file name: updated_sample_data.csv


## Example

Input dataset:

name	age	city
heman	11	Delhi
greyskull	24	Noida
iron man	25	Almore
iron man	25	Almore
john cena	24	Banglore


Output dataset:

name	age	city
heman	11	Delhi
greyskull	24	Noida
iron man	25	Almore
john cena	24	Banglore


## Author

Himanshu
