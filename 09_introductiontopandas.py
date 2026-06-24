import pandas as pd
import numpy as np
print(f"pandas version:", pd.__version__)
print(f"numpy version", np.__version__)

# creating the series
scores=[85,90,78,92]
 # convert to series
score_series = pd.Series(scores)
print(score_series)

# series with the index
alt_index=['user_a','user_b','user_c','user_d']
custom_series=pd.Series(scores,index=alt_index)
print(custom_series)

#constructing 2 d structures
infrastructure={
    'server_id':[1001,1002,1003,1004],
    'ram gb':['4gb','8gb','32gb', '64gb'],
    'active':[True, False, False, False],
}
df_servers=pd.DataFrame(infrastructure)
print(df_servers)

#
row_matrix=[
    [101,'tokyo',2],
    [102,'tokyo',3],
    [103,'tokyo',4],
]
header_labels=['Node', 'location', 'latency']
df_network=pd.DataFrame(row_matrix,columns=header_labels)
print(df_network)

#
infrastructure={
    'server_id':[1001,1002,1003,1004],
    'ram gb':['4gb','8gb','32gb', '64gb'],
    'active':[True, False, False, False],
}

#Enforce tracking names directly at the 2D DataFrame instantiation using the index keyword:
df_labeled = pd.DataFrame(infrastructure, index=['sys_alpha', 'sys_beta', 'sys_gamma', 'sys_delta'])
print(df_labeled)

# data frames from lists (Row-oriented)
row_matrix=[
    [101,'tokyo',0.02],
    [102,'tokyo',0.15],
]
header_labels=['Node', 'location', 'latency']
df_network=pd.DataFrame(row_matrix,columns=header_labels)
print(df_network)

# explicit index assignment
df_labeled=pd.DataFrame(infrastructure, index=['sys_alpha', 'sys_beta', 'sys_gamma', 'sys_delta'])
print(df_labeled)

#inspecting core matrics scales
print(df_servers.shape)
print(df_labeled.columns)

# file input operations
try:
    dataset=pd.read_csv('iris.csv')
    print("file stram connection established")
except FileNotFoundError:
    print("file not exist")