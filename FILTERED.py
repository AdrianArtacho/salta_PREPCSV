"""
    The goal, of this script is to accommodate the column names spit by video2csv.py
    into the nomanclature that prepcsv.py wants: x0, y0, z0, x1, y1, z1... etc.
"""

import pandas as pd
import os

import gui_abstractions.gui_menu as gui_menu
input_path_options = ['input', '../data/csv']
where_to_look = gui_menu.main(input_path_options, 
                              "Where should we look for input files?", 
                              "Input path", 
                              default_option=0, 
                              font=('Arial Bold', 14))
print("where_to_look:", where_to_look, type(where_to_look))
# exit()

# if it is in a nested folder 'gui_abstractions/''
import gui_abstractions.gui_choosefile as gui_choosefile

params_title = "INPUT .csv files"
params_initbrowser = where_to_look
params_extensions = ".csv"
inputfile = gui_choosefile.main([params_title, params_initbrowser, params_extensions])
print("renaming csv column names of:", inputfile)

head, tail = os.path.split(inputfile)

index_of_dot = tail.index('.')
file_name_without_extension = tail[:index_of_dot]
extension_string = tail[index_of_dot:]
# print(file_name_without_extension, "|", extension_string)
hacked_filename = file_name_without_extension + "_renamedcols" + extension_string
print(hacked_filename)
# exit()

df = pd.read_csv(inputfile)
# print(df.head())
# print(df.columns)

column_names = []
x_counter = 0
y_counter = 0
z_counter = 0
column_names = df.columns
print(column_names)

for name in column_names:
    if name == "time":
        print("time!")
    elif name == "Unnamed: 0":
        print("Unnamed!")
        df.columns =df.columns.str.replace('Unnamed: 0', '')
    else:
        name_letter = name[0]
        start_name = 1
        end_name = name.find('_rescaled')
        # print(name.find('_rescaled'))
        number_string = name[start_name:end_name]
        print(name_letter+number_string)
        name_number = int(number_string)
        if name_letter == 'x':
            print("x_counter:", x_counter, "name_number:", name_number)
            if name_number > x_counter:
                # print("change xxx")
                df.columns = df.columns.str.replace(name, 'x'+str(x_counter))
            x_counter = x_counter + 1
        elif name_letter == 'y':
            print("y_counter:", y_counter, "name_number:", name_number)
            if name_number > y_counter:
                print("change YYY")
                df.columns = df.columns.str.replace(name, 'y'+str(y_counter))
            y_counter = y_counter + 1
        elif name_letter == 'z':
            print("z_counter:", z_counter, "name_number:", name_number)
            if name_number > z_counter:
                print("change zzz")
                df.columns = df.columns.str.replace(name, 'z'+str(z_counter))
            z_counter = z_counter + 1


df.columns =df.columns.str.replace('x1_rescaled', 'xZERO')


print(df.columns)
df.to_csv('input/'+hacked_filename, index=False)