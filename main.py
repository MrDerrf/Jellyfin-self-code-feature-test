# 1. make a dictionary of library names and their folder paths
# 2. for each library in the dictionary:
#     3. make an empty list to hold this library's videos
#     4. for each file in the library's folder:
#         5. if it's an .mkv or .mp4, add (name, size) to the list as a tuple
#     6. count the videos in the list
#     7. add up their sizes and convert bytes to GB
#     8. sort the list by size and take the 10 biggest
#     9. pick out every video over 10 GB
#     10. print this library's results
