import aoc


def parse(text):
	# split the input into a 2D array of characters
	return text.strip().splitlines()


def colour_repeats(idx, barcode, sequence_size):
	"""
	Checks if the sequence at the given index repeats in the barcode.
	"""
	pinned_colour = None
	for i in range(idx, len(barcode), sequence_size):
		if barcode[i] == "?": continue
		if pinned_colour == None: pinned_colour = barcode[i]
		elif barcode[i] != pinned_colour: return False
	return True


def is_sequence(barcode, sequence_size):
	"""
	Checks if the barcode is a sequence of the given size.
	"""
	for i in range(sequence_size):
		if not colour_repeats(i, barcode, sequence_size):
			return False
	return True


def find_sequence(barcode):
	"""
	Finds the size of the sequence in the barcode.
	"""
	for sequence_size in range(1, len(barcode)):
		if is_sequence(barcode, sequence_size):
			return sequence_size

	return len(barcode)


def part1(barcodes):
	"""
	Finds the sum of the sizes of the sequences in the barcodes.
	"""
	return sum(find_sequence(barcode) for barcode in barcodes)

def part2(barcodes):
	"""
	Finds the size of the sequence in the concatenated barcodes.
	"""
	return find_sequence("".join(barcodes))



EX1 = 31
EX2 = 16


if __name__ == "__main__":
	aoc.main(parse, part1, part2, ex1=EX1, ex2=EX2)
