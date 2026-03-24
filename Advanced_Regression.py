import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt

df1 = pd.read_csv(r'C:\Users\TAQHI\Desktop\House PRice PRedictions\train.csv')
df2 = pd.read_csv(r'C:\Users\TAQHI\Desktop\House PRice PRedictions\test.csv')
print(df1)
print(df2)

print(df1.columns)
print(df2.columns)

if 'SalePrice' not in df2.columns:
    df2['SalePrice'] = 0
df = pd.concat([df1,df2],axis=0)
df = df.set_index('Id')

df.head()
df.isnull().sum()

#df_null = df[df.isnull().sum()[df.isnull().sum()>0].index]
#df_null.head()

#sns.heatmap(df_null.isnull())
#plt.show()

#df_objects = df[df.select_dtypes(include=['object']).columns]
#df = df.drop(df[df_objects].isna().sum()[df_objects.isna().sum()>1000],axis=1)

#df_objects = df_objects.drop(df_objects[df_objects.isna().sum()[df_objects.isna().sum()>1000].i])
#df_objects = df_objects.fillna('null')
#df_objects_encoded = pd.get_dummies(df_objects)

#df_objects['utilities'].value_counts()