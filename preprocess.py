import pandas as pd
from sklearn.preprocessing import MinMaxScaler
import easygui
from easygui import *
import os


# DIALOG to choose source file
browse_file = easygui.fileopenbox()
splitted_path = os.path.splitext(browse_file)
print("Absolute path:", splitted_path[0])
name_string = os.path.basename(splitted_path[0])
ext_string = os.path.basename(splitted_path[1])
print("Filename, Extension:", name_string, ext_string) 

# csv_table=pd.read_table(browse_file, header=None, sep=',', low_memory=False)
# csv_table=pd.read_table(browse_file, header=None, sep=',')
csv_table=pd.read_table(browse_file, header=0, sep=',', skiprows=1)


## DIALOG to choose: trim sequence
import gui_trim
framerate = 30
valueTrim = gui_trim.main(framerate)
if valueTrim == None:
	valueTrim = True	#default value if the dialog is closed prematurely
# print("Trim values at the beginning and end of sequence:", valueTrim)
# framerate = 30
# trim_frame_beg = int(valueTrim[0])*framerate

orig_size = csv_table.size
print("Trimming",valueTrim[0],"frames at the beginning of the sequence...")
csv_table = csv_table.iloc[valueTrim[0]:]
print("(table size went from",orig_size,"frames to", csv_table.size, "frames)")

previous_size = csv_table.size
print("Trimming",valueTrim[1],"frames at the end of the sequence...")
negative_index = valueTrim[1]
# print(negative_index)
csv_table = csv_table.iloc[:-(negative_index) , :]
# Using drop() function to delete last row
# csv_table.drop(index=csv_table.index[-1],axis=0,inplace=True)
# print(df)

print("(table size went from",previous_size,"frames to", csv_table.size, "frames)")


## DIALOG to choose: Transpose dataframe?
import gui_trans
valueTrans = gui_trans.main('')
if valueTrans == None:
	valueTrans = True	#default value if the dialog is closed prematurely
print("Transpose dataframe (rwos x cols):", valueTrans)

# DIALOG to choose: Scale values?
import gui_scale
scaleValues = gui_scale.main('')
if scaleValues == None:
	scaleValues = True	#default value if the dialog is closed prematurely
print("Scale values between -100.0 <> 100.0:", scaleValues)

# DIALOG to choose: Round values?
import gui_round
roundValues = gui_round.main('')
if roundValues == None:
	roundValues = False	#default value if the dialog is closed prematurely
print("Round values to neares integer:", roundValues)

# find maximum value of each column without skipping NaN
# maxPerColumn = csv_table.max(skipna=False)
maxPerColumn = csv_table.max(numeric_only=True)
maxValue = maxPerColumn.max()
print("The maximum value in the dataframe is:", maxValue)

# find minimum value of each column without skipping NaN
minPerColumn = csv_table.min(skipna=False)
minValue = minPerColumn.min()
print("The minimum value in the dataframe is:", minValue)

# CSV_TABLE --> PREP_TABLE
if scaleValues:
	print("Scaling values...")
	scaler = MinMaxScaler(feature_range=(-100.0,100.0))
	prep_table = pd.DataFrame(scaler.fit_transform(csv_table), columns=csv_table.columns)
	#print(prep_table)
	scale_surname = 's'
else:
	print("not scaling values!")
	prep_table = csv_table
	scale_surname = ''

#print("Printing prep_table:", prep_table)


# PREP_TABLE --> TRANSP_TABLE
if valueTrans:
	# Transpose dataframe
	print("Transposed dataframe:")
	transp_table=prep_table.T
	#print(output_table)
	trans_surname = 't'
else:
	transp_table=prep_table
	trans_surname = ''

# TRANSP_TABLE --> OUTPUT_TABLE
if roundValues:
	print("Rounding dataframe...")
	rounded_table=transp_table.round(0) #???
	output_table = rounded_table.astype('int')
	#print(output_table)
	round_surname = 'r'
else:
	output_table=transp_table
	round_surname = ''

#output_table = transp_table

# WRITING DATAFRAME ONTO FILE
output_filename = name_string+'_'+trans_surname+scale_surname+round_surname+'.csv'
output_table.to_csv('output/'+output_filename,index=False)

print("Printing output_table:", output_table)

# output
print("Successfully exported file as",output_filename)

