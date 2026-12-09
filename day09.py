import aoc

# each shape's four sides, top right bottom left; (0, 0) marks a side with no arm.
traces = {
	"|": ((0, -1), (0, 0), (0, 1), (0, 0)),
	"-": ((0, 0), (1, 0), (0, 0), (-1, 0)),
	"F": ((0, 0), (1, 0), (0, 1), (0, 0)),
	"7": ((0, 0), (0, 0), (0, 1), (-1, 0)),
	"L": ((0, -1), (1, 0), (0, 0), (0, 0)),
	"J": ((0, -1), (0, 0), (0, 0), (-1, 0)),
}

# score weight per shape.
print_times = {
	"|": 2,
	"-": 3,
	"F": 5,
	"7": 7,
	"L": 11,
	"J": 13,
}

# counts top, right, bottom, left
dirs = ((0, -1), (1, 0), (0, 1), (-1, 0))

# whether each side of the tile has a trace leaving it, so tiles can be compared side by side.
arms = {shape: tuple(arm != (0, 0) for arm in sides) for shape, sides in traces.items()}
arms["#"] = (False, False, False, False)

# fits[shape][side] is every shape the tile across that side could still be. The two
# arms have to agree about meeting, so a side with no arm also rules out a neighbour
# that points back at it.
fits = {
	shape: [{other for other in arms if arms[shape][side] == arms[other][(side + 2) % 4]} for side in range(4)]
	for shape in traces
}

def parse(input):
	return aoc.Grid(input.splitlines())

def step(p, d):
	return (p[0] + d[0], p[1] + d[1])

def cascade(dom, p, todo):
	"""Narrow p's candidates to the shapes some neighbour can answer, then queue its neighbours."""
	# a shape survives only if all four sides find an answering neighbour; off the board counts as "#".
	keep = {
		shape for shape in dom[p]
		if all(fits[shape][side] & dom.get(step(p, d), {"#"}) for side, d in enumerate(dirs))
	}
	if not keep:
		return False
	if keep != dom[p]:
		dom[p] = keep
		# only a neighbour that lost candidates can have changed, so requeue nothing else.
		todo.extend(n for n in (step(p, d) for d in dirs) if n in dom)
	return True

def cut(dom):
	"""Delete arms that would close a ring smaller than the whole board.

	An arm every remaining candidate agrees on is certainly in the loop, so walk those
	forced arms; a path whose two ends touch is a closed ring, and if it is short it
	cannot be the answer, which kills one arm at each end.
	"""
	# an arm every remaining candidate agrees on is certainly in the loop: those are the forced arms.
	adj = {p: [step(p, d) for side, d in enumerate(dirs) if all(arms[shape][side] for shape in dom[p])]
		for p in dom}
	todo, seen = [], set()
	for a in dom:
		if len(adj[a]) != 1 or a in seen:
			continue
		# walk a chain of forced arms from a dead end until it stops being a straight run.
		prev, b, path = a, adj[a][0], {a}
		while len(adj[b]) == 2:
			path.add(b)
			prev, b = b, adj[b][1] if adj[b][0] == prev else adj[b][0]
		seen |= path | {b}
		# ends touch, the chain is a closed ring; shorter than the board means it can't be
		# the answer, so kill one arm at each end and let the cascade rerun
		d = (b[0] - a[0], b[1] - a[1])
		if d in dirs and len(path) + 1 < len(dom):
			side = dirs.index(d)
			dom[a] = {shape for shape in dom[a] if not arms[shape][side]}
			dom[b] = {shape for shape in dom[b] if not arms[shape][(side + 2) % 4]}
			todo.extend(n for p in (a, b) for n in (step(p, d) for d in dirs) if n in dom)
	# anything still degree 2 that the walk never reached is a ring with no dead end:
	# either it is the whole loop, or it is a smaller one and the guess behind it is wrong.
	ring = [p for p in dom if len(adj[p]) == 2 and p not in seen]
	if ring:
		prev, b, size = ring[0], adj[ring[0]][0], 1
		while b != ring[0]:
			prev, b, size = b, adj[b][1] if adj[b][0] == prev else adj[b][0], size + 1
		if size != len(dom):
			return None
	return todo

def fill(dom, loop):
	"""Propagate to a fixpoint, cutting short rings; only branch when an arm is still in doubt."""
	dom = {p: set(candidates) for p, candidates in dom.items()}
	todo = list(dom)
	while True:
		# cascade until quiet, then let cut look for rings and feed the cuts back in.
		while todo:
			if not cascade(dom, todo.pop(), todo):
				return None
			if not todo and loop and (todo := cut(dom)) is None:
				return None
		# everything is settled, or part 1 is happy to skip the rest
		open_cells = [p for p in dom if len(dom[p]) > 1]
		if not loop or not open_cells:
			return dom
		# use sorted() to enforce that we always pick the branch with the fewest candidates
		p = min(open_cells, key=lambda q: len(dom[q]))
		for shape in sorted(dom[p]):
			# the dict union hands each attempt its own copy, so a dead branch leaves dom alone
			if (found := fill(dom | {p: {shape}}, loop)):
				return found
		return None

def filled(grid, loop):
	# "#" cells are never candidates, everything else starts with every shape, or the given one.
	dom = {(x, y): set(traces) if tile == "." else {tile}
		for y, row in enumerate(grid.rows) for x, tile in enumerate(row) if tile != "#"}
	dom = fill(dom, loop)
	# write the settled cells back, the rest stay "." for score() to ignore
	rows = list(grid.rows)
	for (x, y), shape in dom.items():
		if len(shape) == 1:
			rows[y] = rows[y][:x] + next(iter(shape)) + rows[y][x + 1:]
	return aoc.Grid(rows)

def one_loop(grid):
	cells = [(x, y) for y, row in enumerate(grid.rows) for x, c in enumerate(row) if c in traces]
	last, (x, y), walked = None, cells[0], 0
	while True:
		walked += 1
		# follow the arm we did not just arrive on
		ends = [(x + dirs[i][0], y + dirs[i][1]) for i, v in enumerate(traces[grid.rows[y][x]]) if v != (0, 0)]
		nxt = ends[0] if ends[1] == last else ends[1]
		last, (x, y) = (x, y), nxt
		if (x, y) == cells[0]:
			return walked == len(cells)

def score(grid):
	total = 0
	for y, row in enumerate(grid.rows):
		for x, tile in enumerate(row):
			if tile != "." and tile != "#":
				total += print_times[tile] * (1 + y + x * 1000)
	return total


def part1(grid):
	# cascade only: whatever it cannot settle stays ".", and score() skips those, which is
	# exactly what part 1 counts - the cells it can be sure of.
	final = score(filled(grid, False))
	assert final in (P1, EX1)
	return final

def part2(grid):
	# loop=True also cuts short rings and branches on the rest, so every cell settles.
	grid = filled(grid, True)
	assert one_loop(grid)
	final = score(grid)
	assert final in (P2, EX2)
	return final

EX1 = 1853455
EX2 = 2663193

P1 = 8026956382
P2 = 8673738992


if __name__ == "__main__":
	aoc.main(parse, part1, part2, ex1=EX1, ex2=EX2)
