import aoc


def parse(text):
	# split the input into a 2D array of characters
	return [list(line) for line in text.strip().splitlines()]


def walk_chunks(barcode):
	total_barcode_sizes	= 0
	chunk_size = 1

	valid = True

	while chunk_size < len(barcode):
		chunks = [barcode[i:i + chunk_size] for i in range(0, len(barcode), chunk_size)]

		key = chunks[0]
		valid = True
		for chunk in chunks[1:]:
			for i in range(len(chunk)):
				if key[i] == "?":
					key[i] = chunk[i]
				elif chunk[i] == "?":
					continue
				elif key[i] != chunk[i]:
					valid = False
					break

		if valid:
			total_barcode_sizes += chunk_size
			break

		chunk_size += 1

	if not valid:
		total_barcode_sizes += len(barcode)

	return total_barcode_sizes



def part1(barcodes):
	total_barcode_sizes = 0
	for barcode in barcodes:
		total_barcode_sizes += walk_chunks(barcode)

	return total_barcode_sizes

def part2(barcodes):
	# join all of the barcode arrays together into a single array of characters
	barcode = [char for barcode in barcodes for char in barcode]
	return walk_chunks(barcode)



EX1 = 31
EX2 = 16


if __name__ == "__main__":
	aoc.main(parse, part1, part2, ex1=EX1, ex2=EX2)
