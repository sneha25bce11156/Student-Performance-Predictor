import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# Create Dataset

np.random.seed(42)

data_size = 150

study_hours = np.random.uniform(1, 10, data_size)
attendance = np.random.uniform(50, 100, data_size)
previous_marks = np.random.uniform(40, 100, data_size)

# Formula to simulate final marks (with some randomness)
final_marks = (
    5 * study_hours +
    0.3 * attendance +
    0.5 * previous_marks +
    np.random.normal(0, 5, data_size)
)

# Create DataFrame
df = pd.DataFrame({
    "StudyHours": study_hours,
    "Attendance": attendance,
    "PreviousMarks": previous_marks,
    "FinalMarks": final_marks
})

print("\nSample Data:\n", df.head())

# Train Model

X = df[["StudyHours", "Attendance", "PreviousMarks"]]
y = df["FinalMarks"]

model = LinearRegression()
model.fit(X, y)

# Predictions for training data
y_pred = model.predict(X)

# Accuracy
r2 = r2_score(y, y_pred)
print("\nModel R² Score:", round(r2, 2))

# Visualization

plt.scatter(df["StudyHours"], df["FinalMarks"])
plt.xlabel("Study Hours")
plt.ylabel("Final Marks")
plt.title("Study Hours vs Final Marks")
plt.show()

# User Input Prediction

print("\n--- Enter Student Details ---")

study = float(input("Enter study hours per day: "))
attend = float(input("Enter attendance percentage: "))
prev = float(input("Enter previous marks: "))

input_data = np.array([[study, attend, prev]])

prediction = model.predict(input_data)

print("\nPredicted Final Score:", round(prediction[0], 2))

# Grade Classification

score = prediction[0]

if score >= 85:
    grade = "A"
elif score >= 70:
    grade = "B"
elif score >= 50:
    grade = "C"
else:
    grade = "D"

print("Predicted Grade:", grade)