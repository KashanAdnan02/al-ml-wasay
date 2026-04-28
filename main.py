# What is pandas?
# How to install pandas? //-- pip install pandas
# How to use pandas?
# Why Pandas?

import pandas as pd


# Series and Data Frame


# data = [40, 56 , 98] # Series
# s = pd.Series(data)

# print(s)



# data = {
#     "name" : ["abc", "def"],
#     "age" : [20, 25]
# }


# df = pd.DataFrame(data)
# print(df)

# name   age

# abc    20
# def    25

import pandas as pd
import numpy as np

data = {
    'Employee_ID': np.arange(1001, 1101),
    'Department': np.random.choice(['Sales', 'Engineering', 'HR', 'Marketing'], 100),
    'Monthly_Salary': np.random.randint(4000, 9000, 100),
    'Performance_Score': np.round(np.random.uniform(1.0, 5.0, 100), 1),
    'Remote_Worker': np.random.choice([True, False], 100),
    'Join_Date': pd.date_range(start='2023-01-01', periods=100, freq='W')
}

df = pd.DataFrame(data)
# null_ratio = 0.1 

# mask = np.random.rand(*df.shape) < null_ratio
# df = df.mask(mask)
# print(df.head())

# print(df.tail())

# print(df.info()) // Columns Name Kitna Rows

# print(df.shape) // columns or rows count

# print(df.columns) // kitna columns


# print(df.head().loc[0,"Performance_Score"])

# print(df.iloc[5, 5])

# print(df.isnull().iloc[6, 1])

# print(df.dropna())

# print(data)
# print(df.loc[1])