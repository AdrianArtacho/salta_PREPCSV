import sys

# append the folder path in name-file.py
sys.path.insert(0, '/gui_abstractions/')

# if it is in a nested folder 'gui_abstractions/''
# import gui_abstractions.gui_choosefile as gui_choosefile
# from gui_abstractions.gui_choosefile import gui_choosefile
from gui_abstractions.gui_choosefile import gui_choosefile

value = gui_choosefile(["wwecw", "wip/", ".csv"])