# With comments for others who might be learning and are looking for help.

import operator

import aoc

waypoints = "roygbv"

def parse(text):
	return text.strip()

def part1(program):
	# create a translation table that maps each waypoint to its index in the waypoints
	# string.
	T = bytes.maketrans(waypoints.encode(), bytes(range(len(waypoints))))

	# encode the program as bytes and translate it to the corresponding waypoint
	# indices. Prepend a 0 to the beginning of the program to account for the initial
	# position.
	ids = b"\x00" + program.encode().translate(T)

	# count the number of times we make a full cycle through the waypoints
	# multiply that by the number of waypoints for the total number of waypoints
	# visited per full cycle
	# then add the single remaining waypoint at the end of the program to get the total
	# number of waypoints visited.
	return len(waypoints) * sum(map(operator.le, ids[1:], ids)) + ids[-1]


def part2(program):

	# since the waypoints are cyclic, we can order them by their distance from the
	# first instruction in the program, and then reverse that order to get the optimal
	# path.
	optimized = [waypoints[0], *waypoints[:0:-1]]

	# the rest has already been solved by part 1, so we can just call part1 with the
	# new sorted program and return the result. Pass in a program that has been sorted
	# by the optimized order of unique instructions.
	return part1("".join(instr * program.count(instr) for instr in optimized))



EX1 = 21
EX2 = 33


if __name__ == "__main__":
	aoc.main(parse, part1, part2, ex1=EX1, ex2=EX2)
