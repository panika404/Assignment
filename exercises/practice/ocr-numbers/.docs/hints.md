# Debugging hint

When an OCR digit is returned as `?`, compare the three input rows column by column with the exact three-row key used by the reference. A single missing pipe or underscore changes the key; keep the fourth (blank) row out of the lookup key.