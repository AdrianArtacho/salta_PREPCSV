# Python program to convert .tsv file to .csv file
# importing pandas library
import pandas as pd

tsv_file='Damian-short.tsv'
modified_table = pd.DataFrame()
  
print(modified_table)

# reading given tsv file
#csv_table=pd.read_table(tsv_file, header=None,sep='\t')
csv_table=pd.read_table(tsv_file, header=None,sep=',')


table_size = csv_table.size
print("The table size is", csv_table.size)

# Get the first row use head()
#print(csv_table.head(0))

#test_row = csv_table.iloc[0].tolist()

# Get the first row of DataFrame as a list
#print(test_row)
#print(len(test_row))

#splitted_row = test_row[0].split(',')
#	print("Splitted row:")
#	print(splitted_row)
#	print("number of columns:", len(splitted_row))

#test_row[0] = splitted_row
#	print("Substituted row:")
#	print(test_row[0])
#	print(len(test_row[0]))

# series.str.split(',', expand=True)

#for row in csv_table.rows:
#	print('hi')

starting_row = 0

for row in csv_table.iterrows():
	print("hi", starting_row)
	print("original length of the row is", len(row))
	#print(row)
	#splitted_row = row[0].split(',')
	#print(splitted_row)
	#print(len(row))
	#print(row[0])
	#print(row[1].size)
	temporary_row = row[1]
	#print(temporary_row)
	temporary_set = temporary_row[0]
	print(temporary_set)
	print(type(temporary_set))
	print(len(temporary_set))
	splitted_row = temporary_set.split(',')
	print("Splitted row:")
	print(splitted_row)
	print("number of columns:", len(splitted_row))
	print(type(splitted_row))

	#csv_table.at[starting_row]=temporary_set
	modified_table.append(splitted_row)
	print(modified_table)

	##SUBSTITUTION
	#row = temporary_set
	#print("resulting length of the row is", len(row))

	#splitted_row = row[1].split(',')
	#print(splitted_row)
	
	starting_row = starting_row + 1
#	if starting_row >= 10:
#		break
print("substitution done")




print("Printing modified table")
print(modified_table)

# converting tsv file into csv
#csv_table.to_csv('GfGwq.csv',index=False)
modified_table.to_csv('rtr2.csv',index=False)

# output
print("Successfully made csv file")
