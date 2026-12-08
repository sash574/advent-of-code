# Advent of Code 2026 - Puzzle Day 3

## importing relevant packages and functions
from itertools import product

## algorithm for part 1

'''
idea: 
- write a function to identify squares: 
    - get index of first hashtag
    - check for second hashtag in the same line and get index
    - check if there are hashtags at lines further down with the same distance as between first and second hashtag
    - if yes: count square
    - keep first index, but move second index (iterate through entire row for second index)
    - replace trees in checked row to highlight that it was counted
    - move first index and repeat
'''

def square_counter(map, start_row=0, start_column=0):

    '''
    Function to check for squares in the map and count them.

    Function Arguments:
    - map: input list of string elements
    - start_row: define a starting position in the map along the x-axis
    - start_column: define a starting position in the map along the y-axis
    '''

    square_count = 0

    row_count = len(map)                        # number of rows in the map
    col_count = len(map[start_row])             # number of columns in the map

    for r in range(row_count - 1):              # excluded last row (cannot contain any squares anymore)
        for c in range(col_count):
            if map[r][c] == '#':                                            # left upper corner element
                # print(f'Upper Left Element: ({r}, {c})')
                for c2 in range(c+1, col_count, 1):
                    if map[r][c2] == '#':                                   # right upper corner element
                        # print(f'Upper Right Element: ({r}, {c2})')
                        dist = c2 - c
                        r_new = r + dist if (r+dist) < col_count else r     # if new row index does not fit dimensions, keep it as original row; will then stop the loop on the next line
                        if (map[r_new][c] == '#' and map [r_new][c2] == '#' and (r,c) != (r_new,c)):     # left and right lower corner element; checked that same row is not used to built square
                            # print(f'Lower Left Element: ({c2}, {c})')
                            # print(f'Lower Right Element: ({c2}, {c2})')
                            square_count += 1
                            # print(f'Square Count: {square_count}')
                map[r] = map[r].replace('#', '.', 1)                                   # replace current tree so that squares does not get counted twice
    return square_count

## solution part 1

    ## read input file into list
with open('testinput_day3.txt', 'r') as file:
    forest_map = file.read().splitlines()

print(f'Input Text: {type(forest_map), forest_map}')

    ## call function
square_count = square_counter(forest_map)

print(f'Solution Part 1: {square_count}')

## algorithm for part 2

'''
idea: 
- write a function to identify rotated squares: 
    - get index of first hashtag
    - find next hashtag in the grid
    - calculate distance as steps along the columns + steps along the rows (total_steps)
    - calculate position of third and fourth element using the row & column steps, respectively; check whethere there is a hashtag there 
    - check if distance between third and fourth hashtag equals number of total_steps
    - if all yes: count square
    - replace first hashtag
    - move first index and repeat
'''

def rotated_square_counter(map, start_row=0, start_column=0):

    '''
    Function to check for squares in the map and count them.

    Function Arguments:
    - map: input list of string elements
    - start_row: define a starting position in the map along the x-axis
    - start_column: define a starting position in the map along the y-axis
    '''

    square_count = 0

    row_count = len(map)
    col_count = len(map[start_row])

    for r in range(row_count - 1):
        for c in range(col_count):
            if map[r][c] == '#':                                                                        # first element
                print(f'\n---- First Element: ({r}, {c}) ----')

                # iterate through remaining matrix (all rows, all columns)
                for r2 in range(row_count):
                    for c2 in range(col_count):
                        if (map[r2][c2] == '#' and (r,c) != (r2,c2)):                                   # second element
                            print(f'Second Element: ({r2}, {c2})')
                            r_steps = abs(r2 - r)
                            c_steps = abs(c2 - c)
                            total_steps = r_steps + c_steps
                            # print(f'Total Distance Between Elements: {total_steps}')

                            r3, c3 = (r + c_steps, c - r_steps) if (0 <= r+c_steps < row_count and 0 <= c-r_steps < col_count) else (r,c)
                            r4, c4 = (r2 + c_steps, c2 - r_steps) if (0 <= r2+c_steps < row_count and 0 <= c2-r_steps < col_count) else (r2,c2)

                            '''
                            third_elem = map[r3][c3]                                                    # third elem = first elem + step combo
                            print(f'Third Element: ({r3}, {c3})')
                            fourth_elem = map[r4][c4]                                                   # fourth elem = second elem + step combo
                            print(f'Fourth Element: ({r4}, {c4})')
                            '''

                            dist_34_elem = abs(r4 - r3) + abs(c4 - c3)
                            # print(f'Dist. 3. and 4. Element: {dist_34_elem}')
                            
                            # check conditions (third + fourth elem. have to be a tree + their distance has to be the same as total_steps + no duplicates)
                            if (map[r3][c3] == '#' and map[r4][c4] == '#' and dist_34_elem == total_steps and (r,c) != (r3,c3) and (r,c) != (r2,c2) and (r,c) != (r4,c4) and (r2,c2) != (r3,c3) and (r2,c2) != (r4,c4) and (r3,c3) != (r4, c4)):
                                third_elem = map[r3][c3]                                                    # third elem = first elem + step combo
                                print(f'Third Element: ({r3}, {c3})')
                                fourth_elem = map[r4][c4]                                                   # fourth elem = second elem + step combo
                                print(f'Fourth Element: ({r4}, {c4})')
                                square_count += 1
                                print(f'-- Square Count: {square_count} --\n')
                            
                map[r] = map[r].replace('#', '.', 1)

    return square_count

## solution part 2

    ## reload data
with open('testinput_day3.txt', 'r') as file:
    forest_map = file.read().splitlines()

print(f'Input Text: {type(forest_map), forest_map}')

    ## call function
rot_square_count = rotated_square_counter(forest_map)

print(f'Solution Part 2: {rot_square_count}')