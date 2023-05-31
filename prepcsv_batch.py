""" prepcsv.batch.py
        attempt to process multiple files (with prepcsv.py) at once.
"""

import prepcsv

scan_through_feature_sets = True

# feature_set_size = 5   ## where to start scanning, downwards...
feature_set_size = 'all'

parameters = {'browse_file': '/Users/artacho/Documents/pythonsandbox/SALTA/prepcsv/input/output_benet.wav_st.csv',
        'scale_file': True,
        'round_file': True,
        'trim_file': False,
        'transpose_file': True,
        ## --------------- Choose one!
        # file_source = 'ask',
        # file_source = 'MediaPipe',
        'file_source': 'pyAudioAnalysis',
        ## -----------------Choose one!
        # sort_criterion = "ask",
        # sort_criterion = "leave it Unsorted",
        # sort_criterion = "Sort by Entropy",
        # sort_criterion = "Sort by standard Deviation",
        # sort_criterion = "Sort by Smoothness",
        'sort_criterion': "Random",
        ##--- Amount of features to pick (excluding the rest) according to the sorting criterion
        'pickedValues': feature_set_size}    
        # pickedValues = 'all'
        # pickedValues = 12


print("Set size:", feature_set_size)
output = prepcsv.main(**parameters)
feature_set_size = output[1] - 1
parameters['pickedValues'] = feature_set_size

if scan_through_feature_sets:
    while feature_set_size >= 1:
        print("Set size:", feature_set_size)
        output = prepcsv.main(**parameters)
        
        feature_set_size = output[1] - 1
        parameters['pickedValues'] = feature_set_size
    
        
print("DONONON", output)