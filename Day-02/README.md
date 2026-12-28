# Day 02 - Clean a CSV with Pandas and NumPy

## Objective
Clean a small student database stored in a CSV file using Pandas and NumPy.

## Files
- `student_data.csv` - practice student records with a few common data-quality issues.
- `clean_student_data.py` - Python script that cleans the CSV and saves a new file.
- `requirements.txt` - libraries required for this task.
- `cleaned_student_data.csv` - generated output after running the script (not committed; generate it locally).

The included CSV is a small practice dataset for this task. Use the original internship dataset instead when it is available, keeping a backup before cleaning.

## What the dataset demonstrates
The practice CSV includes missing values, extra spaces, inconsistent city-name capitalization, a non-numeric marks value, a repeated student ID, and a blank student name.

## Cleaning steps
1. Read the CSV file using `pandas.read_csv()`.
2. Remove extra spaces from column names and text values.
3. Convert Age, Marks, and Student_ID to numeric values.
4. Treat invalid numeric values and blank cells as missing values.
5. Remove rows without a student ID or name.
6. Remove repeated student IDs, keeping the first record.
7. Fill missing ages with the median and missing marks with the mean.
8. Standardize text capitalization.
9. Use NumPy's `np.where()` to add a Pass / Needs Improvement result.
10. Save the cleaned data to `cleaned_student_data.csv`.

## Libraries used
- **Pandas:** reading, cleaning, filtering, handling missing values, removing duplicates, and saving CSV data.
- **NumPy:** creating the result column and calculating the average marks.

## How to run

Activate your Python virtual environment first. Then install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the script from this folder:

```bash
python clean_student_data.py
```

The script prints a small summary and creates `cleaned_student_data.csv` in the same folder.

## Expected result
The terminal displays the number of original and cleaned records, the number removed, and the average marks. The cleaned CSV contains consistent text values, numeric Age and Marks columns, and a Result column.

## Concepts learned
- Reading and writing CSV files
- Data cleaning with Pandas
- Handling missing and invalid values
- Removing duplicate records
- Basic NumPy operations
- Saving a cleaned dataset

**Status:** Practice files and instructions added. Run the script locally to verify the output.
