import sys, os
from pathlib import Path
from PIL import Image

EXTS = {'.jpg','.jpeg','.png','.bmp','.webp'}

def main(src, dst, width):
    src, dst = Path(src), Path(dst)
    dst.mkdir(parents=True, exist_ok=True)
    n = 0
    for f in src.iterdir():
        if f.suffix.lower() not in EXTS: continue
        img = Image.open(f)
        ratio = width / img.width
        new_size = (width, int(img.height * ratio))
        img.resize(new_size, Image.LANCZOS).save(dst / f.name)
        n += 1
        print(f"-> {f.name} {new_size}")
    print(f"Done. {n} images resized.")

if __name__ == '__main__':
    if len(sys.argv) != 4:
        print("Usage: python main.py <src> <dst> <width>"); sys.exit(1)
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]))