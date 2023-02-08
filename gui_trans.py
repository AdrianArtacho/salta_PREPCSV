#!/usr/bin/env python
from easygui import *
import sys

def main(args):
    buttons = ["Transpose dataframe", "Do NOT transpose"]
    Value = boolbox("Would you like to transpose ROWS x COLS?", "Transpose", buttons)
    return Value


if __name__ == '__main__':
    main(sys.argv)