import re

files = [
    "holiday.JPG", "scan.jpeg", "logo.png", "notes.txt", "clip.png.exe",
    "draft.pdf", "diagram.svg", "archive.tar.gz", "photo.jpg.bak",
]

image = re.compile(r"\.(?:jpe?g|png|gif|svg|webp)$", flags=re.IGNORECASE)
archive = re.compile(r"\.(?:zip|tar\.gz|tgz|7z)$")

print("images:  ", [f for f in files if image.search(f)])
print("archives:", [f for f in files if archive.search(f)])
print("other:   ", [f for f in files if not image.search(f) and not archive.search(f)])
