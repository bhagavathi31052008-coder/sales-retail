import pandas as pd
from sklearn.linear_model import LinearRegression

data = pd.read_csv("sales_data.csv")

data["Month_Number"] = range(1,13)

X = data[["Month_Number"]]
y = data["Sales"]

model = LinearRegression()
model.fit(X,y)

future_month = [[13]]

prediction = model.predict(future_month)

print("Predicted Sales for Next Month:", prediction[0])