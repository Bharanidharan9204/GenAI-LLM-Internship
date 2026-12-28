# Day 02 - Clean a CSV with Pandas and NumPy

## Objective
Clean a simple student database stored in a CSV file by identifying and filling missing values.

## Files
- `students.csv` - small **synthetic sample dataset** with missing values, provided so the script can be run. It is not represented as the original internship dataset.
- `clean_students.py` - the code used for this task, preserving the simple approach.
- `requirements.txt` - the required Python libraries.

## Steps performed
1. Read the CSV file using `pd.read_csv()`.
2. Count the records before cleaning using `len(df)`.
3. Find missing values in every column using `df.isnull().sum()`.
4. Fill missing values:
   - `Age` with the mean of the Age column.
   - `Mark` with the mean of the Mark column.
   - `Department` with the most common value using mode.
   - `Attendance` with the mean of the Attendance column.
5. Check missing values again after cleaning.
6. Count the records after cleaning and compare the counts.

## Libraries used
- **Pandas:** reading the CSV, detecting missing values, filling missing values, and counting records.
- **NumPy:** imported in the task code. This particular version does not call a NumPy function; the cleaning operations are performed using Pandas.

## How to run
Open a terminal inside the `Day-02` folder and run:

```bash
python -m pip install -r requirements.txt
python clean_students.py
```

## Important observations
- Mean is used for numeric columns: Age, Mark, and Attendance.
- Mode is used for the categorical Department column.
- The code fills missing values; it does not delete rows.
- Therefore, the count before and after cleaning should remain the same.
- The original code prints the missing-value counts after cleaning, but does not save a new CSV file.

To save the cleaned data as a separate file, you can add this line after filling the missing values:

```python
df.to_csv("cleaned_students.csv", index=False)
```

## Learning outcome
Practised loading a CSV file, checking missing values, filling numeric and categorical missing values, and comparing record counts before and after cleaning.

**Status:** Code and illustrative sample CSV uploaded. Run the script locally to verify the output.
