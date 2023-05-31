""" featuresets.py
    It batch-processes all variations offeatures, 
    from 1 <> total number of features.
"""

import gui_abstractions.gui_choosefile as gui_choosefile
import pathlib
import featuresel
import os




browse_file = gui_choosefile.main(["Press TAB", 
                                    "output", 
                                    ".csv"])

# print("browse_file", browse_file)


csvfilepath = pathlib.Path(browse_file)
csvfilestem = csvfilepath.stem
print("Stem", csvfilestem)
# Make directory to house the wholse set
new_folder_path = "fused/sets/"+csvfilestem
os.mkdir(new_folder_path)

csvfilesplitted = csvfilestem.split('_')
csvfilesplits = csvfilesplitted[:-1]
print("csvfilesplits", csvfilesplits)
csvfilename = '_'.join(csvfilesplits)
print("csvfilename", csvfilename)
last_letter = csvfilename[-1]
# print("last_letter", last_letter)
# print(last_letter.isnumeric())
setsize = 0
if csvfilename[-1].isnumeric():
    # print("last character is a number!")
    setsize = csvfilename[-1]
    # print("setsize:", setsize)
    if csvfilename[-2].isnumeric():
        # print("last two chars are numbers!")
        setsize = csvfilename[-2:]
        if csvfilename[-3].isnumeric():
            # print("last three chars are numbers!")
            setsize = csvfilename[-3:]

        
print("setsize:", setsize, "(it is limited to 999 at the moment)")


# txtfilepath = 'output/'+csvfilename+'.txt'
# print("txtfilepath", txtfilepath)

featurenum = 1
while featurenum <= int(setsize):
    print(featurenum)
    result = featuresel.main(browse_file, featurenum, new_folder_path)
    featurenum = featurenum + 1
    


# quit()
print("finished!")


# result = featuresel.main(browse_file, featurenum-1)