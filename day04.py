import aoc


def parse(text):
	# split the input into a 2D array of characters
	return [list(line) for line in text.strip().splitlines()]


def find_sequence(barcode):

	for sequence_size in range(1, len(barcode)):
		for i in range(sequence_size):
			pinned_colour = None
			for j in range(i, len(barcode), sequence_size):
				if barcode[j] == "?":
					continue
				if pinned_colour == None:
					pinned_colour = barcode[j]
				elif barcode[j] != pinned_colour:
					break
			else:continue
			break
		else:return sequence_size

	return len(barcode)


def part1(barcodes):
	 return sum(find_sequence(barcode) for barcode in barcodes)

def part2(barcodes):
	return find_sequence([char for barcode in barcodes for char in barcode])



EX1 = 31
EX2 = 16


if __name__ == "__main__":
	aoc.main(parse, part1, part2, ex1=EX1, ex2=EX2)
