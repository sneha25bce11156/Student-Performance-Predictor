# Student Performance Predictor

## Overview

This project is a simple machine learning application that predicts a student’s final exam score based on key factors like study hours, attendance, and previous marks.

It uses Linear Regression to find the relationship between these inputs and the final performance.

---

## Problem Statement

Students often do not know how their daily habits (like studying or attending classes) affect their final results.

This project aims to:

* Analyze important factors affecting performance
* Predict final exam scores based on those factors

---

## Solution

A machine learning model is trained using sample data to predict the final score of a student.

The user can input:

* Study hours per day
* Attendance percentage
* Previous marks

The system then:

* Predicts final marks
* Assigns a grade (A/B/C/D)

---

## Technologies Used

* Python
* NumPy
* Pandas
* Matplotlib
* Scikit-learn

---

## Features

* Generates a realistic dataset
* Trains a Linear Regression model
* Displays model accuracy (R² score)
* Takes user input from terminal
* Predicts final exam score
* Assigns grade based on score
* Simple data visualization (graph)

---

## How to Run the Project

### Step 1: Install required libraries

```bash
pip install numpy pandas matplotlib scikit-learn
```

### Step 2: Run the program

```bash
python student_performance_predictor.py
```

---

## Example Input

```
Study Hours: 5  
Attendance: 80  
Previous Marks: 75
```

## Example Output

```
Predicted Final Score: 78.5  
Predicted Grade: B
```

---

## Visualization

The project also displays a graph showing the relationship between study hours and final marks.

---

## Challenges Faced

* Understanding how machine learning models work
* Generating realistic dataset values
* Interpreting model accuracy (R² score)

---

## What I Learned

* Basics of machine learning
* How Linear Regression works
* Data handling using Pandas
* Model evaluation using R² score
* Importance of clean and simple code

---

## Future Improvements

* Add more features (sleep, stress level, etc.)
* Use advanced models for better accuracy
* Create a graphical user interface (GUI)
* Use real-world dataset instead of synthetic data

---

## Author

Sneha Sarkar
