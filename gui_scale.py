#!/usr/bin/env python
from easygui import *
import sys

def main(args):
    buttons = ["Scale values", "leave values untouched"]
    Value = boolbox("Would you scale all values in the dataframe?", "Scale", buttons)
    return Value


if __name__ == '__main__':
    main(sys.argv)