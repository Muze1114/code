#!/usr/bin/env python

import argparse

parser = argparse.ArgumentParser(description='Search for words including partial word')
parser.add_argument('snippet', help='partial ( or complete) string to search for in words')

args = parser.parse_args()
print(args)
snippet = args.snippet.lower()
print(snippet)

with open('/usr/share/dict/words') as f:
    words = f.readlines()

matches = [word.strip() for word in words if snippet in word.lower()]

#for word in words:
#    if snippet in word.lower():
#        matches.append(word)

print(matches)
