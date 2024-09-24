#!/usr/bin/env python
# from easygui import *
import sys
import gui.gui_button_t as gui_button

def main(args):
    buttons = ["TRANSPOSE DATAFRAME", "Do not transpose"]
    dialog_text = "Would you like to transpose ROWS x COLS?"
    title = "Transpose"
    # Value = boolbox(dialog_text, title, buttons)
    
    button_answer = gui_button.main(buttons, default_option=0, 
         dialog_text=dialog_text, title=title, verbose=False)
    
    if button_answer == buttons[0]:
        Value = True
    elif button_answer == buttons[1]:
        Value = False
    
    return Value


if __name__ == '__main__':
    main(sys.argv)