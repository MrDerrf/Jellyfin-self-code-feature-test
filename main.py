from pathlib import Path
Video_Extensions = [".mkv", ".mp4", ".avi"]
SHOW_LIMIT = None
USE_TEST_LIBRARY = False
test_library = {"Movies": "/home/mrderrf/test-library/movies", "TV": "/home/mrderrf/test-library/tv", "Youtube": "/home/mrderrf/test-library/youtube"}
real_library = {"Movies": "/mnt/nas/movies", "TV": "/mnt/nas/tv", "Youtube": "/mnt/nas/youtube"}
if USE_TEST_LIBRARY:
    library = test_library
else:
    library = real_library
for kind, path in library.items():
    print(f"{kind}: {path}")
    if Path(path).exists() == False:
        print(f"{kind}: folder not found at {path}")
        continue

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
