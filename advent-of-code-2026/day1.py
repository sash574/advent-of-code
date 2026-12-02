# Advent of Code 2026 - Puzzle Day 1

## read input file into list
with open('input_day1.txt', 'r') as file:
    input_list = file.read().splitlines()

## convert list to integer values

input_list_int = [int(i) for i in input_list]

print(f'Input Text: {type(input_list), input_list}')
print(f'Input Text Converted to Integer: {type(input_list), input_list}')

## algorithm for Part 1 (three most common IDs + multiply them together)

elem_count = {}

for elem in set(input_list_int):
    elem_count[elem] = input_list_int.count(elem)

elem_count_sorted =  dict(sorted(elem_count.items(), key=lambda x: x[1], reverse=True))

mult3mostcom = 1

for elem in list(elem_count_sorted)[:3]:
    mult3mostcom *= elem

print(f'Solution Part 1: {mult3mostcom}')

## algorithm for Part 2 (three least common IDs + multiply them together)

mult3leastcom = 1

for elem in list(elem_count_sorted)[-3:]:
    mult3leastcom *= elem

print(f'Solution Part 2: {mult3leastcom}')