import aoc


def parse(input):
	instructions = {}
	for line in input.strip().splitlines():
		key, rest = line.split(" ", 1)
		instructions.setdefault(key, []).append(define_op(rest.split(" ")))
	return instructions


def define_op(instruction):
	if instruction[1] == "at":
		x, y = instruction[2].split(",")
		return ("assign", int(x), int(y))
	if instruction[2] == "from":
		x, y = instruction[1].split(",")
		return ("offset", int(x), int(y), instruction[3])
	return ("between", instruction[2], instruction[4])


def resolve(instructions, location, points):
	stack = [(location, False)]
	while stack:
		current, ready = stack.pop()
		if current in points:
			continue
		op = instructions[current][0]
		if op[0] == "assign":
			points[current] = (op[1], op[2])
		elif not ready:
			stack.append((current, True))
			for parent in op[1:] if op[0] == "between" else op[3:]:
				stack.append((parent, False))
		elif op[0] == "offset":
			x, y = points[op[3]]
			points[current] = (x + op[1], y + op[2])
		else:
			x1, y1 = points[op[1]]
			x2, y2 = points[op[2]]
			points[current] = ((x1 + x2) // 2, (y1 + y2) // 2)
	return points[location]


def make_equation(location, op):
	if op[0] == "assign":
		return {location: 1}, op[1], op[2]
	if op[0] == "offset":
		return {location: 1, op[3]: -1}, op[1], op[2]
	return {location: 2, op[1]: -1, op[2]: -1}, 0, 0


def solve(instructions):
	equations = []
	for location, ops in instructions.items():
		for op in ops:
			equations.append(make_equation(location, op))

	solved = {}
	found = []

	while equations:

		counts, moved_x, moved_y = equations.pop(0)

		location = next(iter(counts))
		step_count = counts.pop(location)
		missing = {}
		for place, share in counts.items():
			missing[place] = -share / step_count
		found.append((location, missing, moved_x / step_count, moved_y / step_count))

		for i in range(len(equations)):
			if location not in equations[i][0]:
				continue
			counts, moved_x, moved_y = equations[i]
			other_count = counts.pop(location)
			moved_x = moved_x - other_count * found[-1][2]
			moved_y = moved_y - other_count * found[-1][3]
			for place, share in missing.items():
				counts[place] = counts.get(place, 0) + other_count * share
			equations[i] = ({place: count for place, count in counts.items() if count}, moved_x, moved_y)

	for place, formula, total_x, total_y in reversed(found):
		for other, share in formula.items():
			other_x, other_y = solved.get(other, (0, 0))
			total_x += share * other_x
			total_y += share * other_y

		solved[place] = (round(total_x), round(total_y))
	return solved


def part1(instructions):
	x, y = resolve(instructions, "SHOVEL", {})
	return f"{x},{y}"


def part2(instructions):
	x, y = solve(instructions)["X"]
	return f"{x},{y}"


EX1 = "10185,13797"
EX2 = None


if __name__ == "__main__":
	aoc.main(parse, part1, part2, ex1=EX1, ex2=EX2)
