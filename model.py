import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

data={
"Income":[50000,60000,30000,20000,80000],
"Loan":[20000,25000,10000,5000,40000],
"Credit":[700,750,500,400,800],
"Status":[1,1,0,0,1]
}
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# New Dataset

data={

"Income":[20000,30000,40000,50000,60000,70000],

"Loan":[10000,15000,20000,25000,30000,35000],

"Credit":[400,500,600,650,700,750],

"Age":[22,25,30,35,40,45],

"Employment":[0,0,1,1,1,1],

"Property":[0,0,1,1,1,1],

"Status":[0,0,1,1,1,1]

}

df=pd.DataFrame(data)

X=df[['Income','Loan','Credit','Age','Employment','Property']]

y=df['Status']

model=RandomForestClassifier()

model.fit(X,y)

pickle.dump(model,open("model.pkl","wb"))

print("New Model Created")
df=pd.DataFrame(data)

X=df[['Income','Loan','Credit']]
y=df['Status']

model=RandomForestClassifier()

model.fit(X,y)

pickle.dump(model,open("model.pkl","wb"))

print("Model Saved")