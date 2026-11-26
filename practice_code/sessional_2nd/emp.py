import pandas as pd

df=pd.read_csv("employee.csv")
df["HRA"]=df["salary"]*(18/100)
print(df)
df.to_csv("employee_with_hra.csv",index=False,float_format="%.2f")