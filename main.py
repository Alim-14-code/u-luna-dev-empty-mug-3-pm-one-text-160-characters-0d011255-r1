#!/usr/bin/env python3
import os
import sys

# Step 2: Final entry text exactly 142 chars
# The mug speaks at 3pm - third refill demand
entry_text = "3:02 PM. Your mug. That's the third time you've lifted me, sipped air, and glared like I did it. Refill me and I'll pretend it never happened."

# Determine output directory
output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or os.environ.get('OUTPUT_DIR') or '/output'

# Create directory if it doesn't exist
os.makedirs(output_dir, exist_ok=True)

# Validate length
assert 1 <= len(entry_text) <= 160, f"Entry must be 1-160 chars, got {len(entry_text)}"

# Write entry.txt
output_path = os.path.join(output_dir, 'entry.txt')
with open(output_path, 'w') as f:
    f.write(entry_text + '\n')

print(f"Written {len(entry_text)} chars to {output_path}")