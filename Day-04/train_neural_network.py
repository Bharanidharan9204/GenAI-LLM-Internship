import pandas as pd
import numpy as np
import torch
import torch.nn as nn
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler


# Step 1: Load dataset
# In Colab/Jupyter notebooks, __file__ is not defined. We load directly from /content/.
df = pd.read_csv("/content/college_students_120_task9.csv")

X = df[
    [
        "Age",
        "Attendance_Percent",
        "Study_Hours_Per_Day",
        "Internal_Marks",
        "Previous_CGPA",
        "Backlogs"
    ]
]

y = (df["Placement_Status"] == "Placed").astype(int)


# Step 2: Split training and validation data

X_train, X_val, y_train, y_val = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# Step 3: Handle missing values and scale data

imputer = SimpleImputer(strategy="mean")
scaler = StandardScaler()

X_train = imputer.fit_transform(X_train)
X_val = imputer.transform(X_val)

X_train = scaler.fit_transform(X_train)
X_val = scaler.transform(X_val)


# Step 4: Convert data into PyTorch tensors

X_train = torch.tensor(X_train, dtype=torch.float32)
X_val = torch.tensor(X_val, dtype=torch.float32)

y_train = torch.tensor(
    y_train.to_numpy().reshape(-1, 1),
    dtype=torch.float32
)

y_val = torch.tensor(
    y_val.to_numpy().reshape(-1, 1),
    dtype=torch.float32
)


# Step 5: Build neural network

model = nn.Sequential(
    nn.Linear(6, 16),
    nn.ReLU(),

    nn.Linear(16, 8),
    nn.ReLU(),

    nn.Linear(8, 1)
)


# Step 6: Set loss function and optimizer

criterion = nn.BCEWithLogitsLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.01
)


# Step 7: Train neural network

epochs = 100

train_losses = []
val_losses = []

for epoch in range(epochs):

    model.train()

    optimizer.zero_grad()

    outputs = model(X_train)

    loss = criterion(outputs, y_train)

    loss.backward()

    optimizer.step()

    train_losses.append(loss.item())


    # Validation

    model.eval()

    with torch.no_grad():

        val_outputs = model(X_val)

        val_loss = criterion(val_outputs, y_val)

        val_losses.append(val_loss.item())


    if (epoch + 1) % 10 == 0:

        print(
            f"Epoch [{epoch+1}/{epochs}] "
            f"Training Loss: {loss.item():.4f} "
            f"Validation Loss: {val_loss.item():.4f}"
        )


# Step 8: Plot training and validation loss

plt.plot(train_losses, label="Training Loss")
plt.plot(val_losses, label="Validation Loss")

plt.xlabel("Epochs")
plt.ylabel("Loss")

plt.title("Training and Validation Loss")

plt.legend()
plt.grid()

# Saved in current working directory instead of using __file__
plt.savefig(
    Path.cwd() / "loss_plot.png"
)

plt.show()

print("\nNeural Network Training Completed!")
