# Day 03 - Train a Baseline Classifier

## Objective
Train a simple baseline classifier and compare its accuracy with a Decision Tree classifier to predict student placement status.

## Files
- `college_students_120_task9.csv` - the Day 03 dataset. Student names are replaced with generic labels in this public copy to protect personal information; the feature values and placement labels are retained.
- `train_baseline_classifier.py` - the original classifier code used for the task.
- `requirements.txt` - required Python packages.

## Dataset overview
- Rows: 120 students
- Columns: 10
- Target column: `Placement_Status`
- Classes: 60 `Placed`, 60 `Not Placed`

### Features used
The model uses these six input features:
- `Age`
- `Attendance_Percent`
- `Study_Hours_Per_Day`
- `Internal_Marks`
- `Previous_CGPA`
- `Backlogs`

The target is `Placement_Status`. Student ID, Name, and Department are not used as model features.

### Missing values in the dataset
| Column | Missing values |
| --- | ---: |
| Attendance_Percent | 3 |
| Study_Hours_Per_Day | 3 |
| Internal_Marks | 2 |
| Previous_CGPA | 2 |

## Steps performed
1. Load the CSV file using Pandas.
2. Display the first five records, dataset shape, and missing-value counts.
3. Select the six numeric input features and the placement target.
4. Split the data into training and testing sets using a 75:25 split, with `random_state=42` and stratification.
5. Train a `DummyClassifier(strategy="most_frequent")` as the majority-class baseline.
6. Build a pipeline with `SimpleImputer(strategy="mean")` and `DecisionTreeClassifier(random_state=42)`.
7. Calculate accuracy for both models.
8. Compare the two accuracy scores.

## How to run
Open a terminal inside the `Day-03` folder and run:

```bash
python -m pip install -r requirements.txt
python train_baseline_classifier.py
```

## Result from the uploaded dataset
Using the supplied split and model settings, the run produced:

| Model | Accuracy |
| --- | ---: |
| Majority Classifier baseline | 50.00% |
| Decision Tree | 80.00% |

The test set contains 30 records (25% of 120). Results can vary if the dataset or training settings change.

## Key concepts learned
- Features and target
- Training and testing data
- Stratified train-test split
- Baseline classification with DummyClassifier
- Missing-value handling with SimpleImputer
- Decision Tree classification
- Model evaluation using accuracy
- Comparing a trained model against a simple baseline

## Note
This is a learning exercise using a student placement dataset. The model accuracy is an evaluation result on this particular test split, not a guarantee of real-world placement prediction performance.

## Google Colab execution screenshots

The following screenshots are from the completed Google Colab run. The student names in the dataset preview have been anonymized for this public repository.

### Dataset preview
![Anonymized student records preview](results/student_records_preview_anonymized.png)

### Model accuracy and comparison
![Baseline and Decision Tree accuracy results](results/model_accuracy.png)

Recorded results:
- Majority Classifier Accuracy: 50.0%
- Decision Tree Accuracy: 80.0%

The Decision Tree performed better than the majority-class baseline on this train/test split.
