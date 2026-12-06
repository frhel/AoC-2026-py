from itertools import product

import aoc


def parse(input):
	global ops
	ops = []
	# split into array by whitespace and trim [] from each element
	input = [element.strip("[]") for element in input.strip().split(" ")]
	for op in input:
		if op == "bksp":
			ops.append(lambda a: a // 10)
		elif op == "oct":
			ops.append(lambda a: int(format(a, "o")))
		elif op.startswith("*"):
			ops.append(lambda a, b=op: int(b[1:]) * a)
		elif op.startswith("/"):
			ops.append(lambda a, b=op: a // int(b[1:]))
		elif "->" in op:
			ops.append(lambda a, b=op: int(str(a).replace(b[0], b[3])))
		elif op.isdigit():
			ops.append(lambda a, b=op: int(b) if a == 0 else int(str(a) + b))
		else:
			ops.append(lambda a: a)
	return ops


def part1(ops):
	found = set()
	for r in range(1, 4):
		for seq in product(ops, repeat=r):
			acc = 0
			for op in seq:
				acc = op(acc)
			found.add(acc)
	return sum(found)

def part2(ops):
	seen = set()
	next = [0]
	while len(next) > 0:
		new_digits = []
		for op in ops:
			for acc in next:
				tmp = op(acc)
				if tmp < 10000 and tmp not in seen:
					seen.add(tmp)
					new_digits.append(tmp)
		next = new_digits
	return sum(seen)


EX1 = 4268
EX2 = 35332647

if __name__ == "__main__":
	aoc.main(parse, part1, part2, ex1=EX1, ex2=EX2)
