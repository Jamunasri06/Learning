import pandas as pd
import matplotlib.pyplot as plt
series = pd.Series([1,2,3,4])
print(series)
dict = {
    "name":["jamuna","devi","ramachandran","srija","srae","balaji"],
    "age":[19,42,54,16,19,20]
}
fram = pd.DataFrame(dict)
print(fram)
print(fram["name"].dtype)
fram.plot(x="name",y="age")
plt.show()

fram.plot.bar(x="name",y="age")
plt.show()