import sys
import time
from PIL import Image, ImageDraw, ImageFont
from ascii_magic import AsciiArt


columns = 100
font_size = 100
width_ratio = 2.2
threshold = 100

def load_frame(path):
    frames, durations = [], []
    with Image.open(path) as im:
        for n in range(im.n_frames):
            im.seek(n)
            frames.append(im.convert("RGB"))
            durations.append(im.info.get("duration", 100))
    return frames, durations

def frame_to_ascii(frame):
    w, h = frame.size
    rows = max(1, int(h / w * columns / width_ratio))
    small = frame.resize((columns, rows)).convert("L")   # 0 (black) to 255 (white)
    lines = []
    for y in range(rows):
        line = "".join(
            "x" if small.getpixel((x, y)) > threshold else " "
            for x in range(columns)
        )
        lines.append(line)
    return "\n".join(lines)

def frames_to_ascii(frames):
    return [frame_to_ascii(f) for f in frames]

def text_to_image(text, font):
    lines = text.splitlines()
    left, top, right, bottom = font.getbbox("M")
    char_w, line_h = right - left, int((bottom - top) * 1.3) or font_size
    w = char_w * max(len(l) for l in lines) + 10
    h = line_h * len(lines) + 10
    img = Image.new("RGB", (w, h), "white")
    draw = ImageDraw.Draw(img)
    for i, line in enumerate(lines):
        draw.text((5, 5 + i * line_h), line, fill="#8797B0", font=font)
    return img

if __name__ == "__main__":
    frames, durations = load_frame("stars.gif")
    ascii_frames = frames_to_ascii(frames)

    font = ImageFont.truetype("DejaVuSansMono.ttf", font_size)
    images = [text_to_image(a, font) for a in ascii_frames]

    images[0].save(
        "stars_ascii.gif",
        save_all=True,
        append_images=images[1:],
        duration= [d * 1.5 for d in durations],
        loop=0,
    )



