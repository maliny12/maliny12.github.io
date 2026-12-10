import sys
import time
from PIL import Image, ImageDraw, ImageFont
from ascii_magic import AsciiArt


columns = 100
font_size = 200

def load_frame(path):
    frames, durations = [], []
    with Image.open(path) as im:
        for n in range(im.n_frames):
            im.seek(n)
            frames.append(im.convert("RGB"))
            durations.append(im.info.get("duration", 100))
    return frames, durations

def frames_to_ascii(frames):
    return [
        AsciiArt.from_pillow_image(f).to_ascii(columns=columns, monochrome=True)
        for f in frames
    ]

def text_to_image(text, font):
    lines = text.splitlines()
    left, top, right, bottom = font.getbbox("M")
    char_w, line_h = right - left, int((bottom - top) * 1.3) or font_size
    w = char_w * max(len(l) for l in lines) + 10
    h = line_h * len(lines) + 10
    img = Image.new("RGB", (w, h), "black")
    draw = ImageDraw.Draw(img)
    for i, line in enumerate(lines):
        draw.text((5, 5 + i * line_h), line, fill="white", font=font)
    return img

def load_font():
    for name in ("DejaVuSansMono.ttf", "Consolas.ttf", "Menlo.ttc", "cour.ttf"):
        try:
            return ImageFont.truetype(name, font_size)
        except OSError:
            pass
    return ImageFont.load_default()

if __name__ == "__main__":
    frames, durations = load_frame("#Animerat #galaxy #universe.gif")
    ascii_frames = frames_to_ascii(frames)

    font = load_font()
    images = [text_to_image(a, font) for a in ascii_frames]

    images[0].save(
        "out.gif",
        save_all=True,
        append_images=images[1:],
        duration=durations,
        loop=0,
    )



