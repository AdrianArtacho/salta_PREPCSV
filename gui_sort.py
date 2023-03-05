import numpy as np
from numpy import diff
from math import e
import pandas as pd
import sys
from easygui import *
import os
import statistics as stats

def pandas_entropy(column, base=None):
    vc = pd.Series(column).value_counts(normalize=True, sort=False)
    base = e if base is None else base
    return -(vc * np.log(vc)/np.log(base)).sum()

## Populate list with elements from the 'list-joints.txt'file.
joint_names = []
with open(r'list-joints.txt', 'r') as fp:
    for line in fp:
        # remove linebreak (last character) from a current name, in each line
        x = line[:-1]
        joint_names.append(x)


def main(args):

    print("ARGS---",args)
    ## DUMMY input
    # input_file = '/Users/artacho/Documents/pythonsandbox/SALTA/prepcsv/input/Benet.csv'
    input_file = args

    input_types = ["MediaPipe", "pyAudioAnalysis"]
    type_of_input = choicebox("What is the source of the input data?", "Input type", input_types)
    print("type_of_input", type_of_input)

    if type_of_input == input_types[0]:

        csv_table=pd.read_table(input_file, header=0, sep=',')

        total_shape = csv_table.shape
        print(total_shape[1])
        grouping = 3
        total_joints = int(total_shape[1]/grouping)
        print("total_joints:", total_joints)

        ## Create RESULTS dataframe
        results = pd.DataFrame()


        # CHOOSE HOW TO PICK THE FEATURES
        sort_choices = ["leave it raw", "Sort by Entropy", "Sort by standard Deviation", "Sort by Smoothness"]
        sort_output = choicebox("Choose how to sort the features (joints)", "Sort Features", sort_choices)
        # print("sort_output",sort_output)
        defining_word = (sort_output.split())[-1] ## e.g. 'Entropy'
        print("defining_word",defining_word)
        defining_char = defining_word[0]
        print("defining_char", defining_char)

        ## Statistical analysis on every joint
        joint_id = 0
        while (joint_id < total_joints):
            x_coor = csv_table['x'+str(joint_id)]
            y_coor = csv_table['y'+str(joint_id)]
            z_coor = csv_table['z'+str(joint_id)]

            if sort_output == sort_choices[1]: ## Entropy
                # stats_x = pandas_entropy(csv_table['x'+str(joint_id)])
                stats_x = pandas_entropy(x_coor)
                stats_y = pandas_entropy(y_coor)
                stats_z = pandas_entropy(z_coor)

            elif sort_output == sort_choices[2]: ## Slope
                dx = 0.5
                stats_x = sum(diff(x_coor)/dx)
                stats_y = sum(diff(y_coor)/dx)
                stats_z = sum(diff(z_coor)/dx)

            elif sort_output == sort_choices[3]:
                stats_x = stats.stdev(diff(x_coor))/abs(stats.mean(diff(x_coor)))
                stats_y = stats.stdev(diff(y_coor))/abs(stats.mean(diff(y_coor)))
                stats_z = stats.stdev(diff(z_coor))/abs(stats.mean(diff(z_coor)))

            stats_combined = stats_x + stats_y + stats_z
            joint = joint_names[joint_id]

            new_row = {'x':stats_x, 'y':stats_y, 'z':stats_z, 'COMBI':stats_combined, 'id':int(joint_id), 'JOINT':joint}
            results = results.append(new_row, ignore_index=True)
            
        
            joint_id = joint_id + 1



        sorted_results = results.sort_values('COMBI', ascending=False)
        print(sorted_results)

        col_list = sorted_results["id"].values.tolist()
        
        sorted_joints = sorted_results["JOINT"].values.tolist()

    # display_joints = '\nHola \nQue \nTal'
    # message to be displayed
    text = ("The most expressive features are"+str(sorted_joints)
            +". Pick the number of features (sorted by expressiveness) you want to include in the data:")
    # title = "Pick joints"
    # d_text = total_joints
    pickedValues = enterbox(text, "Pick joints", total_joints)
    # print("pickedValues",pickedValues)

    ## Write joint order as .TXT
    filename_orig = input_file.split(os.sep)[-1]
    filename_noext = os.path.splitext(filename_orig)
    filename_sortOption = defining_word
    filename_write = 'output/'+filename_noext[0]+'-'+filename_sortOption+'.txt'
    print("filename", filename_write) # e.g. Benet.csv
    file = open(filename_write,'w')
    file.writelines(line + '\n' for line in sorted_joints)
    # file.writelines(sorted_joints+"\n")
    file.close()

    picked_list = col_list[:int(pickedValues)]
    print("Focusing on:", sorted_joints[:int(pickedValues)])
    return (defining_word, picked_list, defining_char)

if __name__ == '__main__':
    main(sys.argv)