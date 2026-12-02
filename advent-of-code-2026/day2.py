# Advent of Code 2026 - Puzzle Day 2

## import tools
from itertools import pairwise

## read input file into list
with open('input_day2.txt', 'r') as file:
    program = file.read().strip()

print(f'Input Text: {type(program), program}')

## algortihm for part 1

    # way point order: red (r), orange (o), yellow (y), green (g), blue (b), violet (v)

dist_to_r = ['roygbv'.index(wp) for wp in program]

def total_dist(ind_dist):
    return sum((curr - pre) % 6 or 6 for pre, curr in pairwise([0] + ind_dist))

total_dist_rob = total_dist(dist_to_r)

print(f'Solution Part 1: {total_dist_rob}')

## algorithm for part 2

dist_to_r_rev = ['rvbgyo'.index(wp) for wp in program]

def total_dist_rev(ind_dist):
    return sum((pre - curr) % 6 or 6 for pre, curr in pairwise([0] + ind_dist))

total_dist_ordered = total_dist_rev(sorted(dist_to_r_rev)) 

print(f'Solution Part 2: {total_dist_ordered}')