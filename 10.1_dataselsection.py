#pandas handling: data selection and filtering
import pandas as pd
data = {
    'Model': ['Alpha', 'Beta', 'Gamma', 'Delta'], #the identifier
    'Accuracy': [0.92, 0.85, 0.96, 0.78], # performance metric
    'Epochs': [50, 100, 75, 120], # training duration _50 times /60 times
    'Type': ['CNN', 'RNN', 'Transformer', 'CNN'] # the architecture of neural network
}
df = pd.DataFrame(data, index=['M1', 'M2', 'M3', 'M4'])
print(df)

# column selection with single bracket
acc_col=df['Accuracy']
print(type(acc_col))
print(acc_col)

# selecting multiple columns with double bracket
subset=df[['Model', 'Accuracy']]
print(type(subset))
print(subset)

# Row selection through boolean masking
mask=df['Accuracy']>0.90
print(type(mask))
print(mask)

# apply Boolean filter
high_acc=df[df['Accuracy']>0.90]
print(type(high_acc))
print(high_acc)

#string matching condition
cnn_models=df[df['Type']=='CNN']
print(type(cnn_models))
print(cnn_models)

# compound filtering
filtered_and=df[(df['Type']=='CNN') & (df['Accuracy']>0.90)]
print(type(filtered_and))
print(filtered_and)

#compound filtering with or
filtered_or=df[(df['Type']=='CNN') | (df['Type']=='Transformer')]
print(type(filtered_or))
print(filtered_or)

#label indexing via loc
single_val=df.loc['M2','Accuracy']
print(type(single_val))
print(single_val)

# multi axis slicing
grid_loc=df.loc[['M1', 'M3'], ['Model','Epochs']]
print(type(grid_loc))
print(grid_loc)

#position indexing via .iloc
val_iloc=df.iloc[1,2]
print(f"value at position [1,2]: {val_iloc}")

# range slicing via .iloc
grid_iloc=df.iloc[0:2,0:3]
print(grid_iloc)

# sort the value by ascending
sorted_acc=df.sort_values(by='Accuracy')
print(sorted_acc)

# descending order
sorted_epochs=df.sort_values(by='Epochs', ascending=False)
print(sorted_epochs)
