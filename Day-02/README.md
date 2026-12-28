# Day 02 - Clean a CSV with Pandas and NumPy

## Objective
Clean a simple student database stored in a CSV file by identifying and filling missing values.

## Files
- `students.csv` - a privacy-safe copy of the task dataset. Student names are replaced with generic labels; the columns, remaining values, and missing cells are retained.
- `clean_students.py` - the original simple code used for this task.
- `requirements.txt` - the Python libraries used.

## Dataset
The CSV contains 20 records and these five columns:
- `Name`
- `Age`
- `Mark`
- `Department`
- `Attendance`

Missing values in the uploaded source dataset:
| Column | Missing values |
| --- | ---: |
| Age | 3 |
| Mark | 2 |
| Department | 2 |
| Attendance | 3 |

## Cleaning steps
1. Read the CSV using `pd.read_csv("students.csv")`.
2. Count the number of records before cleaning with `len(df)`.
3. Find missing values in each column using `df.isnull().sum()`.
4. Fill missing values:
   - `Age` with the mean of the Age column.
   - `Mark` with the mean of the Mark column.
   - `Department` with the most common value using `mode()[0]`.
   - `Attendance` with the mean of the Attendance column.
5. Check the missing-value counts again.
6. Count the records after cleaning and compare the counts.

## Libraries
- **Pandas:** reading the CSV, detecting missing values, filling missing values, and counting records.
- **NumPy:** imported in the original task code; no NumPy function is called in this version.

## How to run
Open a terminal in this `Day-02` folder and run:

```bash
python -m pip install -r requirements.txt
python clean_students.py
```

## Important observations
- Mean is used for the numeric columns: Age, Mark, and Attendance.
- Mode is used for the categorical Department column.
- The code fills missing values; it does not delete records.
- Therefore, the count before and after cleaning should remain the same (20).
- The original code prints the missing-value counts after cleaning but does not save a cleaned CSV file.

To save the cleaned data as a separate file, add this line after filling the missing values:

```python
df.to_csv("cleaned_students.csv", index=False)
```

## Learning outcome
Practised loading a CSV file, checking missing values, filling numeric and categorical missing values, and comparing record counts before and after cleaning.

**Status:** Code and privacy-safe task dataset are uploaded. Run the script locally to verify the output.
