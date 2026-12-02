from collections import Counter

import aoc

waypoints = "roygbv"

def parse(text):
	return text.strip()

# define a function to calculate the distance of a unique instruction from the last index found in the program, wrapping around the waypoints list as necessary
def dist(curr_instr, curr_waypoint):
	return (waypoints.index(curr_instr) - waypoints.index(curr_waypoint)) % len(waypoints) or len(waypoints)

def part1(program):
	# define a waypoint pointer to keep track of our location in the waypoints list
	curr_waypoint = waypoints[0]
	# define a count variable to keep track of the number of steps taken
	travel_distance = 0

	# loop through the program and update the distance travelled on every instruction
	for instr in program:
		# use the dist function to calculate the distance to current instruction
		travel_distance += dist(instr, curr_waypoint)
		# remember to set the current waypoint pointer to the recent instruction
		curr_waypoint = instr

	return travel_distance

def part2(program):
	# start by counting the frequency of each instruction in the program and creating a set of unique instructions
	instr_freq = Counter(program)
	unique = set(instr_freq) # .keys() is implied

	# Save a sorted list of unique instructions to use for creating a new sorted program later.
	sorted_unique = []

	# keep track of the last index found in the program to calculate the length of the next instruction relative to it
	curr_waypoint = waypoints[0]

	# Loop through the set of unique instructions until all unique instructions have been processed in length order from longest to shortest.
	while unique:
		# Find the longest instruction in the set of unique instructions by using the dist function as the key for the max function.
		longest_instr: str = max(unique, key=lambda u: dist(u, curr_waypoint))

		# Append the longest instruction to the sorted list and remove it from the set of unique instructions, then update the last index found in the program to the index of the longest instruction.
		sorted_unique.append(longest_instr)
		unique.remove(longest_instr)
		curr_waypoint = longest_instr

	# Populate a new program using the old program entries, sorting by the order of the unique instructions found above.
	sorted_program = []
	for instr in sorted_unique:
		sorted_program.extend(instr * instr_freq[instr])
		# extend(...) appends all elements in its argument to the list
		# by multiplying the instruction by its frequency in the original program, we can add all instances of that instruction to the new sorted program by passing the result to extend(...), eg. sorted_program.extend(v * 4) will add 'vvvv' to the new sorted program if v appears 4 times in the original program.

	# the rest has already been solved by part 1, so we can just call part1 with the new sorted program and return the result.
	return part1(sorted_program)


EX1 = 21
EX2 = 33


if __name__ == "__main__":
	aoc.main(parse, part1, part2, ex1=EX1, ex2=EX2)
