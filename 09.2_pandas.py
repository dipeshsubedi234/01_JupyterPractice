# pandas
# In AI, Pandas is the foundational Python library for data manipulation and preprocessing.
# environment verification
import pandas as pd
import numpy as np
print(f"Pandas version: {pd.__version__}")
print(f"Numpy version: {np.__version__}")

# ID Structures, creating the series:
#raw data
scores=[85,90,78,92]
# convert this into the series
score_series=pd.Series(scores)
print(score_series)

#series with custom indexes
alt_index=['User_A','User_B','User_C','User_D']
custom_series=pd.Series([85,90,78,92],index=alt_index)
print(custom_series)

# dataframes from dictionary
# 2D, convert from dictionary to dataframes
infrastructure={
    'server_id':[1001,1002,1003],
    'RAM_GB':[16,32,64],
    'Active':[True,False,True],
}
df_server=pd.DataFrame(infrastructure)
print(df_server)

#list to data frrames
row_matrix=[
    [101,'Tokyo',0.02],
    [102,'osaka',0.15],
]
header_labels=['Node','Location','Latency']
df_network=pd.DataFrame(row_matrix,columns=header_labels)
print(df_network)

# explicit index assignment
infrastructure={
    'server_id':[1001,1002,1003],
    'RAM_GB':[16,32,64],
    'Active':[True,False,True],
}
df_server=pd.DataFrame(infrastructure)
df_labeled=pd.DataFrame(infrastructure,index=['sys_aplha','sys_beta','sys_gama'])
print(df_labeled)

# shape of the data into matrix
print(df_labeled.shape)

#printing the column also
print(df_labeled.columns)

"""
        1. Student Marks Analysis System ⭐ (Best for Beginners)
        
        Dataset Columns:
        
        Student_ID
        Name
        Math
        Science
        English
        
        Tasks:
        
        Create a DataFrame
        Calculate total marks
        Calculate average marks
        Find highest and lowest scorer
        Display students with average > 80
        Save results to CSV
 
"""
import pandas as pd
#2.create dataframe
data = {
    "Student_ID": [101, 102, 103, 104, 105],
    "Name": ["kiran", "yen", "mayat", "aung", "hieu"],
    "Math": [85, 90, 78, 88, 95],
    "Science": [80, 92, 75, 85, 89],
    "English": [82, 87, 80, 90, 91]
}

df = pd.DataFrame(data)

print(df)

# 3.Step 3: Calculate Total Marks
df["Total"]=df["Math"]+df["Science"]+df["English"]
print(df)

# 4. Step 4: Calculate Average Marks
df["Average"]=df["Total"]/3
print(df[["Name", "Average"]])

#5. Step 5: Find Highest Scorer
highest = df.loc[df["Total"].idxmax()] # df loc=> Uses that row index label to extract the entire single row from the DataFrame.
print(highest)                         # id max=> index maximum

# 6. lowest marks
lowest = df.loc[df["Total"].idxmin()]
print(lowest)

#7. Step 7: Display Students with Average Greater Than 80
result = df[df["Average"] > 80]
print(result[["Name", "Average"]])

#8. assign the grades for student
def grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    else:
        return "D"

df["Grade"] = df["Average"].apply(grade)

print(df[["Name", "Average", "Grade"]])

# saving to csv file:
df.to_csv("student_result.csv", index=False)
print("File saved successfully.")