
import pandas as pd

input_file = '/Users/artacho/Documents/pythonsandbox/SALTA/prepcsv/input/benet.wav_st.csv'
csv_table=pd.read_table(input_file, header=0, sep=',')

headers_list = csv_table.columns.values.tolist()
print(headers_list)

feature_col = csv_table[headers_list[0]]

print(type(feature_col))
print(feature_col)