# Advent of Code 2026 - Puzzle Day 3

## read input file into list
with open('input_day3.txt', 'r') as file:
    forest_map = file.read().splitlines()

print(f'Input Text: {type(forest_map), forest_map}')

## algorithm for part 1

'''
idea: 
- log positions of trees (#). if in the other lines (further down) there is also a tree, then keep it, otherwise delete it (replace with .)
- this cleans up the input text
- then write a function to identify squares: 
    - once you reach a hashtag: 
        - get index of first hashtag
        - check for second hashtag in the same line and get index
        - check if there are hashtags at lines further down with the reversed indices (elem 1: 0,0; elem 2: 0,5; then elem 3: 5,0; elem 4: 5,5)
        - if yes: count square
        - keep first index, but move second index (iterate through entire row for second index)
        - move first index and repeat
'''

def square_counter(map, start_row=0, start_column=0):

    '''
    Function to check for squares in the map and count them.

    Function Arguments:
    - map: input list of string elements
    - start_row: define a starting position in the map along the x-axis
    - start_column: define a startin position in the map along the y-axis
    '''

    start_elem = map[start_row][start_column]
    start_r = start_row
    start_c = start_column

    left_corner_up = None
    right_corner_up = None

    row_count = len(map)                        # number of rows in the map
    col_count = len(map[start_row])             # number of columns in the map

    print(start_elem, row_count, col_count)

    for r in range(row_count):
        # now I am iterating through each row; so the following will be done for each row
        for c in range(col_count):
            # now this will be done for every column; in combination with the row iteration means that it will be done for every element
            


    print(start_elem)

    return None

square_count = square_counter(forest_map)


print(f'Solution Part 1: {square_count}')