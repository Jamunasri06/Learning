import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Month": [1, 2, 3, 4, 5],
    "Sales": [100, 150, 120, 200, 180]
}

df = pd.DataFrame(data)

df.plot(x="Month", y="Sales")

plt.show()