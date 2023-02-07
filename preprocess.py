import pandas as pd
from sklearn.preprocessing import MinMaxScaler
import easygui
import os

browse_file = easygui.fileopenbox()
splitted_path = os.path.splitext(browse_file)
print(splitted_path[0])
name_string = os.path.basename(splitted_path[0])
ext_string = os.path.basename(splitted_path[1])
print("Name string:", name_string, ext_string) 
#print(os.path.splitext(browse_file))

#tsv_file='Damian_10000.tsv'  
#source_file='data/DamianSolo_filtered.csv'  
source_file=browse_file
scaleValues = True
transposeDf = True

# reading given tsv file
csv_table=pd.read_table(source_file, header=None,sep=',')

table_size = csv_table.size
print("The table size is", csv_table.size)


# find maximum value of each column without skipping NaN
print("maximum value:")
maxPerColumn = csv_table.max(skipna=False)
maxValue = maxPerColumn.max()
print(maxValue)
print(type(maxValue))

# find minimum value of each column without skipping NaN
print("minimum value:")
minPerColumn = csv_table.min(skipna=False)
minValue = minPerColumn.min()
print(minValue)
print(type(minValue))

if scaleValues:
	print("Scaling values...")
	scaler = MinMaxScaler(feature_range=[-100.0,100.0])
	prep_table = pd.DataFrame(scaler.fit_transform(csv_table), columns=csv_table.columns)
	#print(prep_table)
else:
	print("not scaling values!")
	prep_table = csv_table




print("Printing prep_table:")
#print(prep_table)

if transposeDf:
	# Transpose dataframe
	print("Transposed dataframe:")
	output_table=prep_table.T
	#print(output_table)
else:
	output_table=prep_table

# converting tsv file into csv
output_table.to_csv('damian_filtered_scalTran.csv',index=False)

# output
print("Successfully made csv file")
