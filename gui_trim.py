#!/usr/bin/env python
# from easygui import *
import sys
import gui.gui_button_t as gui_button

def main(framerate):
    print("framerate is", framerate, "fps.")
    buttons = ["Trim sequence", "DO NOT TRIM"]
    title = "Trim"
    dialog_text="Would you like to trim the seconds at the beginning and the end of the sequence?"
    # ValueBool = boolbox(dialog_text, title, buttons)
    # print(ValueBool)
    # exit()
    button_answer = gui_button.main(buttons, default_option=1, 
         dialog_text=dialog_text, title=title, verbose=False)
    
    if button_answer == buttons[0]:
        ValueBool = True
    elif button_answer == buttons[1]:
        ValueBool = False


    # return Value

    if ValueBool:
        # message to be displayed
        text = "Enter second until which you would like to trim the beginning of the sequence"
        title = "Trimm Beginning"
        d_text = "0"
        trimsecs_beg = enterbox(text, title, d_text)
        trimframes_beg = int(round(float(trimsecs_beg)*framerate, 0))
        # print("trimframes_beg", trimframes_beg)
        
        # message to be displayed
        text = "Enter second from which you would like to trim the end of the sequence"
        title = "Trimm Ending"
        d_text = "0"
        trimsecs_end = enterbox(text, title, d_text)
        trimframes_end = int(round(float(trimsecs_end)*framerate, 0))
        # print("trimframes_end",trimframes_end)

        # title for the message box
        title = "Trim result"
        message = ("About to trim the initial "+str(trimframes_beg)
        +" frames (" + str(trimsecs_beg) + " seconds) and the last "+str(trimframes_end)
        +" frames (" +str(trimsecs_end)+" seconds) "+"of the sequence.")
        msg = msgbox(message, title)

        return (trimframes_beg, trimframes_end, trimsecs_beg, trimsecs_end)
    else:
        return ('noTrim')

if __name__ == '__main__':
    main(sys.argv)