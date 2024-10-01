""" gui_sort.py 
    Sorts the features (containing sometimes several timeseries, as in 3D coordinates)
    according to the selected criteria. 
"""

import numpy as np
from numpy import diff
from math import e
import pandas as pd
import sys
# from easygui import *
import os
import statistics as stats
from sklearn.utils import shuffle
from random import seed
from random import random
import parse_imu
import gui.gui_button_t as gui_button
import gui.gui_enterstring_t as gui_enterstring

def pandas_entropy(column, base=None):
    """Measures the Entropy of a whole dataseries 
        (a column in a dataframe in our case)
    """
    vc = pd.Series(column).value_counts(normalize=True, sort=False)
    base = e if base is None else base
    return -(vc * np.log(vc)/np.log(base)).sum()

def main(**kwargs):
    ##--------- Default vlaues
    askgui_type_of_input = True
    askgui_sort_criterion = True
    askgui_pickedValues = True
    output_folder= "newly_created"

    print("output_folder", output_folder)
    # exit()
    ##-----------------------
    print("KWARGS---(gui_sort)",kwargs)
    for key, value in kwargs.items():
        print(key, value)
        if key == 'input_file':
            input_file = value
        elif key == 'file_source':
            if value == 'ask':
                askgui_type_of_input = True
            else:
                askgui_type_of_input = False    ## No need to ask anymore
                type_of_input = value
        elif key == 'sort_criterion':
            if value == 'ask':
                askgui_sort_criterion = True
            else:
                askgui_sort_criterion =  False  ## No need to ask anymore
                sort_output = value
        elif key == 'pickedValues':
            if value == 'ask':
                askgui_pickedValues = True
            else:
                askgui_pickedValues = False
                pickedValues = value
        elif key == 'input_types':
            input_types = value
        elif key == 'output_folder':
            output_folder = value

    # input_types = ["MediaPipe", "pyAudioAnalysis", "VICON.csv", "SOMI-1"]
    
    if askgui_type_of_input:
        title = "Input type"
        dialog_text = "What is the source of the input data?"
        # type_of_input = choicebox(dialog_text, title, input_types)
        default_option = 0  # Index of the default option
        type_of_input = gui_button.main(input_types, 
                                        default_option=default_option,
                                        title=title)
    
    print("type_of_input", type_of_input)

    ## Populate list with elements from the 'list-joints.txt'file.
    joint_names = []
    if type_of_input == input_types[0]:
     
        with open(r'list-joints.txt', 'r') as fp:
            for line in fp:
                # remove linebreak (last character) from a current name, in each line
                x = line[:-1]
                joint_names.append(x)
    elif type_of_input == input_types[1]:

        with open(r'list-audiofeatures.txt', 'r') as fp:
            for line in fp:
                # remove linebreak (last character) from a current name, in each line
                x = line[:-1]
                joint_names.append(x)

    elif type_of_input == input_types[2]:

        with open(r'list-vicon.txt', 'r') as fp:
            for line in fp:
                # remove linebreak (last character) from a current name, in each line
                x = line[:-1]
                joint_names.append(x)
    
    elif type_of_input == input_types[3]:   ## IMUparse

        with open(r'list-SOMI.txt', 'r') as fp:
            for line in fp:
                # remove linebreak (last character) from a current name, in each line
                x = line[:-1]
                joint_names.append(x)

        ## Perform some formatting on the original file...
        input_file = parse_imu.main(input_file)
        print("ne input file:", input_file)

    elif type_of_input == input_types[4]:   # midistream, CTRLstream...

        with open(r'list-midistream.txt', 'r') as fp:
            for line in fp:
                # remove linebreak (last character) from a current name, in each line
                x = line[:-1]
                joint_names.append(x)
    
    elif type_of_input == input_types[5]:   # Light...

        with open(r'list-lightinfo.txt', 'r') as fp:
            for line in fp:
                # remove linebreak (last character) from a current name, in each line
                x = line[:-1]
                joint_names.append(x)

    # CHOOSE HOW TO PICK THE FEATURES
    sort_choices = ["leave it Unsorted", 
                    "Sort by Entropy", 
                    "Sort by standard Deviation", 
                    "Sort by Smoothness", 
                    "Random"]

    if askgui_sort_criterion:
        dialog_text="Choose how to sort the features"
        title="Sort Features"
        # sort_output = choicebox(dialog_text, title, sort_choices)
        default_option = 3  # Index of the default option
        sort_output = gui_button.main(sort_choices, 
                                      default_option=default_option,
                                      dialog_text=dialog_text,
                                      title=title)
        
        
    # print("sort_output: ",sort_output)
    defining_word = (sort_output.split())[-1] ## e.g. 'Entropy'
    print("defining_word",defining_word)
    defining_char = defining_word[0]
    print("defining_char", defining_char)

    ## Create RESULTS dataframe
    results = pd.DataFrame()

    if type_of_input == input_types[0]: 
        print("Mediapipe INPUT")

        csv_table=pd.read_table(input_file, header=0, sep=',')

        total_shape = csv_table.shape
        print(total_shape[1])
        grouping = 3
        total_features = int(total_shape[1]/grouping)
        print("total_features:", total_features)

        ## Statistical analysis on every joint
        tmp = []        # initialize list
        joint_id = 0
        while (joint_id < total_features):
            x_coor = csv_table['x'+str(joint_id)]
            y_coor = csv_table['y'+str(joint_id)]
            z_coor = csv_table['z'+str(joint_id)]

            if sort_output == sort_choices[0]: ## Unsorted
                # effectively leaves the same order it had before
                stats_x = total_features-joint_id
                stats_y = total_features-joint_id
                stats_z = total_features-joint_id
            
            elif sort_output == sort_choices[1]: ## Entropy
                # stats_x = pandas_entropy(csv_table['x'+str(joint_id)])
                stats_x = pandas_entropy(x_coor)
                stats_y = pandas_entropy(y_coor)
                stats_z = pandas_entropy(z_coor)
                # stats = pandas_entropy(np.sqrt(x_coor^2+y_coor^2+z_coor^2)) ### HERE!

            elif sort_output == sort_choices[2]: # or sort_output == sort_choices[4]: ## Slope
                dx = 0.5
                stats_x = sum(diff(x_coor)/dx)
                stats_y = sum(diff(y_coor)/dx)
                stats_z = sum(diff(z_coor)/dx)

            elif sort_output == sort_choices[3]:
                diff_values_x = diff(x_coor)
                # stats_x = stats.stdev(diff_values_x.tolist())/abs(stats.mean(diff_values_x.tolist()))
                stats_x = np.std(diff_values_x) / abs(np.mean(diff_values_x))
                diff_values_y = diff(y_coor)
                # stats_y = stats.stdev(diff(y_coor))/abs(stats.mean(diff(y_coor)))
                stats_y = np.std(diff_values_y) / abs(np.mean(diff_values_y))
                diff_values_z = diff(z_coor)
                # stats_z = stats.stdev(diff(z_coor))/abs(stats.mean(diff(z_coor)))
                stats_z = np.std(diff_values_z) / abs(np.mean(diff_values_z))
            
            elif sort_output == sort_choices[4]: ## Random
                dx = 0.5
                stats_x = random()
                stats_y = random()
                stats_z = random()

            # stats_combined = stats_x + stats_y + stats_z ##TODO euclidean?? 
            stats_combined = np.sqrt(stats_x**2 + stats_y**2 + stats_z**2) 
            # stats = pandas_entropy(np.sqrt(x_coor^2+y_coor^2+z_coor^2)) ### HERE!
            joint = joint_names[joint_id]

            #new_row = {'x':stats_x, 'y':stats_y, 'z':stats_z, 'COMBI':stats_combined, 'id':int(joint_id), 'JOINT':joint}
            tmp.append({'x':stats_x, 'y':stats_y, 'z':stats_z, 
                        'COMBI':stats_combined, 
                        'id':int(joint_id), 
                        'JOINT':joint, 
                        'JOINT+COMBI':str(joint)+' '+str(stats_combined)})
            #results = results.append(new_row, ignore_index=True)

            joint_id = joint_id + 1

        results = pd.concat([results, pd.DataFrame(tmp)], axis=0, ignore_index=True)      # concatenate after loop
        print(results)
        sorted_results = results.sort_values('COMBI', ascending=False)
        print("Results:")
        print(sorted_results) 

        col_list = sorted_results["id"].values.tolist()
        sorted_features = sorted_results["JOINT"].values.tolist()
        sorted_features_withvalues = sorted_results["JOINT+COMBI"].values.tolist()

    elif type_of_input == input_types[1]: 
        # print("pyAudioAnalysis INPUT")

        csv_table=pd.read_table(input_file, header=0, sep=',')
        print(csv_table.head())
        # exit()

        total_shape = csv_table.shape
        total_features = total_shape[1] - 2     # Exclude the index column at the beginning, and the 'time' column in the end
        total_frames = total_shape[0]
        print("Total audio features are", total_features)
        print("Total number of frames is", total_frames)
        grouping = 1    ## This will be written into the .TXT file                
        # total_features = int(total_shape[1]/grouping)
        # print("total_features:", total_features)
        indep_features = round(total_features/2)
        print("indep_features", indep_features)

        csv_table.head(3)
        # print(csv_table.iloc[0])
        print("---------------")
        print(csv_table.iloc[:1])
        
        headers_list = csv_table.columns.values.tolist()

        print("len of headers list", len(headers_list))

        ## Statistical analysis on every audio feature
        feature_id = 1  # where to start
        print("while", feature_id, "is < than", total_features)
        # exit()

        print("number of AUDIO FEATURES", total_features)
        print(total_features)
        # exit()
        print("SORT _ OUTPUT !!", sort_output)
        tmp = []        # initialize list
        print("total_features:", total_features)
        # exit()
        while (feature_id < total_features):
            # print(feature_id, headers_list[feature_id])

            feature_col = csv_table[headers_list[feature_id]]
            if sort_output == sort_choices[0]: ## !!! COPIED FROM sort_choices[2] ## Leave unsorted
                dx = 0.5
                stats_v = sum(diff(feature_col)/dx)

            elif sort_output == sort_choices[1]: ## Entropy
                stats_v = pandas_entropy(feature_col)

            elif sort_output == sort_choices[2]: ## Slope, Standard deviation
                dx = 0.5
                stats_v = sum(diff(feature_col)/dx)

            elif sort_output == sort_choices[3]: ## Sort by Smoothness
                stats_v = stats.stdev(diff(feature_col))/abs(stats.mean(diff(feature_col)))

            elif sort_output == sort_choices[4]: ## Random
                stats_v = random()

            # print(feature_id, headers_list[feature_id], stats_v, joint_names[feature_id])
            print(feature_id, headers_list[feature_id], stats_v)

            print("feature_id:", feature_id)
            print("len joint_names:", len(joint_names))

            stats_combined = stats_v
            joint = joint_names[feature_id]

            print("joint:", joint, type(joint))
            print("stats_combined:", stats_combined, type(stats_combined))

            # new_row = {'COMBI':stats_combined, 'id':int(feature_id), 'JOINT':joint}
            tmp.append({'COMBI':stats_combined, 
                        'id':int(feature_id), 
                        'JOINT':joint,
                        'JOINT+COMBI':joint+' '+str(stats_combined)})
            # results = results.append(new_row, ignore_index=True)

            feature_id = feature_id + 1
            
        results = pd.concat([results, pd.DataFrame(tmp)], axis=0, ignore_index=True)      # concatenate after loop
        
        # print(joint_names)
        # print(len(joint_names))
        # exit()

        if sort_output == sort_choices[4]: ## Random
            print("random!")
            sorted_results = shuffle(results)
        else:
            sorted_results = results.sort_values('COMBI', ascending=False)
        
        print(sorted_results)

        col_list = sorted_results["id"].values.tolist()
        sorted_features = sorted_results["JOINT"].values.tolist()
        sorted_features_withvalues = sorted_results["JOINT+COMBI"].values.tolist()

        # exit()
    elif type_of_input == input_types[2]: ## VICON raw
        print("Input: VICON (raw) .csv")

        
        csv_table=pd.read_table(input_file, header=0, sep=',')
        ### THIS DROPS THE FIRST 2 COLUMNS
        csv_table.drop(csv_table.columns[[0, 1]], axis=1, inplace=True)

        # Drop last column of dataframe using iloc[]
        csv_table = csv_table.iloc[: , :-1]

        # Drop first 2 rows
        csv_table = csv_table.iloc[2:,:]

        # Rename columns
        csv_table.columns = ['x0', 'y0', 'z0',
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
                             'x21', 'y21', 'z21',]

        # Asign float as dtype for the whole dataframe
        csv_table = csv_table.astype(float)
        print("Dtypes:", csv_table.dtypes)

        # Getting rid of NaN
        csv_table = csv_table.apply(pd.to_numeric, errors='coerce')
        csv_table = csv_table.dropna()

        #Display the first 10 rows
        show_droppings = csv_table.head(10)
        print("First 10 rows of the DataFrame:")
        print(show_droppings)
        # quit()



        total_shape = csv_table.shape
        print("total_shape", total_shape[1])
        grouping = 3
        total_features = int(total_shape[1]/grouping)
        print("total_features:", total_features)
        # quit()



        ## Statistical analysis on every joint
        tmp = []        # initialize list
        joint_id = 0
        while (joint_id < total_features):
            x_coor = csv_table['x'+str(joint_id)]
            y_coor = csv_table['y'+str(joint_id)]
            z_coor = csv_table['z'+str(joint_id)]

            if sort_output == sort_choices[0]: ## Unsorted
                # effectively leaves the same order it had before
                stats_x = total_features-joint_id
                stats_y = total_features-joint_id
                stats_z = total_features-joint_id
            
            elif sort_output == sort_choices[1]: ## Entropy
                # stats_x = pandas_entropy(csv_table['x'+str(joint_id)])
                stats_x = pandas_entropy(x_coor)
                stats_y = pandas_entropy(y_coor)
                stats_z = pandas_entropy(z_coor)
                # stats = pandas_entropy(np.sqrt(x_coor^2+y_coor^2+z_coor^2)) ### HERE!

            elif sort_output == sort_choices[2]: # or sort_output == sort_choices[4]: ## Slope
                dx = 0.5
                stats_x = sum(diff(x_coor)/dx)
                stats_y = sum(diff(y_coor)/dx)
                stats_z = sum(diff(z_coor)/dx)

            elif sort_output == sort_choices[3]:
                stats_x = stats.stdev(diff(x_coor))/abs(stats.mean(diff(x_coor)))
                stats_y = stats.stdev(diff(y_coor))/abs(stats.mean(diff(y_coor)))
                stats_z = stats.stdev(diff(z_coor))/abs(stats.mean(diff(z_coor)))
            
            elif sort_output == sort_choices[4]: ## Random
                dx = 0.5
                stats_x = random()
                stats_y = random()
                stats_z = random()

            # stats_combined = stats_x + stats_y + stats_z
            stats_combined = np.sqrt(stats_x**2 + stats_y**2 + stats_z**2)
            joint = joint_names[joint_id]

            #new_row = {'x':stats_x, 'y':stats_y, 'z':stats_z, 'COMBI':stats_combined, 'id':int(joint_id), 'JOINT':joint}
            tmp.append({'x':stats_x, 'y':stats_y, 'z':stats_z, 
                        'COMBI':stats_combined, 
                        'id':int(joint_id), 
                        'JOINT':joint,
                        'JOINT+COMBI':str(joint)+' '+str(stats_combined)})
            #results = results.append(new_row, ignore_index=True)

            joint_id = joint_id + 1

        results = pd.concat([results, pd.DataFrame(tmp)], axis=0, ignore_index=True)      # concatenate after loop
        print(results)
        sorted_results = results.sort_values('COMBI', ascending=False)
        print("Results:")
        print(sorted_results) 

        col_list = sorted_results["id"].values.tolist()
        sorted_features = sorted_results["JOINT"].values.tolist()
        sorted_features_withvalues = sorted_results["JOINT+COMBI"].values.tolist()

    elif type_of_input == input_types[3]: 
        print("IMUextract from SOMI INPUT")
        # exit()

        csv_table=pd.read_table(input_file, header=0, sep=',')
        print(csv_table.head())
        # exit()

        total_shape = csv_table.shape
        total_features = total_shape[1] - 2     # Exclude the index column at the beginning, and the 'time' column in the end
        total_frames = total_shape[0]
        print("Total IMU features are", total_features)
        print("Total number of frames is", total_frames)
        grouping = 1    ## This will be written into the .TXT file                
        # total_features = int(total_shape[1]/grouping)
        # print("total_features:", total_features)
        indep_features = round(total_features/1)
        print("indep_features", indep_features)
        # exit()

        csv_table.head(3)
        # print(csv_table.iloc[0])
        print("---------------")
        print(csv_table.iloc[:1])
        
        headers_list = csv_table.columns.values.tolist()

        print("len of headers list", len(headers_list))
        # exit()

        ## Statistical analysis on every IMU feature
        feature_id = 1  # where to start
        print("while", feature_id, "is < than", total_features)
        # exit()

        print("number of IMU FEATURES", total_features)
        print(total_features)
        # exit()
        print("SORT _ OUTPUT !!", sort_output)
        tmp = []        # initialize list
        print("total_features:", total_features)
        # exit()
        while (feature_id < total_features):
            # print(feature_id, headers_list[feature_id])

            feature_col = csv_table[headers_list[feature_id]]
            if sort_output == sort_choices[0]: ## !!! COPIED FROM sort_choices[2] ## Leave unsorted
                dx = 0.5
                stats_v = sum(diff(feature_col)/dx)

            elif sort_output == sort_choices[1]: ## Entropy
                stats_v = pandas_entropy(feature_col)

            elif sort_output == sort_choices[2]: ## Slope, Standard deviation
                dx = 0.5
                stats_v = sum(diff(feature_col)/dx)

            elif sort_output == sort_choices[3]: ## Sort by Smoothness
                stats_v = stats.stdev(diff(feature_col))/abs(stats.mean(diff(feature_col)))

            elif sort_output == sort_choices[4]: ## Random
                stats_v = random()

            # print(feature_id, headers_list[feature_id], stats_v, joint_names[feature_id])
            print(feature_id, headers_list[feature_id], stats_v)

            print("feature_id:", feature_id)
            print("len joint_names:", len(joint_names))
            # exit()
            stats_combined = stats_v
            joint = joint_names[feature_id]

            print("joint:", joint, type(joint))
            print("stats_combined:", stats_combined, type(stats_combined))

            # new_row = {'COMBI':stats_combined, 'id':int(feature_id), 'JOINT':joint}
            tmp.append({'COMBI':stats_combined, 
                        'id':int(feature_id), 
                        'JOINT':joint,
                        'JOINT+COMBI':joint+' '+str(stats_combined)})
            # results = results.append(new_row, ignore_index=True)

            feature_id = feature_id + 1
        
        # exit()
        results = pd.concat([results, pd.DataFrame(tmp)], axis=0, ignore_index=True)      # concatenate after loop
        
        print(results.head())

        # print(joint_names)
        # print(len(joint_names))
        # exit()

        if sort_output == sort_choices[4]: ## Random
            print("random!")
            sorted_results = shuffle(results)
        else:
            sorted_results = results.sort_values('COMBI', ascending=False)
        
        print(sorted_results.head())
        # exit()

        col_list = sorted_results["id"].values.tolist()
        sorted_features = sorted_results["JOINT"].values.tolist()
        sorted_features_withvalues = sorted_results["JOINT+COMBI"].values.tolist()

    elif type_of_input == input_types[4]: 
        print("midistream from CTRLstream")
        # exit()

        csv_table=pd.read_table(input_file, header=0, sep=',')
        print(csv_table.head())
        # exit()

        total_shape = csv_table.shape
        total_features = total_shape[1] - 2     # Exclude the index column at the beginning, and the 'time' column in the end
        total_frames = total_shape[0]
        print("Total IMU features are", total_features)
        print("Total number of frames is", total_frames)
        grouping = 1    ## This will be written into the .TXT file                
        # total_features = int(total_shape[1]/grouping)
        # print("total_features:", total_features)
        indep_features = round(total_features/1)
        print("indep_features", indep_features)
        # exit()

        csv_table.head(3)
        # print(csv_table.iloc[0])
        print("---------------")
        print(csv_table.iloc[:1])
        
        headers_list = csv_table.columns.values.tolist()

        print("len of headers list", len(headers_list))
        # exit()

        ## Statistical analysis on every IMU feature
        feature_id = 1  # where to start
        print("while", feature_id, "is < than", total_features)
        # exit()

        print("number of IMU FEATURES", total_features)
        print(total_features)
        # exit()
        print("SORT _ OUTPUT !!", sort_output)
        tmp = []        # initialize list
        print("total_features:", total_features)
        # exit()
        while (feature_id < total_features):
            # print(feature_id, headers_list[feature_id])

            feature_col = csv_table[headers_list[feature_id]]
            if sort_output == sort_choices[0]: ## !!! COPIED FROM sort_choices[2] ## Leave unsorted
                dx = 0.5
                stats_v = sum(diff(feature_col)/dx)

            elif sort_output == sort_choices[1]: ## Entropy
                stats_v = pandas_entropy(feature_col)

            elif sort_output == sort_choices[2]: ## Slope, Standard deviation
                dx = 0.5
                stats_v = sum(diff(feature_col)/dx)

            elif sort_output == sort_choices[3]: ## Sort by Smoothness
                stats_v = stats.stdev(diff(feature_col))/abs(stats.mean(diff(feature_col)))

            elif sort_output == sort_choices[4]: ## Random
                stats_v = random()

            # print(feature_id, headers_list[feature_id], stats_v, joint_names[feature_id])
            print(feature_id, headers_list[feature_id], stats_v)

            print("feature_id:", feature_id)
            print("len joint_names:", len(joint_names))
            # exit()
            stats_combined = stats_v
            joint = joint_names[feature_id]

            print("joint:", joint, type(joint))
            print("stats_combined:", stats_combined, type(stats_combined))

            # new_row = {'COMBI':stats_combined, 'id':int(feature_id), 'JOINT':joint}
            tmp.append({'COMBI':stats_combined, 
                        'id':int(feature_id), 
                        'JOINT':joint,
                        'JOINT+COMBI':joint+' '+str(stats_combined)})
            # results = results.append(new_row, ignore_index=True)

            feature_id = feature_id + 1
        
        # exit()
        results = pd.concat([results, pd.DataFrame(tmp)], axis=0, ignore_index=True)      # concatenate after loop
        
        print(results.head())

        # print(joint_names)
        # print(len(joint_names))
        # exit()

        if sort_output == sort_choices[4]: ## Random
            print("random!")
            sorted_results = shuffle(results)
        else:
            sorted_results = results.sort_values('COMBI', ascending=False)
        
        print(sorted_results.head())
        # exit()

        col_list = sorted_results["id"].values.tolist()
        sorted_features = sorted_results["JOINT"].values.tolist()
        sorted_features_withvalues = sorted_results["JOINT+COMBI"].values.tolist()

    # print("BACK to main thread...")

    elif type_of_input == input_types[5]: # LIGHT
        print("Light features")
        # exit()

        csv_table=pd.read_table(input_file, header=0, sep=',')
        print(csv_table.head())
        # exit()

        total_shape = csv_table.shape
        total_features = total_shape[1] - 2     # Exclude the index column at the beginning, and the 'time' column in the end
        total_frames = total_shape[0]
        print("Total LIGHT features are", total_features)
        print("Total number of frames is", total_frames)
        grouping = 1    ## This will be written into the .TXT file                
        # total_features = int(total_shape[1]/grouping)
        # print("total_features:", total_features)
        indep_features = round(total_features/1)
        print("indep_features", indep_features)
        # exit()

        csv_table.head(3)
        # print(csv_table.iloc[0])
        print("---------------")
        print(csv_table.iloc[:1])
        
        headers_list = csv_table.columns.values.tolist()

        print("len of headers list", len(headers_list))
        # exit()

        ## Statistical analysis on every LIGHT feature
        feature_id = 1  # where to start
        print("while", feature_id, "is < than", total_features)
        # exit()

        print("number of LIGHT FEATURES", total_features)
        print(total_features)
        # exit()
        print("SORT _ OUTPUT !!", sort_output)
        tmp = []        # initialize list
        print("total_features:", total_features)
        exit()
        while (feature_id < total_features):
            # print(feature_id, headers_list[feature_id])

            feature_col = csv_table[headers_list[feature_id]]
            if sort_output == sort_choices[0]: ## !!! COPIED FROM sort_choices[2] ## Leave unsorted
                dx = 0.5
                stats_v = sum(diff(feature_col)/dx)

            elif sort_output == sort_choices[1]: ## Entropy
                stats_v = pandas_entropy(feature_col)

            elif sort_output == sort_choices[2]: ## Slope, Standard deviation
                dx = 0.5
                stats_v = sum(diff(feature_col)/dx)

            elif sort_output == sort_choices[3]: ## Sort by Smoothness
                stats_v = stats.stdev(diff(feature_col))/abs(stats.mean(diff(feature_col)))

            elif sort_output == sort_choices[4]: ## Random
                stats_v = random()

            # print(feature_id, headers_list[feature_id], stats_v, joint_names[feature_id])
            print(feature_id, headers_list[feature_id], stats_v)

            print("feature_id:", feature_id)
            print("len light_names:", len(joint_names))
            # exit()
            stats_combined = stats_v
            joint = joint_names[feature_id]

            print("feature:", joint, type(joint))
            print("stats_combined:", stats_combined, type(stats_combined))

            # new_row = {'COMBI':stats_combined, 'id':int(feature_id), 'JOINT':joint}
            tmp.append({'COMBI':stats_combined, 
                        'id':int(feature_id), 
                        'JOINT':joint,
                        'JOINT+COMBI':joint+' '+str(stats_combined)})
            # results = results.append(new_row, ignore_index=True)

            feature_id = feature_id + 1
        
        # exit()
        results = pd.concat([results, pd.DataFrame(tmp)], axis=0, ignore_index=True)      # concatenate after loop
        
        print(results.head())

        # print(joint_names)
        # print(len(joint_names))
        # exit()

        if sort_output == sort_choices[4]: ## Random
            print("random!")
            sorted_results = shuffle(results)
        else:
            sorted_results = results.sort_values('COMBI', ascending=False)
        
        print(sorted_results.head())
        # exit()

        col_list = sorted_results["id"].values.tolist()
        sorted_features = sorted_results["JOINT"].values.tolist()
        sorted_features_withvalues = sorted_results["JOINT+COMBI"].values.tolist()

    if askgui_pickedValues:
        title = "Pick features"
        text = ("The most expressive features are"+str(sorted_features)
                +". Pick the number of features (sorted by expressiveness) you want to include in the data:")
        # pickedValues = enterbox(text, title, total_features)
        pickedValues = gui_enterstring.main(text, "text_enter", title,
                                            default_text=str(len(sorted_features)))

    # exit()

    if pickedValues == 'all':
        pickedValues = total_features
    print("The number of picked features is", pickedValues)
    
    print("output_folder", output_folder)
    # exit()

    ## Write joint order as .TXT
    filename_orig = input_file.split(os.sep)[-1]
    filename_noext = os.path.splitext(filename_orig)
    # filename_sortOption = defining_word
    filename_sortOption = defining_char
    filename_write = 'output/'+output_folder+'/'+filename_noext[0]+filename_sortOption+str(pickedValues)+'.txt'
    print("filename", filename_write) # e.g. Benet.csv
    # exit()

    file = open(filename_write,'w')
    file.writelines(line + '\n' for line in sorted_features_withvalues)
    file.writelines('>source '+type_of_input + '\n')
    file.writelines('>sort '+defining_word + '\n')
    file.writelines('>bundle '+str(grouping) + '\n')
    file.close()

    print("joint order saved in ",filename_write)

    picked_list = col_list[:int(pickedValues)]
    print("Focusing on:", sorted_features[:int(pickedValues)])
    return (defining_word, picked_list, defining_char, type_of_input, pickedValues)

if __name__ == '__main__':
    # main(sys.argv)
    main()