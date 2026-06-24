#We will use this model Data frame containing sample Al

import pandas as pd
data = {
    'Model': ['Alpha', 'Beta', 'Gamma', 'Delta'], #the identifier
    'Accuracy': [0.92, 0.85, 0.96, 0.78], # performance metric
    'Epochs': [50, 100, 75, 120], # traing duration
    'Type': ['CNN', 'RNN', 'Transformer', 'CNN'] # the architecture
}

df = pd.DataFrame(data, index=['M1', 'M2', 'M3', 'M4'])

# to extract the single column
acc_col=df['Accuracy']
print(type(acc_col))
print(acc_col)

# to extract a subset of columns as a 2D DataFrame, pass a list of column names(double brackets)
subset=df[['Model', 'Type']]
print(type(subset))
print(subset)

# row selection through boolean masking
mask=df['Accuracy']>=0.9
print(type(mask))
print(mask)

#pass the conditional statement directly inside the index brakets to filter out matching rows
high_acc=df[df['Accuracy']>=0.9]
print(type(high_acc))
print(high_acc)

#Label indexing via .loc
single_val=df.loc['M2','Accuracy']
print(f'selected value: {single_val}')

# multi-axis slicing with .loc
grid_loc=df.loc[['M1','M3'], ['Model', 'Epochs']]
print(grid_loc)

# position indexing via.iloc
val_iloc=df.iloc[1,2]
print(f"value at position [1,2]: {val_iloc}")

# range slicing with .iloc
grid_loc=df.iloc[0:2,0:3]
print(grid_loc)

# sorting value ascending and sorting values descending
#ascednding
sorted_acc=df.sort_values(by='Accuracy')
print(sorted_acc)
