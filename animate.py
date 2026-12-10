import sys
import time
from PIL import Image, ImageSequence
from ascii_magic import AsciiArt
import imageio

def load_frame(path):
    frames = []
    with Image.open(path) as im:
        for n in range(im.n_frames):
            im.seek(n)
            frames.append(im.copy())
    return frames

def frames_to_ascii(frames):
    ascii_frames = []
    for f in frames:
        ascii_frame = AsciiArt\
            .from_pillow_image(f).to_ascii()
        
        ascii_frames.append(ascii_frame)
    return ascii_frames

if __name__ == "__main__":
    frames = load_frame("#Animerat #galaxy #universe.gif")
    ascii_frames = frames_to_ascii(frames)

    imageio.mimsave('out.gif', ascii_frames)



