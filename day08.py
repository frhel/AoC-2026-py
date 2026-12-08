import math

import aoc


def parse(input):
	input =  input.strip().splitlines()
	params = {}
	params["seed"] = input[0].split(": ")[1]
	params["start"] = int(input[1].split(": ")[1])
	params["length"] = int(input[2].split(": ")[1])
	return params


def solve(params):
	seed, start, length = params["seed"], params["start"], params["length"]
	curr = 1
	deleted = 1
	while len(seed) < start+length:
		# grab curr characters from the start of the string, reverse them and append to the end of the string
		tmp = seed[1:]
		curr_str = seed[:curr][::-1]
		seed = tmp + curr_str
		curr += 1
		deleted += 1

	return seed[start-deleted:start+length-deleted]


def find_step(right, seed_len):
	left = right - seed_len + 1
	step = math.ceil((math.sqrt(8*left + 1) - 1) / 2)
	return step, seed_len + step*(step-1)//2

	### Original solution code, has been replaced with more efficient code above
	# count = 1
	# while seed_len <= right:
	# 	seed_len += count
	# 	count += 1
	# return count - 1, seed_len - (count - 1)

def find_smallest_string(params):
	seed, start, length = params["seed"], params["start"] - 1, params["length"]

	### Original solution code, has been replaced with more efficient code below
	# step, curr_len = 1, len(seed)
	# while curr_len < start+length:
	# 	curr_len += step
	# 	step += 1

	# Manually pull the password one step to the left before we start the search
	# And to pull the search time down by more about 1/3
	# step -= 1
	# curr_len -= step
	### [/original solution code]

	### [Replaced by]
	step, curr_len = find_step(start + length, len(seed))
	### [/Replaced by]

	left = 2*(step - 1) + curr_len - start - length + 1
	right = 2*(step - 1) + curr_len - start
	flip = 1

	while True:
		step, curr_len = find_step(right, len(seed))
		temp_l = 2*(step - 1) + curr_len - right
		temp_r = 2*(step - 1) + curr_len - left
		next_l_step = find_step(temp_l, len(seed))[0]
		next_r_step = find_step(temp_r, len(seed))[0]
		if next_l_step != next_r_step:
			# found
			break
		left = temp_l
		right = temp_r
		flip = not flip

	return left + 1, flip



def part1(params):
	return solve(params)


def part2(params):
	params["start"] += 100000000000000
	params["start"], flip = find_smallest_string(params)
	solution = solve(params)
	return solution if not flip else solution[::-1]


EX1 = "dceacbed"
EX2 = "edebcaac"


if __name__ == "__main__":
	aoc.main(parse, part1, part2, ex1=EX1, ex2=EX2)
