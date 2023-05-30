import pandas as pd
import gui_abstractions.gui_choosefile as gui_choosefile
import gui_abstractions.gui_list_inout as gui_list_inout

browse_file = gui_choosefile.main(["titlet", 
                                   "/Users/artacho/Work/Dissertation/CODE/salta/prepcsv/output", 
                                   ".csv"])
print(browse_file)

csv_table=pd.read_table(browse_file, header=0, sep=',')

#Display the first 10 rows
show_droppings = csv_table.head(10)
print("First 10 rows of the DataFrame:")
print(show_droppings)

headers_list = list(csv_table.columns.values)
print(headers_list)

# quit()

dummy_names = ['yuyu0', 'uyuy0', 'tyeyu0',
                    'x1', 'y1', 'z1',
                    'x2', 'y2', 'z2',
                    'x3', 'y3', 'z3',
                    'x4', 'y4', 'z4',
                    'x5', 'y5', 'z5',
                    'x6', 'y6', 'z6',
                    'x7', 'y7', 'z7',
                    'x8', 'y8', 'z8',
                    'x9', 'y9', 'z9']

feature_list = headers_list

total_shape = csv_table.shape
total_features = total_shape[0]
print("total features (rows):", total_features)

dummy_percentage = 95
percentage = dummy_percentage
suggested_number = int(total_features*percentage/100)
print("suggested number", suggested_number)

selected_features = gui_list_inout.main("Select feature(s)", #title of the dialog
                                        total_features,      #Max value of the slider
                                        suggested_number,    #initial value ofthe slider
                                        feature_list)        #list of features
print("selected_features", selected_features)