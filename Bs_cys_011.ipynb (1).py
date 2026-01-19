import pandas as pd
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.preprocessing import LabelEncoder
import matplotlib.pyplot as plt

print("Program Started - Decision Tree")


data = {
    'Study_Hours': ['Low', 'High', 'Medium', 'High', 'Low', 'Medium'],
    'Attendance': ['Poor', 'Good', 'Good', 'Excellent', 'Poor', 'Good'],
    'Assignment': ['No', 'Yes', 'Yes', 'Yes', 'No', 'Yes'],
    'Result': ['Fail', 'Pass', 'Pass', 'Pass', 'Fail', 'Pass']
}

df = pd.DataFrame(data)
print("Dataset Loaded")


le = LabelEncoder()
for col in df.columns:
    df[col] = le.fit_transform(df[col])

print("Encoding Completed")


X = df[['Study_Hours', 'Attendance', 'Assignment']]
y = df['Result']


dt = DecisionTreeClassifier(criterion='entropy')
dt.fit(X, y)
print("Model Trained")


sample = [[1, 2, 1]]  # High Study, Good Attendance, Assignment Yes
prediction = dt.predict(sample)


if prediction[0] == 1:
    print("FINAL OUTPUT: STUDENT WILL PASS")
else:
    print("FINAL OUTPUT: STUDENT WILL FAIL")


plt.figure(figsize=(6, 6))
plot_tree(
    dt,
    feature_names=['Study_Hours', 'Attendance', 'Assignment'],
    class_names=['Fail', 'Pass'],
    filled=True
)
plt.title("Decision Tree Visualization - Student Result")
plt.show()

print("Program Finished - Decision Tree")import pandas as pd
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.preprocessing import LabelEncoder
import matplotlib.pyplot as plt

print("Program Started - Decision Tree")


data = {
    'Study_Hours': ['Low', 'High', 'Medium', 'High', 'Low', 'Medium'],
    'Attendance': ['Poor', 'Good', 'Good', 'Excellent', 'Poor', 'Good'],
    'Assignment': ['No', 'Yes', 'Yes', 'Yes', 'No', 'Yes'],
    'Result': ['Fail', 'Pass', 'Pass', 'Pass', 'Fail', 'Pass']
}

df = pd.DataFrame(data)
print("Dataset Loaded")


le = LabelEncoder()
for col in df.columns:
    df[col] = le.fit_transform(df[col])

print("Encoding Completed")


X = df[['Study_Hours', 'Attendance', 'Assignment']]
y = df['Result']


dt = DecisionTreeClassifier(criterion='entropy')
dt.fit(X, y)
print("Model Trained")


sample = [[1, 2, 1]]  # High Study, Good Attendance, Assignment Yes
prediction = dt.predict(sample)


if prediction[0] == 1:
    print("FINAL OUTPUT: STUDENT WILL PASS")
else:
    print("FINAL OUTPUT: STUDENT WILL FAIL")


plt.figure(figsize=(6, 6))
plot_tree(
    dt,
    feature_names=['Study_Hours', 'Attendance', 'Assignment'],
    class_names=['Fail', 'Pass'],
    filled=True
)
plt.title("Decision Tree Visualization - Student Result")
plt.show()

print("Program Finished - Decision Tree")