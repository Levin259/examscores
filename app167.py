import pandas as pd
import numpy as np
examData={'name':['Levi', 'John', 'Jimmy', 'Timmy', 'Jack', 'Ryan', 'Lil', 'Nick'],
          'score':[100, 30, 60, 10, 50, 70, 55.506, 1],
          'attempts':[1, 2, 1, 10, 3, 1, 1, 5],
          'qualify':['yes', 'no', 'yes', 'no', 'no', 'yes', 'yes', 'get out']}
labels=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h']
df=pd.DataFrame(examData, index=labels)
print(df)

