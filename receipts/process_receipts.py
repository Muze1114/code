import os
import json
import shutil
import glob
import math

try:
    os.mkdir('./processed')
except OSError:
    print("'processed' directory already exist")

#receipts = glob.glob('./new/receipt-[0-9]*.json')
subtotal = 0.0

for path in glob.iglob('./new/receipt-[0-9]*.json'): # iglob return an iterator
    with open(path) as f:
        content = json.load(f)
        subtotal += float(content['value'])
    #name = path.split("/")[-1] # this convert the path to list of strings
    #destination = f"./processed/{name}"
    destination = path.replace('new', 'processed') # this instruction replaces name and destination
    shutil.move(path, destination)
    print(f"moved '{path}' to '{destination}'")

#print("Receipts subtotal: $%.2f" % subtotal) # $ is the Dollar currencie
#print(f"Receipts subtotal: ${math.ceil(subtotal)}")
#print(f"Receipts subtotal: ${math.floor(subtotal)}")
print(f"Receipts subtotal: ${round(subtotal, 2)}")
