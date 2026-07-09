import streamlit as st
import pandas as pd 
import matplotlib.pyplot as plt
import numpy as np

records={

    "empid":[1001,1002,1003,1004,1005,1006,1007,1008,1009,1010,1011,1012],
    "ename":["smith","blake","king","sahil","kapil","sahil","pooja","lalit","mohit","mohinderpal","palak","meera"],
    "job":["manager","salesman","president","salesman","programmer","salesman","clerk","clerk","programmer","salesman","clerk","salesman"],
    "salary":[45000,21000,89000,29000,80000,25000,32000,34000,79000,21000,33000,30000],
    "comm":[100,300,np.nan,100,100,np.nan,200,200,np.nan,200,np.nan,300],
    "deptno":[10,20,10,10,20,30,10,20,10,30,20,10]
}
df=pd.DataFrame(records)

options = st.multiselect(
    'Select jobs:',
    df['job'].unique()
)
if options:
    filtered_df = df[df["job"].isin(options)]
else:
    filtered_df = df

st.table(filtered_df)

filtered_df = df[df['job'].isin(options)]

st.table(filtered_df)

plt.bar(filtered_df['job'], filtered_df['salary'])  

a=['manager','salesman','programmer','clerk','president']
b=df['job'].value_counts(sort = False)
plt.bar(a, b)
plt.bar_label(plt.bar(a, b))
st.pyplot(plt)