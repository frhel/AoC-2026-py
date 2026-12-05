from functools import reduce
from itertools import product

import aoc


def parse(input):
	# split into array by whitespace and trim [] from each element
	return [element.strip("[]") for element in input.strip().split(" ")]

def apply_op(acc: int, button: str) -> int:
	match button:
		case "bksp":
			return acc // 10
		case "oct":
			return int(format(acc, "o"))
		case b if b.startswith("*"):
			return int(b[1:]) * acc
		case b if b.startswith("/"):
			return acc // int(b[1:])
		case b if "->" in b:
			return int(str(acc).replace(b[0], b[3]))
		case b if b.isdigit():
			return int(b) if acc == 0 else int(str(acc) + b)
		case _:
			return acc


def part1(input):
	found = set()
	for r in range(1, 4):
		for seq in product(input, repeat=r):
			acc = 0
			for button in seq:
				acc = apply_op(acc, button)
			found.add(acc)
	return sum(found)


def part2(input):
	seen = set()
	next = [0]
	while len(next) > 0:
		new_digits = []
		for button in input:
			for acc in next:
				tmp = apply_op(acc, button)
				if tmp < 10000 and tmp not in seen:
					seen.add(tmp)
					new_digits.append(tmp)
		next = new_digits
	return sum(seen)




EX1 = 4268
EX2 = 35332647


if __name__ == "__main__":
	aoc.main(parse, part1, part2, ex1=EX1, ex2=EX2)
