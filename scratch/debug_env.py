import os
import sys

print(f"Python version: {sys.version}")
print(f"Default encoding: {sys.getdefaultencoding()}")

for key, value in os.environ.items():
    try:
        value.encode('utf-8')
    except UnicodeEncodeError:
        print(f"NON-UTF8 VARIABLE: {key}")
        # Try to decode it as CP1252 to see what it is
        try:
            raw_bytes = value.encode('cp1252', errors='replace')
            print(f"  Value (raw-ish): {value}")
        except:
            pass
