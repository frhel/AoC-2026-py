# With comments for others who might be learning and are looking for help.

import aoc

# Define global variables to store the cells and cells_by_row
cells = set() # Using set allows to skip boundary checks when checking for squares
cells_by_row = {}

def parse(text):
	# Have to make sure that we are working against the global variables, otherwise
	# they will be local to this function
	global cells, cells_by_row
	cells_by_row = {} # Reset the cells_by_row dictionary for each new input

	# Split the input text into lines and convert each line into a list of characters
	split = [list(line) for line in text.splitlines()]

	# Create a set of only the cell coordinates that contain a "#". This allows for
	# quick lookups and skipping boundary checks when checking for squares.
	cells = {(x, y) for y in range(len(split)) for x in range (len(split[0])) if split[y][x] == "#"}

	# Create a dictionary that maps each row to a list of x-coordinates of the cells in
	# that row. This allows for quick lookups of the cells in a specific row when
	# checking for squares.
	for (nx, ny) in cells:
		# setdault is a check-and-set-if-not-exists operation. It checks if the key
		# exists, and if not, it sets it to the default value (in this case, an empty
		# list). Then it appends the x-coordinate to the list of x-coordinates for that
		# row.
		cells_by_row.setdefault(ny, []).append(nx)


def check_for_straight_squares_from_corner(x, y):
	# Count the amount of squares that can be formed from the cell at (x, y)
	found_squares = 0;

	# Find the top-right corner of the square by looking for cells in the same row that
	# are to the right of the current cell.
	for bx in cells_by_row[y]:
		# Skip cells that are to the left of or at the same position as the current
		# cell.
		if bx <= x:
			continue

		# The distance between the current cell and the top-right corner of the square
		# is the same as the distance between any other two corners of the
		# square(except diagonally opposite corners). Therefore, we can use this
		# distance to find the other two corners of the square.
		side_length = bx - x

		# Check for the bottom corners by the side length of the square. If both bottom
		# corners exist, then we have found a square.
		if (
			(bx, y + side_length) in cells
			and (x, y + side_length) in cells
		):
			found_squares += 1

	return found_squares


def check_for_any_squares_from_corner(x, y):
	# Count the amount of squares that can be formed from the cell at (x, y) with any
	# orientation
	found_squares = 0

	# In order to find the next corner to the right of the current cell, we need to
	# look for all cells that are to the right of the current cell in any row that is
	# at or below the current cell. We start by iterating through all rows that are at
	# or below the current cell.
	for row, xs in cells_by_row.items():
		# Skip rows that are above the current cell.
		if row < y:
			continue

		# We need to save the side length on the y-axis, because we will need it to
		# find the other two corners of the square.
		side_length_y = row - y

		# Now we can iterate through all cells in the current row that are to the right
		# of the current cell.
		for bx in xs:
			# Skip cells that are to the left of or at the same position as the current
			# cell.
			if bx <= x:
				continue

			# For every cell that is to the right of the current cell, we can calculate
			#  the side length on the x-axis.
			size_x = bx - x

			# Now we can use the side lengths on the x and y axes to find the other two
			# corners of the square. whose distances we can calculate using the side
			# lengths on the x and y axes. If both corners exist, then we have found a
			# square.
			# Corner #3 is calculated from Corner #2 (bx, row) of the square
			# Corner #4 is calculated from Corner #1 (x, y) of the square
			if (
				(bx - side_length_y, row + size_x) in cells
				and (x - side_length_y, y + size_x) in cells
			):
				found_squares += 1

	return found_squares



def part1(_):
	squares = 0

	# Check every "#"-cell for squares that can be formed with the cell acting as the
	# top-left corner of the square.
	# Use the cells set so we only ever iterate over cells with a "#"
	for cell in cells:
		x, y = cell
		squares += check_for_straight_squares_from_corner(x, y)
	return squares


def part2(_):
	squares = 0

	# Same as part1, but we call check_any_square instead of check_straight_square to
	# find squares in any orientation.
	for cell in cells:
		x, y = cell
		squares += check_for_any_squares_from_corner(x, y)
	return squares


EX1 = 1
EX2 = 5


if __name__ == "__main__":
	aoc.main(parse, part1, part2, ex1=EX1, ex2=EX2)
