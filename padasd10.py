import pandas as pd
di={"n ame":["ayush ","rohan","rahul","yash"],
    "roll_no":[1,2,3,4],
    "branch":["ETCE","AIML","CSE","DSE"]}
S1 = pd.DataFrame(di,[1,2,3,4])
print(S1)
S1.to_csv("mydata.csv")
