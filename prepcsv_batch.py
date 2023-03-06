import prepcsv
# output = prepcsv.main()
output = prepcsv.main(
    browse_file = '/Users/artacho/Documents/pythonsandbox/SALTA/prepcsv/input/output_benet.wav_st.csv',
    scale_file = True,
    round_file = True,
    trim_file = False,
    transpose_file = True,
    file_source = 'pyAudioAnalysis',
    sort_criterion = 'Entropy',
    sort_picked = 19
    )