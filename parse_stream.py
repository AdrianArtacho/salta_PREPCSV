import pandas as pd
import gui.gui_browse as gui_browse
import json
import os
import pyt.paths.parse_path as parse_path
import pyt.paths.create_folder as create_folder


def main(input_csv,
         col_numbers = 15,
         output_folder= 'input',
         verbose=False):
    
    fname_only, fext_only, folder_name = parse_path.main(input_csv, folder=True)
    if verbose:
        print(fname_only, fext_only)

    # exit()
    # print(input_csv)
    # exit()
    # Load CSV into DataFrame
    # df = pd.read_csv(input_csv)

    # Using range to specify the first 15 columns (indices 0 through 14)
    use_columns = list(range(col_numbers))  # This creates a list of indices from 0 to 14

    try:
        df = pd.read_csv(input_csv, usecols=use_columns)
        print("CSV loaded successfully with the first 15 columns.")
    except pd.errors.ParserError as e:
        print(f"Error loading CSV: {e}")
    # df = pd.read_csv(input_csv)

    # print(df.head())
    # exit()

    # Pop the first column using its index and store it
    time_col = df.pop(df.columns[0])

    # Append the popped column back to the DataFrame, now at the end
    df['time'] = time_col



    # Split the DataFrame into two DataFrames based on columns
    df1 = df.iloc[:, :7].copy()
    df1['time'] = df['time']

    
    # exit()

    df2 = df.iloc[:, 7:14].copy()  # Adjust indices if needed to include correct columns
    df2['time'] = df['time']

    

    # Add an unnamed first column that starts at 0 and adds one in each new row
    df1.reset_index(drop=True, inplace=True)
    df2.reset_index(drop=True, inplace=True)

    

    # Rename columns
    # new_columns = ['CC16', 'CC17', 'CC18', 'CC19', 'CC20', 'CC21', 'CC22', 'time']
    new_columns = ['TiltX', 'TiltY', 'TiltZ', 'AccelX', 'AccelY', 'AccelZ', 'Activity', 'time']
    df1.columns = new_columns
    df2.columns = new_columns

    # df1.reset_index(drop=True, inplace=True)
    # df2.reset_index(drop=True, inplace=True)
    # Inserting a new column with a range of integers starting from zero
    df1.insert(0, '', range(len(df1)))
    df2.insert(0, '', range(len(df2)))

    if verbose:
        print(df1.head())
        print(df2.head())

    create_folder.main(fname_only, local_folder = output_folder)

    output_path1 = output_folder+'/'+fname_only+'/'+fname_only+'_1.csv'
    output_path2 = output_folder+'/'+fname_only+'/'+fname_only+'_2.csv'

    # Optional: Save the DataFrames back to CSV files
    df1.to_csv(output_path1, index=False)
    df2.to_csv(output_path2, index=False)

    print("DataFrames created and optionally saved to CSV files.")

    return output_path1, output_path2

if __name__ == "__main__":
    input_csv = 'input/2023-05-28_20-22-29_midistream.csv'
    main(input_csv,
         verbose=True)