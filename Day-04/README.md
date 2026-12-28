# Day 04 - Build a Neural Network using PyTorch

## Objective
Build and train a feed-forward neural network with PyTorch to predict student placement status. Track and plot training loss and validation loss over 100 epochs.

## Files
- `train_neural_network.py` - the Colab/Jupyter version of the task code.
- `requirements.txt` - libraries required to run the task.
- Dataset: `Day-03/college_students_120_task9.csv` in this repository.

## Dataset
The model uses six input features:
- `Age`
- `Attendance_Percent`
- `Study_Hours_Per_Day`
- `Internal_Marks`
- `Previous_CGPA`
- `Backlogs`

The target is `Placement_Status`, converted to 1 for `Placed` and 0 otherwise.

## Steps performed
1. Load the student placement CSV file.
2. Separate the six input features and the placement target.
3. Split the data into training and validation sets (80:20), using stratification.
4. Fill missing feature values with the training-set mean.
5. Standardize the features using a scaler fitted only on the training set.
6. Convert the feature and target arrays to PyTorch tensors.
7. Build a neural network with two hidden layers (16 and 8 neurons) using ReLU activation.
8. Train the model for 100 epochs using `BCEWithLogitsLoss` and the Adam optimizer.
9. Calculate validation loss without updating model weights.
10. Plot training loss and validation loss and save the graph as `loss_plot.png`.

## Run in Google Colab
The script reads the dataset from `/content/college_students_120_task9.csv`.

1. Download the dataset from [Day 03](../Day-03/college_students_120_task9.csv).
2. Upload it to the Colab session so it appears at `/content/college_students_120_task9.csv`.
3. Install dependencies:

```python
!pip install -r requirements.txt
```

4. Run the script:

```python
!python train_neural_network.py
```

The script saves `loss_plot.png` in the current working directory and displays the plot.

## Libraries used
- **Pandas:** load and select data from the CSV file.
- **NumPy:** imported in the script; no NumPy function is explicitly used in this version.
- **PyTorch:** define, train, and evaluate the neural network.
- **Scikit-learn:** split the data, fill missing values, and standardize features.
- **Matplotlib:** plot training and validation loss.

## Expected output
The script prints training loss and validation loss every 10 epochs, then displays the loss graph and prints a completion message. Actual loss values and the graph are generated when the script is run.

**Status:** Code and documentation uploaded. Local/Colab execution has not been verified here.

## Google Colab execution evidence

The screenshots below are from the completed 100-epoch Google Colab training run.

### Epoch training and validation loss log

![Training and validation loss log](results/training_epoch_log.png)

### Training and validation loss graph

![Training and validation loss graph](results/training_validation_loss.png)

## Observations from this run
- At epoch 10, training loss was 0.5176 and validation loss was 0.5222.
- Validation loss reached its lowest displayed value of 0.2741 at epoch 30.
- At epoch 100, training loss was 0.0400 while validation loss was 0.4601.
- Training loss continued to decrease while validation loss increased after its earlier minimum. This pattern suggests the model may be overfitting.

**Status:** Executed in Google Colab for 100 epochs. Training log and loss-curve evidence uploaded.
