from PIL import Image

img = Image.open("ronaldo.webp") # image to actually modify and run the blur on
orig = img.copy() # just to get the pixel values

pixels = img.load()
orig_pixels = orig.load()

width, height = img.size # get the dimensions of the image

radius = 7 # radius for checking neighboring pixels, can change for blur intensity

for y in range(height):
	for x in range(width):
		total_r, total_g, total_b = 0, 0, 0
		count = 0

		# loop over neighbors with radius
		for dy in range(-radius, radius+1):
			for dx in range(-radius, radius+1):
				nx = x + dx
				ny = y + dy

				# handle pixels at edges of image
				if nx < 0 or nx >= width:
					nx = x
				if ny < 0 or ny >= height:
					ny = y

				r, g, b = orig_pixels[nx, ny]

				total_r += r
				total_g += g
				total_b += b

				count += 1

		# replace the pixels with the new blurred one
		pixels[x, y] = (total_r // count, total_g // count, total_b // count)

img.save("ronaldo_new_r1.webp")
img.show()
