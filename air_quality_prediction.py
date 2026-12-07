import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error, r2_score

# read CSV
df = pd.read_csv(
    'data/일별_평균_대기오염도정보_2025.csv',
    encoding='cp949'
)
print(df.head(3))

# Select Nowon form list
nowon = df[df['측정소명'] == '노원구'].copy()
print(nowon.head(3))

# Create Tommorw's PM10 column in list
nowon['다음날_PM10'] = nowon['미세먼지농도(㎍/㎥)'].shift(-1) # Shift moves value by one row - Tomorrow's date = current nowon - 1 phase shift
nowon = nowon.dropna(subset=['다음날_PM10']) # Drop last date due to no data
print(nowon.head(3))

# Create X input and y predict values
X = nowon[['미세먼지농도(㎍/㎥)']]
y = nowon['다음날_PM10']
print(X.shape)

# Split Train and test  
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42 # 20% of data used to test (evaluate), Hitchhike
)
print(len(X_train), len(X_test)) # Training and Testing data to be used printed

# Train linear regression
model = LinearRegression()
model.fit(X_train, y_train) # Trains model with data (80%)
print(model.coef_, model.intercept_) # Coefficency is how much y changes depending on value of x, and intercept is the value of y when x is 0, neat huh?

# Testing and predicting
y_pred = model.predict(X_test)
print(y_pred) # Model's prediction
print(y_test.values) # Actual measurement of PM10

# Evaluate
mae = mean_absolute_error(y_test, y_pred)
rmse = np.sqrt(mean_squared_error(y_test, y_pred))
r2 = r2_score(y_test, y_pred)
print('MAE:', round(mae, 2)) # Linear average error size, better lower
print('RMSE:', round(rmse, 2)) # Rooted average error size, harsher penalty for error, better lower
print('R2:', round(r2, 2)) # baseline average vs model's errors and if it did better, better higher.

# plot .matlib :)
plt.scatter(X_test, y_test, color='blue', label='Actual PM10')
plt.plot(X_test, y_pred, color='red', marker='o', label='Predicted PM10')
plt.xlabel("Today's PM10")
plt.ylabel("Tomorrow's PM10")
plt.legend()
plt.show()