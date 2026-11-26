import pandas as pd

df=pd.read_csv("Course.csv")
text=df.groupby("course").size()
for p,n in text.items():
    print(f"{p}:{n:02d}")
