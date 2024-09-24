import pyt.df.csv_tester as csv_tester
import gui.gui_browse_t as gui_browse
import gui.gui_popup_t as gui_popup
import pyt.df.inspect_csv as inspect_csv
import pyt.df.interpolate as interpolate
import pyt.df.addfirstcolumn as addfirstcolumn

def main(filepath=''):

    if filepath == '':
        file_to_analyse = gui_browse.main(params_title='Browse files', 
                params_initbrowser='INPUT/',
                params_extensions='.csv',               # E.g. '.csv'
                size=(40,20),
                verbose=False)
    else:
        file_to_analyse = filepath


    # inspection = inspect_csv.main(file_to_analyse, 96)
    # print(inspection)
    # exit()
    print("file_to_analyse:", file_to_analyse)
    # exit()

    # filename = 'INPUT/exp7b_interpol.csv'  # Replace 'example.csv' with your CSV file's path
    returned = csv_tester.main(file_to_analyse)
    print("returned:", returned)
    #############
    if returned == None:
        print("returned is None")
        new_file_path, new_filename = addfirstcolumn.main(file_to_analyse)
        print(new_file_path, new_filename)
        returned = csv_tester.main(new_file_path)
    #############
    print(returned["num_rows"])
    # exit()

    popup_text = "The total number of rows is "+str(returned["num_rows"])+" while the maximum value is "+str(returned["max_value"])+". Following rows are empty:"+str(returned["empty_rows"])
    gui_popup.main(popup_text, window_title="File Analysis (+/-1 is OK)")

    if returned["empty_rows"] == []:
        print("No need to interpolate.")
        return None
    else:
        path_to_interpolated_file = interpolate.main(file_to_analyse, returned["empty_rows"], local_path='interpol/')
        print(path_to_interpolated_file)
        return path_to_interpolated_file


if __name__ == "__main__":
    main(filepath='INPUT/exp8a.csv')