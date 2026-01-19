#!/usr/bin/env python

import argparse
import sys

#build the parser
parser = argparse.ArgumentParser(description='Read a file in reverse') # construct the object from class
parser.add_argument('filename', help='the file to read')
parser.add_argument('--limit', '-l', type=int, help='the number lines to read')
parser.add_argument('--version', '-v', action='version', version='%(prog)s 1.0')

args = parser.parse_args()

try:
    f = open(args.filename)
    limit = args.limit
except FileNotFoundError as err:
    print(f"Error: {err}")
    sys.exit(2)
else:
    #with open(args.filename) as f:
    with f:
        lines = f.readlines()
        lines.reverse()

        if args.limit:
            #lines = lines[:args.limit]
            lines = lines[:limit]

        for line in lines:
            print(line.strip()[::-1])
