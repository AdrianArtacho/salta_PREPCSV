""" prepcsv.py
	Main script.
	It takes .csv files from a number of different cature methods,
	and prepares them to be usable by the TMM segmentation algorithm.
"""


import os
import pandas as pd
from sklearn.preprocessing import MinMaxScaler
import gui.gui_browse_t as gui_choosefile
import sys
import gui_sort
import gui_trim
import pyt.paths.parse_path as parse_path
import pyt.paths.create_folder as create_folder
import gui.gui_enterstring_t as gui_enterstring
import pyt.paths.parse_path as parse_path
import INTERPOL



def main(**kwargs):
	# print("args:", kwargs)
	print("KWARGS---(prepcsv)",kwargs)

	##---------------------Defaults
	browsing = True
	browse_file = '/Users/artacho/Documents/pythonsandbox/SALTA/prepcsv/INPUT/output_benet.wav_st.csv'
	ask_trim = True
	valueTrim = 'noTrim'
	ask_scale = True
	scaleValues = True
	ask_round = True
	roundValues = True
	ask_trans = True
	valueTrans = True
	file_source = 'ask'
	sort_criterion = 'ask'
	pickedValues = 'ask'
	##----------------------------

	for key, value in kwargs.items():
		# print(key, value)
		if key == 'browse_file':
			# print('browse_file')
			browsing = False
			browse_file = value
		elif key == 'trim_file':
			# print('trim_file')
			ask_trim = False		# If the argument is passed, we don't need to ask
			if value:				# aka. 'trim_file=True'
				valueTrim = 'Trim'	# otherwise, default is 'noTrim'
			else:
				valueTrim = 'noTrim'
		elif key == 'scale_file':
			ask_scale = False		# If argument is passed, no need to ask
			scaleValues = value
		elif key == 'round_file':
			ask_round = False
			roundValues = value
		elif key == 'transpose_file':
			ask_trans = False		# No need to ask, if there is an argument
			valueTrans = value				# If the value passed is True
		elif key == 'file_source':	# i.e. MediaPipe, pyAudioAnalysis
			file_source = value
		elif key == 'sort_criterion':
			sort_criterion =  value
			print('Entropy')
		elif key == 'pickedValues':
			pickedValues = value
			# print("Only the first", value, "features will be considered, according to the sorting criterion.")
				
	valueTrans = True
			



	## DIALOG to choose source file
	if browsing:
		browse_file = gui_choosefile.main(["Choose source (.csv) file", "INPUT", ".csv"])
		# exit()

	else:	## DUMMY input
		# browse_file = '/Users/artacho/Documents/pythonsandbox/SALTA/prepcsv/input/benet.wav_st.csv'
		# browse_file = '/Users/artacho/Documents/pythonsandbox/SALTA/prepcsv/input/output_benet.wav_st.csv'
		# browse_file = '/Users/artacho/Documents/pythonsandbox/SALTA/prepcsv/input/Benet.csv'
		print("Automatically selected the following file", browse_file)

	print(browse_file)

	interpol_result = INTERPOL.main(browse_file)
	
	if interpol_result != None:
		
		browse_file = interpol_result

	print("path to file:", browse_file)
	# exit()
	name_string, ext_string = parse_path.main(browse_file, verbose=True)
	# exit()

	# splitted_path = os.path.splitext(browse_file)
	# print("Absolute path:", splitted_path[0])
	# name_string = os.path.basename(splitted_path[0])
	# ext_string = os.path.basename(splitted_path[1])
	# print("Filename, Extension:", name_string, ext_string) 

	# csv_table=pd.read_table(browse_file, header=None, sep=',', low_memory=False)
	# csv_table=pd.read_table(browse_file, header=None, sep=',')
	# csv_table=pd.read_table(browse_file, header=0, sep=',', skiprows=1)
	csv_table=pd.read_table(browse_file, header=0, sep=',')
	headers_list = csv_table.columns.values.tolist()

	print(csv_table.head())
	# exit()
	## DIALOG to choose features (joints) based on Entropy
	
	input_types = ["MediaPipe", 			#0
                   "pyAudioAnalysis", 		#1
                   "VICON.csv",				#2
                   "SOMI-1",				#3
				   "midistream",			#4
				   "lightinfo"]				#5

	#-----------------------
	print(name_string)

	str_parts = name_string.split('_')
	print(str_parts)

	# exit()
	new_folder_string = gui_enterstring.main("Set the defining string to use as the name of the subfolder in OUTPUT/", "Project string:", "New folder name", 
         font = ("Arial", 16), default_text=str_parts[0], 
         verbose=False)

	create_folder.main(new_folder_string, local_folder = 'OUTPUT')
	
	print("new_folder_string", new_folder_string)
	# exit()
	#-----------------------

	# sorting_args = {'input_file': browse_file, 'file_source': 'pyAudioAnalysis'} 
	valueSort = gui_sort.main(input_file=browse_file,
			   file_source=file_source,
			   sort_criterion=sort_criterion,
			   pickedValues=pickedValues,
			   input_types=input_types,
			   output_folder=new_folder_string)
	
	# exit()
	print(valueSort)
	# exit()
	# valueSort = gui_sort.main(sorting_args)
	if valueSort == None:
		valueSort = True	#default value if the dialog is closed prematurely
	print("Picked joints based on:", valueSort[0])
	pick_surname = str(valueSort[2])+str(len(valueSort[1]))
	
	print(pick_surname)
	# exit()
	# print("valueSort[0]",valueSort[0])
	picked_cols = valueSort[1]
	print("picked_cols", picked_cols)

	type_of_input = valueSort[3]                # MediaPipe, pyAudioAnalysis, etc...
	print("type_of_input", type_of_input)

	pickedValues = valueSort[4]
	# print("pickedValues!!", pickedValues)

	col_names = [] # columns to be kept in the dataframe
	if type_of_input == input_types[0]: ## 'Mediapipe' ## or type_of_input == 'VICON.csv':
		for i in picked_cols:
			col_names.append('x'+str(int(i)))
			col_names.append('y'+str(int(i)))
			col_names.append('z'+str(int(i)))
	elif type_of_input == input_types[1]:		#  'pyAudioAnalysis'
		for i in picked_cols:
			col_names.append(headers_list[i])
	elif type_of_input == input_types[2]:			# 'VICON.csv'
		print(input_types[2])
		
		### THIS DROPS THE FIRST 2 COLUMNS
		csv_table.drop(csv_table.columns[[0, 1]], axis=1, inplace=True)

		# Drop last column of dataframe using iloc[]
		csv_table = csv_table.iloc[: , :-1]
		
		# Drop first 2 rows
		csv_table = csv_table.iloc[2:,:]

        # Rename columns
		col_names = ['x0', 'y0', 'z0',
                    'x1', 'y1', 'z1',
                    'x2', 'y2', 'z2',
                    'x3', 'y3', 'z3',
                    'x4', 'y4', 'z4',
                    'x5', 'y5', 'z5',
                    'x6', 'y6', 'z6',
                    'x7', 'y7', 'z7',
                    'x8', 'y8', 'z8',
                    'x9', 'y9', 'z9',
                    'x10', 'y10', 'z10',
                    'x11', 'y11', 'z11',
                    'x12', 'y12', 'z12',
                    'x13', 'y13', 'z13',
                    'x14', 'y14', 'z14',
                    'x15', 'y15', 'z15',
                    'x16', 'y16', 'z16',
                    'x17', 'y17', 'z17',
                    'x18', 'y18', 'z18',
                    'x19', 'y19', 'z19',
                    'x20', 'y20', 'z20',
                    'x21', 'y21', 'z21']
		
		# Rename columns
		csv_table.columns = col_names
		
		# Asign float as dtype for the whole dataframe
		csv_table = csv_table.astype(float)
		print("Dtypes:", csv_table.dtypes)

		# Getting rid of NaN
		csv_table = csv_table.apply(pd.to_numeric, errors='coerce')
		csv_table = csv_table.dropna()
		
		# for i in picked_cols:
		# 	col_names.append(headers_list[i])

		print("col_names", col_names)

		#Display the first 10 rows
		show_droppings = csv_table.head(10)
		print("First 10 rows of the DataFrame:")
		print(show_droppings)
		# quit()

	elif type_of_input == input_types[3]:			# 'SOMI-1'
		print(input_types[3])
		for i in picked_cols:
			col_names.append(headers_list[i])
		# exit()
	elif type_of_input == input_types[4]:			# 'midistream'
		print(input_types[4])
		for i in picked_cols:
			col_names.append(headers_list[i])
	elif type_of_input == input_types[5]:
		print(input_types[5])
		for i in picked_cols:
			col_names.append(headers_list[i])


	print(col_names)
	# exit()
	# debugger = csv_table[csv_table.columns[cols]]
	csv_table = csv_table[col_names]
	# print(debugger.shape)
	# data_top = debugger.head()
	# print(data_top)

	show_droppings = csv_table.head(10)
	print("First 10 rows of the DataFrame:")
	print(show_droppings)
	# quit()

	## DEBUG: show state of the data
	# csv_table.to_csv('OUTPUT/'+name_string+'_picked.csv')

	# exit()
	## DIALOG to choose: trim sequence
	if ask_trim:
		
		framerate = 30
		valueTrim = gui_trim.main(framerate)
		if valueTrim == None:
			print("closed trim dialog")
			valueTrim = True	#default value if the dialog is closed prematurely

	print("valueTrim2",valueTrim)
	if valueTrim == 'noTrim':
		trim_surname = ''
	else:
		orig_len = len(csv_table.index)

		print("Trimming",valueTrim[0],"frames at the beginning of the sequence...")
		csv_table = csv_table.iloc[valueTrim[0]:]
		trim1_len = len(csv_table.index)
		print("(table went from",orig_len,"frames to", trim1_len, "frames)")

		print("Trimming",valueTrim[1],"frames at the end of the sequence...")
		csv_table = csv_table.iloc[:-(valueTrim[1]) , :]
		trim2_len = len(csv_table.index)
		print("(table went from",trim1_len,"frames to", trim2_len, "frames)")

		trim_surname = '(-'+str(valueTrim[2])+'s-'+str(valueTrim[3])+'s)'
		print(trim_surname)

	# exit()
	## DIALOG to choose: Transpose dataframe?
	if ask_trans:
		import gui_trans
		valueTrans = gui_trans.main('')
		if valueTrans == None:
			valueTrans = True	#default value if the dialog is closed prematurely
	print("Transpose dataframe (rows x cols):", valueTrans)

	# exit()
	# DIALOG to choose: Scale values?
	if ask_scale:
		import gui_scale
		scaleValues = gui_scale.main('')
		if scaleValues == None:
			scaleValues = True	#default value if the dialog is closed prematurely
	print("Scale values between -100.0 <> 100.0:", scaleValues)

	# exit()
	# DIALOG to choose: Round values?
	if ask_round:
		import gui_round
		roundValues = gui_round.main('')
		if roundValues == None:
			roundValues = False	#default value if the dialog is closed prematurely
	print("Round values to nearest integer:", roundValues)

	# exit()
	#Display the first 10 rows
	show_10droppings = csv_table.head(10)
	print("First 10 rows of the DataFrame:")
	print(show_10droppings)

	print("wewfwfqef")
	print(csv_table.head())
	# exit()

	# find maximum value of each column without skipping NaN
	# maxPerColumn = csv_table.max(skipna=False)
	maxPerColumn = csv_table.max(numeric_only=True, skipna=True)
	print("maxPerColumn", maxPerColumn)
	# maxPerColumn = csv_table.dropna().max(numeric_only=True)
	maxValue = maxPerColumn.max()
	print("The maximum value in the dataframe is:", maxValue)

	
	# find minimum value of each column without skipping NaN
	minPerColumn = csv_table.min(numeric_only=True, skipna=True)
	minValue = minPerColumn.min()
	print("The minimum value in the dataframe is:", minValue)

	print("head!")
	print(csv_table.head())
	# exit()
	# CSV_TABLE --> PREP_TABLE
	if scaleValues:
		print("Scaling values...")
		# quit()
		scaler = MinMaxScaler(feature_range=(-100.0,100.0))
		prep_table = pd.DataFrame(scaler.fit_transform(csv_table), columns=csv_table.columns)
		#print(prep_table)
		scale_surname = 's'
	else:
		print("not scaling values!")
		prep_table = csv_table
		scale_surname = ''


	#print("Printing prep_table:", prep_table)
	# exit()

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

	# print(name_string)

	# str_parts = name_string.split('_')
	# print(str_parts)

	# new_folder_string = gui_enterstring.main("text_explanation", "text_enter", "text_window", 
    #      font = ("Arial", 16), default_text=str_parts[0], 
    #      verbose=False)

	# create_folder.main(new_folder_string, local_folder = 'OUTPUT')
	# exit()

	# WRITING DATAFRAME ONTO FILE
	output_filename = name_string+trim_surname+pick_surname+'_'+trans_surname+scale_surname+round_surname+'.csv'
	output_table.to_csv('OUTPUT'+'/'+new_folder_string+'/'+output_filename,index=False)

	print("Printing output_table:", output_table)

	# output
	print("Successfully exported file as",output_filename)
	return (output_filename, pickedValues)



if __name__ == '__main__':
	main()