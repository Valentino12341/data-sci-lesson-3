import pandas as pd 
data = pd.DataFrame({# making the data
    "name":["sam","luka","valentino","abel","manon","thalia"],
    "leeftijd":[18,15,17,16,38,15],
    "stad":["purmerend","purmerend","amsterdam","amsterdam","amsterdam","amsterdam"]
})


print(data.head())#prints the first 5 rows 
print(data.head(6))# prints all 6 rows
print(data.shape)#shows the amount of rows and collums
print(data.info())# prints info about the data like if its empty or not 
print(data.describe())# shows data about the numbers
print(data["name"])
print(data["leeftijd"].min())
print(data["leeftijd"].mean())
print(data["leeftijd"].max())
print("\n\n\n")
print(data["leeftijd"])
print("\n\n\n")
print("\n\n\n")
print("\n\n\n")

#READING THE TITANICSFILE

data2 = pd.read_csv("lesson_3/titanic.csv")
print(data2.head())
print(data2.head(18))
print(data2.shape)
print(data2.info())
print(data2.describe())