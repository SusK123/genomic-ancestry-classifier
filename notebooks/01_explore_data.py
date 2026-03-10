# ============================================================
# Phase 1 - Step 1: Explore the Sample Panel File
# This script loads the labels file and shows us how many
# people we have from each South Asian group
# ============================================================

import pandas as pd

# Load the sample panel file
# This file tells us which person belongs to which population
panel = pd.read_csv(
    '../data/integrated_call_samples_v3.20200731.ALL.ped',
    sep='\t'  # the file uses tabs to separate columns
)

# The 5 South Asian population codes we care about
south_asian_codes = ['GIH', 'PJL', 'BEB', 'ITU', 'STU']

# Filter to only keep South Asian samples
south_asian = panel[panel['Population'].isin(south_asian_codes)]

# Print how many people we have per group
print("=== South Asian Sample Counts ===")
print(south_asian['Population'].value_counts())
print(f"\nTotal South Asian samples: {len(south_asian)}")
