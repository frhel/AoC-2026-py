from collections import Counter

import aoc

counted_ids = Counter()

def parse(text):
	global counted_ids
	ids = [int(line) for line in text.splitlines()]
	counted_ids = Counter(ids)


def part1(data):
	# find the top 3 numbers with the highest counts
	answer = 1
	for num, count in counted_ids.most_common(3):
		answer *= num
	return answer


def part2(data):
	# find the bottom 3 numbers with the highest counts
	answer = 1
	for num, count in counted_ids.most_common()[-3:]:
		answer *= num
	return answer


EX1 = 186276
EX2 = 193050


if __name__ == "__main__":
	aoc.main(parse, part1, part2, ex1=EX1, ex2=EX2)
