""" featuresel.py
    Script foe manual selection of the features
    (as sorted previously by the main script)
"""

import pandas as pd
import gui_abstractions.gui_choosefile as gui_choosefile
import gui_abstractions.gui_list_inout as gui_list_inout
import pathlib

def main(*args):
    print("the amount of *args inputted is:", len(args),"(",args,")")
    ## browse_file, featurenum
    ## Default values
    sort_criteria = "Smoothness"
    input_source = "MediaPipe"
    bundle_size = 3

    if len(args) == 0:      # Meaning it was run from the terminal
        # print("browse!")
        browse_file = gui_choosefile.main(["Press TAB", 
                                    "output", 
                                    ".csv"])
    else:                   # Meaning it was called from featuresets.py
        print("whole sets!", args[0], args[1], args[2])
        browse_file = args[0]
    # browse_file = gui_choosefile.main(["Press TAB", 
    #                                 "output", 
    #                                 ".csv"])
    print(browse_file)
    csvfilepath = pathlib.Path(browse_file)
    csvfilestem = csvfilepath.stem
    # print("Stem", csvfilestem)
    csvfilesplitted = csvfilestem.split('_')
    csvfilesplits = csvfilesplitted[:-1]
    # print("csvfilesplits", csvfilesplits)
    csvfilename = '_'.join(csvfilesplits)
    # print("csvfilename", csvfilename)
    txtfilepath = 'output/'+csvfilename+'.txt'
    # print("txtfilepath", txtfilepath)


    ## Populate list with elements from the corresponding '.txt' file.
    feature_labels = []
    # with open(r'list-joints.txt', 'r') as fp:
    with open(txtfilepath, 'r') as fp:
        for line in fp:
            # remove linebreak (last character) from a current name, in each line
            x = line[:-1]
            firstchar = x[:1]
            # print("firstchar", firstchar)
            if firstchar == '>':
                # print(">", x)
                xsplitted = x.split(" ")
                # print(xsplitted[0], xsplitted[1])
                if xsplitted[0] == ">sort":
                    sort_criteria = xsplitted[1]
                    print("sort_criteria:", sort_criteria)
                elif xsplitted[0] == ">source":
                    input_source = xsplitted[1]
                    print("input_source:", input_source)
                elif xsplitted[0] == ">bundle":
                    bundle_size = int(xsplitted[1])
                    print("bundle_size:", bundle_size)
            else:
                feature_labels.append(x)
    # print(feature_labels)

    # feature_stats = [] ##???
    feature_stats_total = 0.0
    for label in feature_labels:
        splitted_label = label.split(' ')
        label_stats = float(splitted_label[-1])
        feature_stats_total = feature_stats_total + label_stats

    # print("feature_stats_total", feature_stats_total)

    # quit()
    feature_labels_display = []
    for label in feature_labels:
        splitted_label = label.split(' ')
        label_stats = float(splitted_label[-1])
        label_stats_rounded = round(label_stats, 2)
        # print("label_stats_rounded", label_stats_rounded)
        label_stems = splitted_label[:-1]
        # print("label_stems", label_stems)
        label_name = ' '.join(label_stems)
        # print("label_name", label_name)
        label_percent = label_stats*100/feature_stats_total
        label_percent_rounded = round(label_percent, 1)
        # print("label_percent_rounded", label_percent_rounded)

        feature_labels_display.append(label_name+' '+'('+str(label_percent_rounded)+'%)'+' ['+str(label_stats_rounded)+']')
        # feature_stats.append(label_stats)
        feature_stats_total = feature_stats_total + float(label_stats)
        # print("feature_stats_total", feature_stats_total)

    # print("feature_labels_display",feature_labels_display)
    # print("feature_stats_total", feature_stats_total)




    csv_table=pd.read_table(browse_file, header=0, sep=',')



    headers_list = list(csv_table.columns.values)
    # print(headers_list)



    # dummy_names = ['yuyu0', 'uyuy0', 'tyeyu0',
    #                     'x1', 'y1', 'z1',
    #                     'x2', 'y2', 'z2',
    #                     'x3', 'y3', 'z3',
    #                     'x4', 'y4', 'z4',
    #                     'x5', 'y5', 'z5',
    #                     'x6', 'y6', 'z6',
    #                     'x7', 'y7', 'z7',
    #                     'x8', 'y8', 'z8',
    #                     'x9', 'y9', 'z9']

    feature_list = feature_labels

    total_shape = csv_table.shape
    total_features = total_shape[0]
    bundled_features = int(total_features/bundle_size)
    print(total_features, "rows in total.", 
        "Grouped in bundles of", bundle_size, "rows.",
        "Total:", bundled_features, "bundles")

    if len(args) == 0:
        # print("gui!")
        dummy_percentage = 25
        percentage = dummy_percentage
        suggested_number = int(bundled_features*percentage/100)
        print("suggested number", suggested_number)

        selected_features = gui_list_inout.main("Select feature(s)", #title of the dialog
                                                bundled_features,      #Max value of the slider
                                                suggested_number,    #initial value ofthe slider
                                                feature_labels_display, #list of features
                                                'Use the slider to filter features...',           #Dialogue text
                                                sort_criteria)        #sort criterion
        # print("selected_features", selected_features)
    else:
        # print("no gui!")
        selected_features = args[1]

    print("selected_features", selected_features)

    ## dropping ROWS accordingly
    print("shape before", csv_table.shape)

    row_dropping = total_features - (selected_features * bundle_size)
    csv_table.drop(csv_table.tail(row_dropping).index,inplace=True) # drop last n rows

    print("shape after:", csv_table.shape)

    # quit()

    # WRITING DATAFRAME ONTO FILE
    output_filename = csvfilestem+'_'+str(selected_features)+'f'+'.csv'
    # csv_table.to_csv('fused/'+output_filename,index=False)
    csv_table.to_csv(args[2]+'/'+output_filename,index=False)

    # print("Printing output_table:", csv_table)

    # output
    print("Successfully exported file as",output_filename)


if __name__ == '__main__':
    # main(sys.argv)
    main()