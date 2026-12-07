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
        - check if there are hashtags at lines further down with the reversed indices (elem 1: 0,1; elem 2: 0,5; then elem 3: 5,1; elem 4: 5,5)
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

    square_count = 0

    # start_elem = map[start_row][start_column]
    # start_r = start_row
    # start_c = start_column

    # left_corner_up_ind = None
    # right_corner_up_ind = None

    row_count = len(map)                        # number of rows in the map
    col_count = len(map[start_row])             # number of columns in the map

    for r in range(row_count):
        for c in range(col_count):
            if map[r][c] == '#':                               # left upper corner element
                for c2 in range(c+1, col_count, 1):
                    if map[r][c2] == '#':                      # right upper corner element
                        if (map[c2][c] == '#' and map [c2][c2] == '#'):      # left and right lower corner element
                            square_count += 1
                            c += 1
                    else:
                        c+=1
            else:
                c += 1
    return square_count

square_count = square_counter(forest_map)

print(f'Solution Part 1: {square_count}')