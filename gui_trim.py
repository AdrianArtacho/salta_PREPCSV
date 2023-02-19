#!/usr/bin/env python
from easygui import *
import sys

def main(framerate):
    print("framerate is", framerate, "fps.")
    buttons = ["Trim sequence", "Do NOT trim"]
    ValueBool = boolbox("Would you like trim the seconds at the beginning and the end of the sequence?", "Trim", buttons)
    # return Value

    if ValueBool:
        # message to be displayed
        text = "Enter second until which you would like to trim the beginning of the sequence"
        title = "Trimm Beginning"
        d_text = "5"
        trimsecs_beg = enterbox(text, title, d_text)
        trimframes_beg = int(trimsecs_beg)*framerate
        
        # message to be displayed
        text = "Enter second from which you would like to trim the end of the sequence"
        title = "Trimm Ending"
        d_text = "3"
        trimsecs_end = enterbox(text, title, d_text)
        trimframes_end = int(trimsecs_end)*framerate

        # title for the message box
        title = "Trim result"
        message = ("About to trim the initial "+str(trimframes_beg)
        +" frames (" + str(trimsecs_beg) + " seconds) and the last "+str(trimframes_end)
        +" frames (" +str(trimsecs_end)+" seconds) "+"of the sequence.")
        msg = msgbox(message, title)

        return (trimframes_beg, trimframes_end)
    else:
        return (0, 0)

if __name__ == '__main__':
    main(sys.argv)