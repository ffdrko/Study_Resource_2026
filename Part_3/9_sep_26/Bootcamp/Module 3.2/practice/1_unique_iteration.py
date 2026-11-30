"""
Problem 1: Unique Items & Set Iteration

Given a list of customer order locations with duplicates:
locations = ["Dhaka", "Chittagong", "Dhaka", "Sylhet", "Chittagong", "Rajshahi", "Khulna", "Dhaka"]

Tasks:
1. Convert the list into a set to eliminate duplicate entries.
2. Iterate through the unique locations and print each city name in uppercase format preceded by "Location: <CITY>".
"""

locations = ["Dhaka", "Chittagong", "Dhaka", "Sylhet", "Chittagong", "Rajshahi", "Khulna", "Dhaka"]

# Write your code below:

locations = ["Dhaka", "Chittagong", "Dhaka", "Sylhet", "Chittagong", "Rajshahi", "Khulna", "Dhaka"]

set_locations = set(locations)
print(set_locations)

for item in set_locations:
    print(f"Location: {item.upper()}")