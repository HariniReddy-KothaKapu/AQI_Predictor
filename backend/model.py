import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import pickle

# Load dataset
data = pd.read_csv('beijing_pm25.csv')

# Remove rows where pm2.5 is NA
data = data.dropna(subset=['pm2.5'])

# Select numeric features
X = data[['DEWP', 'TEMP', 'PRES', 'Iws', 'Is', 'Ir']]
y = data['pm2.5']

# Split data into train and test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Linear Regression
lr = LinearRegression()
lr.fit(X_train, y_train)

# Save trained model
with open('linear_model.pkl', 'wb') as f:
    pickle.dump(lr, f)

print("Model trained and saved!")
