import pandas as pd

emp = pd.read_csv(r"D:\notes\python\practice_code\sessional_2nd\employ.csv")
dept=pd.read_csv(r"D:\notes\python\practice_code\sessional_2nd\department.csv")
emp_dept=pd.merge(emp,dept,on="DID")
emp_dept.columns=["Ename","EID","Salary","DID","DName","DLocation"]
emp_dept.to_csv("emp_with_dept.csv")