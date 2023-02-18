#!/usr/bin/env python
from easygui import *
import sys

def main(args):
    buttons = ["Trim sequence", "Do NOT trim"]
    ValueBool = boolbox("Would you like trim the seconds at the beginning and the end of the sequence?", "Transpose", buttons)
    # return Value

    # message to be displayed
    text = "Enter second until which you would like to trim the beginning of the sequence"
    title = "Trimm Beginning"
    d_text = "5"
    trimsecs_beg = enterbox(text, title, d_text)
    
    # message to be displayed
    text = "Enter second from which you would like to trim the end of the sequence"
    title = "Trimm Ending"
    d_text = "3"
    trimsecs_end = enterbox(text, title, d_text)

    # title for the message box
    title = "Trim result"
    message = "trimmed initial " + str(trimsecs_beg) + " seconds and the last "+str(trimsecs_end)
    msg = msgbox(message, title)

    return (trimsecs_beg, trimsecs_end)


if __name__ == '__main__':
    main(sys.argv)