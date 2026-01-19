#!/usr/bin/env python

import os

#tage = os.environ["STAGE"].upper() # the environ is a mapping object (dictionary) which gives system env value.
stage = os.getenv("STAGE", default="dev").upper()

output = f"We're running in {stage}"

if stage.startswith("PROD"):
    output = "DANGER!!! - " + output

print(output)
