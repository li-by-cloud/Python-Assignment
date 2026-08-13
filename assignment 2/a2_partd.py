# copy over your a1_partd.py file here
#    Main Author(s): Anthony Yi
#    Main Reviewer(s): Ayush Parajuli



'''
Threshold numbers set for what causes an overflow for corner, side, and center.
'''
corner_overflow_threshold = 2
side_overflow_threshold = 3
center_overflow_threshold = 4

'''
Receives a 2D grid of numbers and provides a list of tuples for all positions that
will overflow.

Limitations: Only works on rectangular grids.
'''
def get_overflow_list(grid):
	overflow_list = [] # store the empty list 
	rows = len(grid) # number of rows in the grid
	columns = len(grid[0]) # number of columns in the grid by checking the length
	for row_index in range(len(grid)): #iterate each row for the grid 
		row = grid[row_index] #
		for column_index in range(len(row)): # iterate each column in the current row 
			column = row[column_index]
			if (get_cell_type((row_index, column_index), rows, columns) == "corner"
			and is_overflow(column, corner_overflow_threshold)):
				overflow_list.append((row_index, column_index))
			elif (get_cell_type((row_index, column_index), rows, columns) == "side"
		 	and is_overflow(column, side_overflow_threshold)):
				overflow_list.append((row_index, column_index))
			elif is_overflow(column, center_overflow_threshold):
				overflow_list.append((row_index, column_index))
	return None if overflow_list == [] else overflow_list

'''
Function determines based a given cell's coordinate tuple of (row, column) in relation
to the grid's num_rows and num_columns if the cell is of type "corner", "side", or 
"center" and returns this type as a string.
'''
def get_cell_type(coordinate, num_rows, num_columns):
	row = coordinate[0]
	column = coordinate[1]
	if (row == 0 or row == num_rows - 1) and (column == 0 or column == num_columns - 1):
		return "corner"
	elif (((row == 0 or row == num_rows - 1) and (column != 0 and column != num_columns -1))
	or ((row != 0 and row != num_rows - 1) and (column == 0 or column == num_columns -1))):
		return "side"
	return "center"

'''
Determines if a cell's value exceeds its maximum number of max_neighbours in which case
it is considered an overflow cell. Function returns boolean representing if the cell is
an overflow cell or not.
'''
def is_overflow(value, max_neighbours):
	return abs(value) >= max_neighbours

'''
Recursively executes overflow on a given grid and appends all intermediary grids to a_ queue.
Each intermediary grid represents a snapshot after one round of overflow. The funtion returns
the number of times an overflow occurs from the original grid.

Base cases return 0 (no overflow occurs) for:
1) No overflow cells on the grid
2) All cells are of the same sign(positive or negative)

Limitations: Assumes all overflow cells are of the same sign (positive or negative).
'''
def overflow(grid, a_queue):
	rows = len(grid)
	columns = len(grid[0])
	overflow_list = get_overflow_list(grid)
	if overflow_list == None:
		return 0
	elif not all_same_signs(grid):
		positive_overflow = is_positive(grid, overflow_list[0])
		for coordinate in overflow_list:
			row = coordinate[0]
			column = coordinate [1]
			num_overflow_neighbours = get_previous_overflow_count(coordinate, overflow_list)
			grid[row][column] = 0 + num_overflow_neighbours
			add_to_neighbours(grid, (row, column), rows, columns, positive_overflow)
		grid_cpy = []
		for row in grid:
			grid_cpy.append(row.copy())
		a_queue.enqueue(grid_cpy)
		return overflow(grid, a_queue) + 1
	return 0

'''
Checks all cells of a given grid to determine if they are all positive or all negative
(excluding zeros). Returns a boolean where True represents either the cells are all positive or
all negative and False represents a mix of positive and negative cells.
'''
def all_same_signs(grid):
	all_positive = True
	all_negative = True
	for row in grid:
		for column in row:
			if column > 0:
				all_negative = False
			elif column < 0:
				all_positive = False
	return all_positive or all_negative

'''
Determines if the value of a grid at a given coordinate is positive. The result is
returned as a boolean where True represent a positive value and False represents a
negative value.
'''
def is_positive(grid, coordinate):
	return grid[coordinate[0]][coordinate[1]] > 0

'''
Receives a tuple of a coordinate and a list of tuples representing coordinates of overflow cells.
The function checks if a previous adjacent cell (either to the left or directly above) has already
overflowed by checking if it is in parameter overflow_list and counts the number of times this has
occurred from 0 to 2. The number of previous overflow counts is then returned.
'''
def get_previous_overflow_count(coordinate, overflow_list):
	count = 0
	previous_row = coordinate[0] - 1
	previous_column = coordinate[1] - 1
	if previous_row >= 0 and (previous_row, coordinate[1]) in overflow_list:
		count += 1
	if previous_column >= 0 and (coordinate[0], previous_column) in overflow_list:
		count += 1
	return count

'''
Modifies a given grid at a given coordinate by adding 1 to its neighbours to 
achieve part of the overflow affect.

num_rows, and num_columns are used to check the boundaries of coordinates to only
modify neighbours within the grid.

positive_overflow is a boolean to determine if the resulting neighbours should be 
positive (True) or negative (False)
'''
def add_to_neighbours(grid, coordinate, num_rows, num_columns, positive_overflow):
	row = coordinate[0]
	column = coordinate[1]
	if row != 0:
		grid[row - 1][column]  = abs(grid[row - 1][column]) + 1
		if not positive_overflow:
			grid[row - 1][column] *= -1
	if row < num_rows - 1:
		grid[row + 1][column] = abs(grid[row + 1][column]) + 1
		if not positive_overflow:
			grid[row + 1][column] *= -1
	if column != 0:
		grid[row][column - 1] = abs(grid[row][column - 1]) + 1
		if not positive_overflow:
			grid[row][column - 1] *= -1
	if column < num_columns - 1:
		grid[row][column + 1] = abs(grid[row][column + 1]) + 1
		if not positive_overflow:
			grid[row][column + 1] *= -1