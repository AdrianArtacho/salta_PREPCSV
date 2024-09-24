#!/usr/bin/env python
# from easygui import *
import gui.gui_button_t as gui_button
import sys

def main(args, gui=False):

    buttons = ["Round values to closest integer", 
               "preserve original bit depth"]
    dialog_text = "Would you round all values to closest integer"
    title = "Round values"

    if gui:
        # buttons = ["Round values to closest integer", "preserve original bit depth"]
        Value = boolbox(dialog_text, title, buttons)
    else:
        # options = ["Yes", "No", "Maybe"]
        # default_option = 0  # Index of the default option
        # Value = gui_button.main(buttons, default_option=default_option)

        button_answer = gui_button.main(buttons, default_option=1, 
        dialog_text=dialog_text, title=title, verbose=False)
    
        if button_answer == buttons[0]:
            Value = True
        elif button_answer == buttons[1]:
            Value = False
    
    return Value


if __name__ == '__main__':
    main(sys.argv)