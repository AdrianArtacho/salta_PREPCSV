import pyt.df.csv_tester as csv_tester
import gui.gui_browse as gui_browse
import gui.gui_popup as gui_popup

def main(filepath=''):

    if filepath == '':
        file_to_analyse = gui_browse.main(params_title='Browse files', 
                params_initbrowser='INPUT/',
                params_extensions='.csv',               # E.g. '.csv'
                size=(40,20),
                verbose=False)
    else:
        file_to_analyse = filepath

    # filename = 'INPUT/exp7b_interpol.csv'  # Replace 'example.csv' with your CSV file's path
    returned = csv_tester.main(file_to_analyse)
    print("returned:", returned)
    print(returned["num_rows"])

    popup_text = "The total number of rows is "+str(returned["num_rows"])+" while the maximum value is "+str(returned["max_value"])+". Following rows are empty:"+str(returned["empty_rows"])
    gui_popup.main(popup_text, window_title="File Analysis (+/-1 is OK)")

if __name__ == "__main__":
    main()