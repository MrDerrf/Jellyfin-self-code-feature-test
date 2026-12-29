from pathlib import Path
Video_Extensions = [".mkv", ".mp4", ".avi"]
SHOW_LIMIT = None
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
library = {"Movies": "/home/mrderrf/test-library/movies", "TV": "/home/mrderrf/test-library/tv", "Youtube": "/home/mrderrf/test-library/youtube"}
for kind, path in library.items():
    print(f"{kind}: {path}")
    listed = []
    size_total = 0
    for file in Path(path).rglob("*"):
      if file.suffix.lower() in Video_Extensions:
        listed.append((file.name, file.stat().st_size))
        size_total += file.stat().st_size
    converted_total = round(size_total/1024**3, 1)
    by_size = sorted(listed, key=lambda video: video[1], reverse=True)
    for name, size in by_size[:SHOW_LIMIT]:
        print(f"Name: {name} Size:{round(size/1024**3, 1)}")
    total_listed = len(listed)
    print(f"Videos: {total_listed}, Total Size: {converted_total}")
