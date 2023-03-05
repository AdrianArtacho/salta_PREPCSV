import os
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

browsing = False

## DIALOG to choose source file
if browsing:
	import gui_abstractions.gui_choosefile as gui_choosefile
	browse_file = gui_choosefile.main(["Choose source (.csv) file", "/pyAudioAnalysis/pyAudioAnalysis/", ".csv"])

else:	## DUMMY input
	browse_file = '/Users/artacho/Documents/pythonsandbox/SALTA/prepcsv/input/benet.wav_st.csv'


print(browse_file)
csv_table=pd.read_table(browse_file, header=0, sep=',')