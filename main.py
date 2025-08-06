import sklearn
import numpy 
import pandas

data = pandas.read_csv("titanic.csv")

data = data.drop("Name")
data = data.drop("Parents/Children Aboard")
data = data.drop("Siblings/Spouses Aboard")

print(data.isnull().sum())

print(numpy.median(data["Age"]))