from PIL import Image

im = Image.open('max_or_nothing_orig.png').convert('RGBA')
w, h = im.size
px = im.load()
n = 0
for y in range(h):
	for x in range(w):
			r, g, b, a = px[x, y]
					if min(r, g, b) > 200 and max(r, g, b) - min(r, g, b) < 12:
								px[x, y] = (0, 0, 0, 0)
											n += 1
											im.save('max_or_nothing.png')
											im.resize((600, round(600 * h / w))).save('max_or_nothing.webp')
											print(n)