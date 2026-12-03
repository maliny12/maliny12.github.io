
from PIL import ImageFont, ImageDraw
import math
import matplotlib.image as mpimg

char = ["", ".", "-", "=", "*", "+", "#"]
char_set = len(char)

font_size = 26
font = ImageFont.truetype("DroidSansMono.ttf", font_size)

(font_width, _), _ = font.font.getsize("S")


