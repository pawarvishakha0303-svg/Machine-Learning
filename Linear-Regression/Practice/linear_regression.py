import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

hours = np.array([1,2,3,4,5,6,7,8]).reshape(-1,1)
marks = np.array([35,40,50,55,60,70,78,85])

model = LinearRegression() 
model.fit(hours, marks)

print("Predicted marks for 9 hours:", model.predict([[9]]))
plt.scatter(hours, marks)
plt.plot(hours, model.predict(hours), color='red')
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()
