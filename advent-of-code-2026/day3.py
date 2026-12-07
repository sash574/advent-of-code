# Advent of Code 2026 - Puzzle Day 3

## importing relevant packages and functions
from itertools import combinations_with_replacement
from itertools import product

## read input file into list
with open('testinput_day3.txt', 'r') as file:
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

square_count = square_counter(forest_map)

print(f'Solution Part 1: {square_count}')

## algorithm for part 2

'''
idea: 
- write a function to identify rotated squares: 
    - get index of first hashtag
    - find next hashtag in the grid
    - calculate distance as steps along the columns + steps along the rows (total_steps); can you do this with vector norms and angles?
    - iterate through map with any combination of col steps + row steps that sums up to the total steps as the distance from the first element and the second element respectively and check whether there is a hashtag there (third and fourth hashtag, respectively)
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
            if map[r][c] == '#':                                                # first element
                print(f'First Element: ({r}, {c})')

                # iterate through remaining matrix (rows below, all columns)
                for r2 in range(row_count):
                    for c2 in range(col_count):
                        if (map[r2][c2] == '#' and (r,c) != (r2,c2)):                                   # second element
                            print(f'Second Element: ({r2}, {c2})')
                            r_steps = r2 - r
                            c_steps = c2 - c
                            total_steps = r_steps + c_steps
                            print(f'Total Distance Between Elements: {total_steps}')

                            step_comb = list(product(range(total_steps + 1), repeat=2))                         # all possible combinations of steps
                            print(f'All Step Comb.: {step_comb}')
                            filtered_step_comb = [pair for pair in step_comb if sum(pair) == total_steps]   # use only combinations that sum to total_steps
                            print(f'Filtered Step Comb.: {filtered_step_comb}')

                            # iterate through reachable grid points with combination of r_steps and c_steps; both from first element and from second element
                            for sc in filtered_step_comb:
                                print(sc)
                                rs, cs = sc                                                 # current row and column step

                                # calculate new coordinates of third and fourth point (within bounds of data)
                                r_new, c_new = (r + rs, c + cs) if (r+rs < row_count and c+cs < col_count) else (r,c)
                                print(r_new, c_new)

                                r2_new, c2_new = (r2 + rs, c2 + cs) if (r2+rs < row_count and c2+cs < col_count) else (r2, c2)
                                print(r2_new, c2_new)

                                third_elem = map[r_new][c_new]                              # third elem = first elem + step combo
                                print(f'Third Element: ({r_new}, {c_new})')
                                fourth_elem = map[r2_new][c2_new]                           # fourth elem = second elem + step combo
                                print(f'Fourth Element: ({r2_new}, {c2_new})')

                                dist_34_elem = abs(r2_new - r_new) + abs(c2_new - c_new)     # ATTENTION: this is not working!
                                print(f'Dist. 3. and 4. Element: {dist_34_elem}')

                                # check conditions (third + fourth elem. have to be a tree + their distance has to be the same as total_steps + cannot be the same as the first/second elem.)
                                if (third_elem == '#' and fourth_elem == '#' and dist_34_elem == total_steps and (r,c) != (r_new,c_new) and (r2,c2) != (r2_new, c2_new)):
                                    square_count += 1
                                    print(f'Square Count: {square_count}')

                                map[r] = map[r].replace('#', '.', 1)                                # replace current tree so that squares does not get counted twice
                    
    return square_count

    ## reload data
with open('testinput_day3.txt', 'r') as file:
    forest_map = file.read().splitlines()

print(f'Input Text: {type(forest_map), forest_map}')

rot_square_count = rotated_square_counter(forest_map)

print(f'Solution Part 2: {rot_square_count}')