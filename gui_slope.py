import numpy as np
from numpy import diff
from math import e
import pandas as pd
import sys
from easygui import *
import os

dx = 0.5

def pandas_entropy(column, base=None):
    vc = pd.Series(column).value_counts(normalize=True, sort=False)
    base = e if base is None else base
    return -(vc * np.log(vc)/np.log(base)).sum()

# empty list to read list from a file
joint_names = []

# open file and read the content in a list
with open(r'joint_list.txt', 'r') as fp:
    for line in fp:
        # remove linebreak from a current name
        # linebreak is the last character of each line
        x = line[:-1]

        # add current item to the list
        joint_names.append(x)

# display list
# print(names)

def main(args):
    print("ARGS---", args)
    ## DUMMY input
    # input_file = '/Users/artacho/Documents/pythonsandbox/SALTA/prepcsv/input/Benet.csv'
    input_file = args
    csv_table=pd.read_table(input_file, header=0, sep=',')

    total_shape = csv_table.shape
    print(total_shape[1])
    grouping = 3
    total_joints = int(total_shape[1]/grouping)
    print("total_joints:", total_joints)
    # starting_at = 1

    ## Create RESULTS dataframe
    results = pd.DataFrame()
    # print(results)

    ## Calculate SLOPE per joint
    joint_id = 0
    while (joint_id < total_joints):
        starting_col = joint_id * grouping
        cols = [starting_col+1,starting_col+2,starting_col+3]
        debugger = csv_table[csv_table.columns[cols]]
        # print(debugger.shape)
        # print(debugger.head())

        slope_x = sum(diff(csv_table['x'+str(joint_id)])/dx)
        # print(slope_x)
        # y_dataset = [1, 5, 4 ,9, 87 ,4 ,3 ,6, 8]
        # dx = 2
        # dy_dx = diff(y_dataset)/dx
        # print(dy_dx[1])

        slope_y = sum(diff(csv_table['y'+str(joint_id)])/dx)
        # print(slope_y)
        # Entropy_x = pandas_entropy(csv_table['x'+str(joint_id)])
        # print("Entropy of",'x'+str(joint_id),"is",Entropy_x)

        # Entropy_y = pandas_entropy(csv_table['y'+str(joint_id)])
        # print("Entropy of",'y'+str(joint_id),"is",Entropy_y)
        # print(Entropy_y)

        slope_z = sum(diff(csv_table['z'+str(joint_id)])/dx)
        # print(slope_z)
        # Entropy_z = pandas_entropy(csv_table['z'+str(joint_id)])
        # print("Entropy of",'z'+str(joint_id),"is",Entropy_z)

        slope_combined = slope_x + slope_y + slope_z
        # print("The combined Entropy of joint",'#'+str(joint_id),"is",Entropy_combined)

        joint = joint_names[joint_id]

        # results['id'+joint_id] = [10, 20, 30, 40]
        new_row = {'x':slope_x, 'y':slope_y, 'z':slope_z, 'All3':slope_combined, 'id':int(joint_id), 'JOINT':joint}
        results = results.append(new_row, ignore_index=True)
        
        # new_results = pd.DataFrame(new_row, columns=['x','y','E','id'])
        # results = pd.concat([results,new_results])

    

        # debugger.to_csv('output/'+'benetian'+'_debug.csv')
        joint_id = joint_id + 1
        # print("Hello there")


    # print(results)

    sorted_results = results.sort_values('All3', ascending=False)
    print(sorted_results)

    col_list = sorted_results["id"].values.tolist()
    # print(col_list)
    
    sorted_joints = sorted_results["JOINT"].values.tolist()

    # message to be displayed
    text = ("The most expressive joints (based on the entropy of their coodinates values) are"+str(sorted_joints)
            +". Pick the number of joints (sorted by expressiveness) you want to include in the data:")
    title = "Pick joints based on Entropy"
    d_text = total_joints
    pickedValues = enterbox(text, title, d_text)
    # print("pickedValues",pickedValues)

    ## Write joint order as .TXT
    filename_orig = input_file.split(os.sep)[-1]
    filename_noext = os.path.splitext(filename_orig)
    filename_write = 'output/'+filename_noext[0]+'-Slope.txt'
    print("filename", filename_write) # e.g. Benet.csv
    file = open(filename_write,'w')
    file.writelines(line + '\n' for line in sorted_joints)
    # file.writelines(sorted_joints+"\n")
    file.close()

    


    picked_list = col_list[:int(pickedValues)]
    print("Focusing on:", sorted_joints[:int(pickedValues)])
    return picked_list

if __name__ == '__main__':
    main(sys.argv)