import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
import matplotlib.pyplot as plt
from sklearn.metrics import r2_score

# Load dataset
data = pd.read_csv("dataset.csv")

# Clean column names (safety step)
data.columns = data.columns.str.strip()

# Features and target
X = data[['study_hours', 'attendance', 'sleep_hours']]
y = data['marks']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Model evaluation
error = mean_absolute_error(y_test, predictions)
print("Mean Absolute Error:", error)

r2 = r2_score(y_test, predictions)
print("R2 Score:", r2)

# Custom prediction
study_hours = float(input("Enter study hours: "))
attendance = float(input("Enter attendance percentage: "))
sleep_hours = float(input("Enter sleep hours: "))

input_data = pd.DataFrame(
    [[study_hours, attendance, sleep_hours]],
    columns=['study_hours', 'attendance', 'sleep_hours']
)

predicted_score = model.predict(input_data)

print("Predicted Marks:", predicted_score[0])

#Visualisation
plt.scatter(data['study_hours'], data['marks'])
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.show()

plt.scatter(data['attendance'], data['marks'])
plt.xlabel("Attendance")
plt.ylabel("Marks")
plt.title("Attendance vs Marks")
plt.show()

plt.scatter(data['sleep_hours'], data['marks'])
plt.xlabel("Sleep Hours")
plt.ylabel("Marks")
plt.title("Sleep Hours vs Marks")
plt.show()