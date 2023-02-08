import pandas as pd
from sklearn.preprocessing import MinMaxScaler
import easygui
from easygui import *
import os



# DIALOG to choose: Transpose dataframe
import gui_trans
valueTrans = gui_trans.main('')
if valueTrans == None:
	valueTrans = True	#default value if the dialog is closed prematurely
print("Transpose dataframe:", valueTrans)

# DIALOG to choose: Scale values
import gui_scale
scaleValues = gui_scale.main('')
if scaleValues == None:
	scaleValues = True	#default value if the dialog is closed prematurely
print("Scale values:", scaleValues)

# DIALOG to choose source file
browse_file = easygui.fileopenbox()
splitted_path = os.path.splitext(browse_file)
print("Absolute path:", splitted_path[0])
name_string = os.path.basename(splitted_path[0])
ext_string = os.path.basename(splitted_path[1])
print("Filename, Extension:", name_string, ext_string) 
#print(os.path.splitext(browse_file))



# scaleValues = True	#default
# buttons_trans = ["Transpose dataframe", "Do NOT transpose"]
# output = easygui.boolbox("Would you like to transpose ROWS x COLS?", "Transpose")
# if output == 1:
# 	scaleValues = True
# elif output == 0:
# 	scaleValues = False
# print("scaleValues is =", scaleValues)
# print("output", output)

#tsv_file='Damian_10000.tsv'  
#source_file='data/DamianSolo_filtered.csv'  
source_file=browse_file


# reading given tsv file
csv_table=pd.read_table(source_file, header=None,sep=',')

table_size = csv_table.size
print("The table size is", csv_table.size)


# find maximum value of each column without skipping NaN
maxPerColumn = csv_table.max(skipna=False)
maxValue = maxPerColumn.max()
print("The maximum value in the dataframe is:", maxValue)
# print(type(maxValue))

# find minimum value of each column without skipping NaN
minPerColumn = csv_table.min(skipna=False)
minValue = minPerColumn.min()
print("The minimum value in the dataframe is:", minValue)
# print(type(minValue))

if scaleValues:
	print("Scaling values...")
	scaler = MinMaxScaler(feature_range=[-100.0,100.0])
	prep_table = pd.DataFrame(scaler.fit_transform(csv_table), columns=csv_table.columns)
	#print(prep_table)
	scale_surname = 's'
else:
	print("not scaling values!")
	prep_table = csv_table
	scale_surname = ''


print("Printing prep_table:", prep_table)

if valueTrans:
	# Transpose dataframe
	print("Transposed dataframe:")
	output_table=prep_table.T
	#print(output_table)
	trans_surname = 't'
else:
	output_table=prep_table
	trans_surname = ''

# converting tsv file into csv
output_filename = name_string+'_'+trans_surname+scale_surname+'.csv'
output_table.to_csv('output/'+output_filename,index=False)

# output
print("Successfully made",output_filename, "file")
