""" WEIGHTING.PY
    This script measures the X of time series
    (attention to feature bundles)
    and weights them accordingly
"""

import pandas as pd
import gui_abstractions.gui_choosefile as gui_choosefile
import pathlib
import sort_graph

def feature_weight(value, max_value, min_value):
    """ Custom function to calculate the weighted average
        It currently deletes (*0.0) the last feature
    """
    value_range = max_value - min_value
    # print("value_range", value_range)
    # print("value", value)
    working_value = value - min_value
    # print("working_value", working_value)
    weighting_factor = working_value / value_range
    # print("weighting_factor", weighting_factor)
    return weighting_factor

#Default values
bundle_size = 3

# Choose file
browse_file = gui_choosefile.main(["Press TAB", 
                                    "output", 
                                    ".csv"])


# print(browse_file)
csvfilepath = pathlib.Path(browse_file)
csvfilestem = csvfilepath.stem
# print("Stem", csvfilestem)
csvfilesplitted = csvfilestem.split('_')
csvfilesplits = csvfilesplitted[:-1]
# print("csvfilesplits", csvfilesplits)
csvfilename = '_'.join(csvfilesplits)
# print("csvfilename", csvfilename)
txtfilepath = 'output/'+csvfilename+'.txt'
print("txtfilepath", txtfilepath)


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

print("feature_stats_total", feature_stats_total)

# Get total_features, max and min values from feature_labels
total_features = len(feature_labels)
print("total_features", total_features)
max_label = feature_labels[0].split(' ')
max_value = max_label[-1]
print("max value:", max_value)

min_label = feature_labels[total_features-1].split(' ')
min_value = min_label[-1]
print("min value:", min_value)

# generating graph (pre-weighting)
graph_text = "Graph generated from "+csvfilestem
file_stem = csvfilestem
sort_graph.main(feature_labels, graph_text, file_stem, max_value, min_value)

# quit()
# Read .csv
csv_table=pd.read_table(browse_file, header=0, sep=',')
print("rows", csv_table.shape)
print("features:", csv_table.shape[0]/bundle_size)

# Empty list for the seconf graph..
feature_labels_weighted = []

# Apply weighting...
i = 1
while i <= total_features:
    current_label = feature_labels[i-1]
    # print("id", i, "label", current_label)
    label_splitted = current_label.split(' ')
    current_value = label_splitted[-1]

    current_weight = feature_weight(float(current_value), float(max_value), float(min_value))
    print("id", i, "label", current_label, 
          "current weight:", current_weight, 
          "current value:", current_value)
    
    labeltext = ' '.join(label_splitted[:-1])
    # labeltextnum = ' '.join(labeltext, current_value)
    # print("labeltext", labeltext)
    feature_labels_weighted.append(labeltext+' '+str(float(current_value)*current_weight))
    print("feature_labels_weighted[i-1]", feature_labels_weighted[i-1])

    # dfrow = csv_table.iloc[i-1]
    # print(csv_table.iloc[i-1][:10].tolist(), "\n")
    # dfrow = dfrow * current_weight
    # print(dfrow[:10].tolist(), "\n")
    
    if bundle_size == 1:
        i_comp = (i-1)
        print(csv_table.iloc[i_comp][:10].tolist(), "\n")
        csv_table.iloc[i_comp] = csv_table.iloc[i_comp] * current_weight
        print(csv_table.iloc[i_comp][:10].tolist(), "\n")
    elif bundle_size == 2:
        a_comp = (i-1)*2
        b_comp = ((i-1)*2)+1
        csv_table.iloc[a_comp] = csv_table.iloc[a_comp] * current_weight
        csv_table.iloc[b_comp] = csv_table.iloc[b_comp] * current_weight
        print(csv_table.iloc[a_comp][:10].tolist(), "\n")
    elif bundle_size == 3:
        x_comp = ((i-1)*3)+0
        # print(x_comp)
        y_comp = ((i-1)*3)+1
        # print(y_comp)
        z_comp = ((i-1)*3)+2
        # print(z_comp)
        # print(csv_table.iloc[x_comp][:10].tolist())
        # print(csv_table.iloc[y_comp][:10].tolist())
        # print(csv_table.iloc[z_comp][:10].tolist(), "\n")
        csv_table.iloc[x_comp] = csv_table.iloc[x_comp] * current_weight
        csv_table.iloc[y_comp] = csv_table.iloc[y_comp] * current_weight
        csv_table.iloc[z_comp] = csv_table.iloc[z_comp] * current_weight
        # print(csv_table.iloc[x_comp][:10].tolist())
        # print(csv_table.iloc[y_comp][:10].tolist())
        # print(csv_table.iloc[z_comp][:10].tolist(), "\n")
    # print(csv_table.iloc[i-1][:10].tolist(), "\n")

    i = i + 1

# print(feature_labels_weighted.head(10))
# quit()

weighted_filename = csvfilestem+'_w.csv'
csv_table.to_csv('output/'+weighted_filename,index=False)
print("Weighted .csv file saved as:", weighted_filename)
# print(weighted_average(df, 'Grades', 'NumCourses'))

# generating graph (pre-weighting)
graph_text = "Graph generated from "+csvfilestem+' after weighting.'
file_stem = csvfilestem+'_w'
sort_graph.main(feature_labels_weighted, graph_text, file_stem, max_value, min_value)