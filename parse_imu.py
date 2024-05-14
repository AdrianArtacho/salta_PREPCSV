import pandas as pd
import gui.gui_browse as gui_browse
import json
import os
import pyt.paths.parse_path as parse_path
import gui.gui_enterstring as gui_enterstring

def extract_time_from_json(json_file_path, verbose=False):
    try:
        with open(json_file_path, 'r') as file:
            data = json.load(file)
            if 'time' in data:
                value_for_time = data['time'][0]
                entered_seconds = value_for_time.get('(entered_seconds)')
                if entered_seconds is not None:
                    if verbose:
                        print("Entered seconds:", entered_seconds)
                    return float(entered_seconds)
                else:
                    print("'(entered_seconds)' key not found in the dictionary.")
                
            else:
                print("The key 'time' does not exist in the JSON file.")
                return None
    except FileNotFoundError:
        print("File not found.")
        return None
    except json.JSONDecodeError:
        print("Invalid JSON format.")
        return None


# def path_parsing(file_path):
#     # file_path = 'data/gesturetest.csv'
#     file_name_with_extension = os.path.basename(file_path)
#     file_name_without_extension = os.path.splitext(file_name_with_extension)[0]
#     file_extension = os.path.splitext(file_name_with_extension)[1]
#     return file_name_without_extension, file_extension


def main(input_csv,
         outout_folder= 'input',
         verbose=False):
    
    fname_only, fext_only = parse_path.main(input_csv)
    if verbose:
        print(fname_only, fext_only)

    # Load CSV into DataFrame
    df = pd.read_csv(input_csv)

    json_file_path = gui_browse.main(params_title='Select corresponding JSON file', 
            params_initbrowser='input/',
            params_extensions='.json',               # E.g. '.csv'
            size=(40,20),
            verbose=False)

    if json_file_path is None:
        print("efwefwef")
        entered_seconds = gui_enterstring.main("text_explanation", "text_enter", "text_window",
                                               font = ("Arial", 16), default_text='',
                                               verbose=False)
        
        time_value  = float(entered_seconds)
        print("entered_seconds:", entered_seconds)
        # exit()
    else:
        if verbose:
            print("json_path", json_file_path)

    # exit()
        # Example usage:
        # json_file_path = 'input/exp9f-E_metadata.json'
        time_value = extract_time_from_json(json_file_path, verbose=verbose)

        if verbose:
            print("Time value extracted from JSON file:", time_value)

    print("time_value:", time_value)
    # exit()

    # Add index column
    df.insert(0, '', range(len(df)))

    if verbose:
        print(df.head())
    # exit()


    # Add 'time' column
    time_column = pd.Series(range(len(df)), name='time')



    # Add 'time' column to DataFrame
    df['time'] = time_column




    # Custom length value in seconds
    capture_length = time_value  # For example, 10 seconds

    # Rescale 'time' column
    max_time = df['time'].max()
    df['time'] = (df['time'] / max_time) * capture_length

    # Save DataFrame to CSV
    exchange_path = outout_folder+'/'+fname_only+'_IMUparsed.csv'
    df.to_csv(exchange_path, index=False)
    # exit()
    return exchange_path

if __name__ == "__main__":
    input_csv = 'input/exp9f-E_CC-combined.csv'
    main(input_csv,
         verbose=False)