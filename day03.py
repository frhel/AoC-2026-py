import aoc


def parse(text):
	return [list(line) for line in text.splitlines()]

def grid_oob(grid, x, y):
	return (
		y < 0
		or y >= len(grid)
		or x < 0
		or x >= len(grid[y])
	)

def check_square(grid, x, y):
	found = []
	for idx, cell in enumerate(grid[y][x+1:], x + 1):
		if not grid_oob(grid, idx, y) and cell == "#":
			size = idx - x
			if (
				not grid_oob(grid, idx, y + size)
				and grid[y + size][idx] == "#"
				and grid[y + size][x] == "#"
			):
					# print(f"Found square at [({x},{y}),({idx},{y}),({x},{y+size}),({idx},{y+size})] of size {size}")
					found.append(size)
	return found


def part1(grid):
	count = 0
	for y in range(len(grid)):
		for x in range(len(grid[y])):
			if grid[y][x] == "#":
				count += len(check_square(grid, x, y)) or 0
	return count


def part2(grid):
	return 0


EX1 = 1
EX2 = 5


if __name__ == "__main__":
	aoc.main(parse, part1, part2, ex1=EX1, ex2=EX2)
