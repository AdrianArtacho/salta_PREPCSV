#!/usr/bin/env python
from easygui import *
import sys

def main(args):
    buttons = ["Round values to closest integer", "preserve original bit depth"]
    Value = boolbox("Would you round all values to closest integer", "Round values", buttons)
    return Value


if __name__ == '__main__':
    main(sys.argv)