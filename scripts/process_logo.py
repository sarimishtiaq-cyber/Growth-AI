"""Remove outer black background from logo PNG (flood-fill from edges)."""

from collections import deque
from pathlib import Path

from PIL import Image

SRC = Path(
    r"C:\Users\Prime Laptops\.cursor\projects\c-Users-Prime-Laptops-Desktop-GrowthAI\assets"
    r"\c__Users_Prime_Laptops_AppData_Roaming_Cursor_User_workspaceStorage_empty-window_images_"
    r"growth_pilot_ai_l0go-8b7b60a0-2905-41cf-88a5-547931514572.png"
)
OUT = Path(__file__).resolve().parent.parent / "assets" / "logo.png"
THRESHOLD = 35


def is_background(r: int, g: int, b: int) -> bool:
    return r <= THRESHOLD and g <= THRESHOLD and b <= THRESHOLD


def remove_outer_black(img: Image.Image) -> Image.Image:
    img = img.convert("RGBA")
    w, h = img.size
    px = img.load()
    visited: set[tuple[int, int]] = set()
    q: deque[tuple[int, int]] = deque()

    for x in range(w):
        q.append((x, 0))
        q.append((x, h - 1))
    for y in range(h):
        q.append((0, y))
        q.append((w - 1, y))

    while q:
        x, y = q.popleft()
        if x < 0 or x >= w or y < 0 or y >= h:
            continue
        if (x, y) in visited:
            continue
        r, g, b, a = px[x, y]
        if not is_background(r, g, b):
            continue
        visited.add((x, y))
        q.extend([(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)])

    for x, y in visited:
        r, g, b, _ = px[x, y]
        px[x, y] = (r, g, b, 0)

    return img


def main():
    if not SRC.exists():
        raise FileNotFoundError(f"Source logo not found: {SRC}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img = Image.open(SRC)
    img = remove_outer_black(img)
    img.save(OUT, "PNG", optimize=True)
    print(f"Saved transparent logo to {OUT}")


if __name__ == "__main__":
    main()
