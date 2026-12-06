
from math import isqrt

import aoc

SOLVED = []

def parse(input):
	return input.strip().splitlines()

def extract_uniques(input):
	return {n for line in input for n in line.replace("-", ",").split(",")}

def map_connections(input):
	connections = {}
	for line in input:
		node, *edges = line.replace(",", "-").split("-")
		for edge in edges:
			connections.setdefault(node, []).append(edge)
			connections.setdefault(edge, []).append(node)
	return connections

def get_cell_edges(loc, grid_size):
	x, y = loc % grid_size, loc // grid_size
	edges = []
	if x > 0:
		edges.append(loc - 1)
	if x < grid_size - 1:
		edges.append(loc + 1)
	if y > 0:
		edges.append(loc - grid_size)
	if y < grid_size - 1:
		edges.append(loc + grid_size)
	return edges


def can_place(id, loc, placed, grid, grid_size, connections):
	cell_edges = get_cell_edges(loc, grid_size)
	for edge in cell_edges:
		cell = grid[edge]
		if cell != "." and cell not in connections[id]:
			return False
	for cell in connections[id]:
		if cell in placed and placed[cell] not in cell_edges:
			return False
	return True

def solve_grid(grid, grid_size, connections, unique_ids):
	inserted = {}
	stack = [(0, grid, inserted)]

	while stack:
		loc, grid, inserted = stack.pop()
		if loc == len(grid):
			return grid

		cell_edges = get_cell_edges(loc, grid_size)

		for id in sorted(unique_ids):
			if (
				len(connections[id]) != len(cell_edges)
				or id in inserted
				or not can_place(id, loc, inserted, grid, grid_size, connections)
			):
				continue

			new_grid = grid[:]
			new_grid[loc] = id
			new_inserted = dict(inserted)
			new_inserted[id] = loc
			stack.append((loc + 1, new_grid, new_inserted))

	return None


def rotate_grid(grid):
	return [[row[i] for row in reversed(grid)] for i in range(len(grid[0]))]

def flip_grid(grid):
	return [list(reversed(row)) for row in grid]

def produce_offset(original, target):
	original_y, original_x = original
	target_y, target_x = target
	return target_x - original_x, target_y - original_y


def find_orientation(grid, targets):
	for _ in range(4):
		for _ in range(2):
			original = {
				id: find_id_position(grid, id)
				for id in targets
			}

			for id, target in targets.items():
				original_pos = original[id]
				offset = produce_offset(original_pos, target)

				if all(
					produce_offset(original[other_id], other_target) == offset
					for other_id, other_target in targets.items()
				):
					return (grid, offset)
			grid = flip_grid(grid)
		grid = rotate_grid(grid)
	return (None, None)

def find_id_position(grid, id):
	for y, row in enumerate(grid):
		for x, cell in enumerate(row):
			if cell == str(id):
				return (x, y)




def part1(input):
	global SOLVED
	unique_ids = extract_uniques(input)
	connections = map_connections(input)
	grid_size = isqrt(len(unique_ids))

	grid = list("." * len(unique_ids))

	SOLVED = solve_grid(grid, grid_size, connections, unique_ids)

	assert SOLVED is not None, "No solution found"
	return SOLVED[len(SOLVED) // 2]


def part2(_):
	assert SOLVED, "part1 must be run before part2"
	grid_size = isqrt(len(SOLVED))
	grid = [SOLVED[i:i + grid_size] for i in range(0, len(SOLVED), grid_size)]

	targets = {1: (47,30), 2: (29,59), 3: (56,35)}

	grid, offset = find_orientation(grid, targets)

	target = find_id_position(grid, 2026)
	assert target is not None and offset is not None
	target_with_offset = (target[0] + offset[1], target[1] + offset[0])
	return target_with_offset




EX1 = 6
EX2 = None


if __name__ == "__main__":
	aoc.main(parse, part1, part2, ex1=EX1, ex2=EX2)
