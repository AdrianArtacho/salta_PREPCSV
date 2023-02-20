import numpy as np
from math import e
import pandas as pd
import sys
from easygui import *

def pandas_entropy(column, base=None):
    vc = pd.Series(column).value_counts(normalize=True, sort=False)
    base = e if base is None else base
    return -(vc * np.log(vc)/np.log(base)).sum()

def main(args):

    ## DUMMY input
    input_file = '/Users/artacho/Documents/pythonsandbox/SALTA/prepcsv/input/Benet.csv'
    # input_file = args
    csv_table=pd.read_table(input_file, header=0, sep=',')

    total_shape = csv_table.shape
    print(total_shape[1])
    grouping = 3
    total_joints = int(total_shape[1]/grouping)
    print("total_joints:", total_joints)
    # starting_at = 1

    ## Create RESULTS dataframe
    results = pd.DataFrame()
    print(results)
    # results["C"] = [10, 20, 30, 40]
    # print(results)


    # exit()

    ## Calculate Entropy per joint
    joint_id = 0
    while (joint_id < total_joints):
        starting_col = joint_id * grouping
        cols = [starting_col+1,starting_col+2,starting_col+3]
        debugger = csv_table[csv_table.columns[cols]]
        # print(debugger.shape)
        # print(debugger.head())

        Entropy_x = pandas_entropy(csv_table['x'+str(joint_id)])
        # print("Entropy of",'x'+str(joint_id),"is",Entropy_x)

        Entropy_y = pandas_entropy(csv_table['y'+str(joint_id)])
        # print("Entropy of",'y'+str(joint_id),"is",Entropy_y)

        Entropy_z = pandas_entropy(csv_table['z'+str(joint_id)])
        # print("Entropy of",'z'+str(joint_id),"is",Entropy_z)

        Entropy_combined = Entropy_x + Entropy_y + Entropy_z
        # print("The combined Entropy of joint",'#'+str(joint_id),"is",Entropy_combined)

        # results['id'+joint_id] = [10, 20, 30, 40]
        new_row = {'x':Entropy_x, 'y':Entropy_y, 'z':Entropy_z, 'E':Entropy_combined, 'id':int(joint_id)}
        results = results.append(new_row, ignore_index=True)
        
        # new_results = pd.DataFrame(new_row, columns=['x','y','E','id'])
        # results = pd.concat([results,new_results])

    

        # debugger.to_csv('output/'+'benetian'+'_debug.csv')
        joint_id = joint_id + 1
        # print("Hello there")


    # print(results)

    sorted_results = results.sort_values('E', ascending=False)
    print(sorted_results)

    col_list = sorted_results["id"].values.tolist()
    # print(col_list)
    

    # message to be displayed
    text = ("The most expressive joints (based on the entropy of their coodinates values) are"+str(col_list)
            +". Pick the number of joints (sorted by expressiveness) you want to include in the data:")
    title = "Pick joints based on Entropy"
    d_text = total_joints
    pickedValues = enterbox(text, title, d_text)
    # print("pickedValues",pickedValues)

    picked_list = col_list[:int(pickedValues)]
    # print(picked_list)
    return picked_list

if __name__ == '__main__':
    main(sys.argv)