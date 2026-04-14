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

data2 = pd.read_csv("titanic.csv")
print(data2.head())
print(data2.head(18))
print(data2.shape)
print(data2.info())
print(data2.describe())
print("\n\n\n'")
print(data2["Name"])
print(data2[["Name","Sex","Age"]])

print(data2["Age"].max())
adult = data2[data2["Age"] >= 18]
child = data2[data2["Age"] < 18]
print(adult.head())
print(child.head())
print(adult.shape)
print(child.shape)
print(child["Fare"].max())
print(adult["Fare"].max())


#combining multiple conditions
class_2_3 = data2[data2["Pclass"].isin([2,3])]
print(class_2_3.head(7))
print("\n\n\n")
print(class_2_3[["Name","Pclass","Fare"]])

print(class_2_3.shape)

class_2_3__3 = data2[(data2["Pclass"] == 2) | (data2["Pclass"] == 3)]
print("\n\n\n\n\nUsing or opperator")
print(class_2_3__3[["Name","Pclass","Fare"]])
print(class_2_3__3.shape)
print("\n\n\n\n\n\n")      
#Get the mean fare of Male travelling in Pclass 1
males = data2[(data2["Pclass"] == 1) & (data2["Sex"] == "male")]
print(males["Fare"].mean())
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    
female = data2[(data2["Pclass"] == 1) & (data2["Sex"]== "female")]
print(female["Fare"].mean())
