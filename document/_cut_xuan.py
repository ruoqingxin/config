import os
import uuid
from PIL import Image

src_dir = r"E:\NowChange\ItemChangeWorld\document\10_最终定位\符箓设计\玄阶符箓"
out_dir = r"E:\NowChange\ItemChangeWorld\assets\ui\texture\skillBattle\realm\talisman"
meta = """{
  "uuid": "%s",
  "importer": {
    "textureType": 2,
    "sRGB": true,
    "premultiplyAlpha": true
  }
}
"""


def spans(px, length, major, width, height):
    result = []
    start = None
    for index in range(length):
        count = 0
        other = height if major == "x" else width
        for step in range(0, other, 2):
            x, y = (index, step) if major == "x" else (step, index)
            if px[x, y][3] > 20:
                count += 1
        if count > 6 and start is None:
            start = index
        if count <= 6 and start is not None:
            if index - start > 30:
                result.append((start, index - 1))
            start = None
    if start is not None and length - start > 30:
        result.append((start, length - 1))
    return result


def main():
    files = sorted(name for name in os.listdir(src_dir) if name.lower().endswith(".png"))
    if len(files) != 2:
        raise SystemExit("源图不是两张：%s" % len(files))
    index = 1
    for name in files:
        image = Image.open(os.path.join(src_dir, name)).convert("RGBA")
        width, height = image.size
        pixels = image.load()
        cols = spans(pixels, width, "x", width, height)
        rows = spans(pixels, height, "y", width, height)
        if len(cols) != 4 or len(rows) != 3:
            raise SystemExit("%s 不是四列三行" % name)
        for row in rows:
            for col in cols:
                crop = image.crop((col[0], row[0], col[1] + 1, row[1] + 1))
                canvas = Image.new("RGBA", (296, 370), (0, 0, 0, 0))
                scale = min(296 / crop.size[0], 370 / crop.size[1])
                resized = crop.resize((max(1, round(crop.size[0] * scale)), max(1, round(crop.size[1] * scale))), Image.Resampling.LANCZOS)
                canvas.paste(resized, ((296 - resized.size[0]) // 2, (370 - resized.size[1]) // 2), resized)
                code = "X%03d" % index
                path = os.path.join(out_dir, code + ".png")
                canvas.save(path)
                with open(path + ".meta", "w", encoding="utf-8", newline="\n") as handle:
                    handle.write(meta % uuid.uuid4())
                index += 1
    if index != 25:
        raise SystemExit("切图数量异常：%s" % (index - 1))
    print("icons", index - 1)


if __name__ == "__main__":
    main()
