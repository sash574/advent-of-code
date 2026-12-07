# Advent of Code 2026 - Puzzle Day 3

## read input file into list
with open('input_day3.txt', 'r') as file:
    forest_map = file.read().splitlines()

print(f'Input Text: {type(forest_map), forest_map}')

## algorithm for part 1

'''
idea: 
- write a function to identify squares: 
    - get index of first hashtag
    - check for second hashtag in the same line and get index
    - check if there are hashtags at lines further down with the reversed indices (elem 1: 0,1; elem 2: 0,5; then elem 3: 5,1; elem 4: 5,5)
    - if yes: count square
    - keep first index, but move second index (iterate through entire row for second index)
    - replace trees in checked row to highlight that it was counted
    - move first index and repeat
'''

def square_counter_old(map, start_row=0, start_column=0):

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

    for r in range(row_count - 1):              # excluded last row (cannot contain any squares anymore)
        for c in range(col_count):
            if map[r][c] == '#':                                            # left upper corner element
                print(f'Upper Left Element: ({r}, {c})')
                for c2 in range(c+1, col_count, 1):
                    if map[r][c2] == '#':                                   # right upper corner element
                        print(f'Upper Right Element: ({r}, {c2})')      
                        if (map[c2][c] == '#' and map [c2][c2] == '#' and (r,c) != (c2,c)):     # left and right lower corner element; checked that same row is not used to built square
                            print(f'Lower Left Element: ({c2}, {c})')
                            print(f'Lower Right Element: ({c2}, {c2})')
                            square_count += 1
                            print(f'Square Count: {square_count}')
        map[r] = map[r].replace('#', '.')                                   # replace trees in upper rows so that squares do not get counted twice
    return square_count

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

    for r in range(row_count - 1):              # excluded last row (cannot contain any squares anymore)
        for c in range(col_count):
            if map[r][c] == '#':                                            # left upper corner element
                print(f'Upper Left Element: ({r}, {c})')
                for c2 in range(c+1, col_count, 1):
                    if map[r][c2] == '#':                                   # right upper corner element
                        print(f'Upper Right Element: ({r}, {c2})')
                        dist = c2 - c
                        r_new = r + dist if (r+dist) < col_count else r     # if new row index does not fit dimensions, keep it as original row; will then stop the loop on the next line
                        if (map[r_new][c] == '#' and map [r_new][c2] == '#' and (r,c) != (r_new,c)):     # left and right lower corner element; checked that same row is not used to built square
                            print(f'Lower Left Element: ({c2}, {c})')
                            print(f'Lower Right Element: ({c2}, {c2})')
                            square_count += 1
                            print(f'Square Count: {square_count}')
                map[r] = map[r].replace('#', '.', 1)                                   # replace current tree so that squares does not get counted twice
    return square_count

square_count = square_counter(forest_map)

print(f'Solution Part 1: {square_count}')