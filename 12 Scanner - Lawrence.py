def main():
    
    # Prompts user to enter sample number (1-3)
    sample_num = input('Enter the sample number (1-3): ')
    
    # Constructs string with file location for scan and tumor data
    directory = './sample' + str(sample_num)
    scan_filename = directory + '/scan.txt'
    tumor_filename = directory + '/tumor.txt'
    
    # Reads in scan and tumor data from file (list of strings)
    scan = open(scan_filename).read().splitlines() 
    tumor = open(tumor_filename).read().splitlines()      
    
    # Converts to 2D list / matrix of integers
    scan_matrix = get_grid(scan)
    tumor_matrix = get_grid(tumor)
    
    #Prints results for each orientation
    rotation = 0
    for i in range(4):
        print('Rotation', rotation, ':', scan_tumor(scan_matrix, tumor_matrix))
        tumor_matrix = rotate_grid(tumor_matrix)
        rotation += 90
    

'''
 This function will read in a set of lines and return
 a square 2D int array.
'''

def get_grid(lst):
    
    grid = []
    
    for num_string in lst:
        row = []
        for num in num_string:
            row.append(int(num))
        grid.append(row)
        
    return grid
 
 
    
'''
 This function takes the scan and tumor data as a 2D list/matrix
 and looks for a tumor for a particular orientation.
 It returns a string with the tumor location or 'No tumor detected'
 '''

def scan_tumor(scan, tumor):
    
    scan_rows = len(scan)
    scan_cols = len(scan[0])
    tumor_rows = len(tumor)
    tumor_cols = len(tumor[0])
    
    # Using row major order, the stopping row and col of top left corner
    stopping_row = scan_rows - tumor_rows
    stopping_col = scan_cols - tumor_cols
    
    for row in range(0, stopping_row+1):
        for col in range(0, stopping_col+1):
            
            # Extracts current sub matrix
            sub_matrix = []
            for i in range(tumor_rows):
                sub_matrix.append(scan[row+i][col:col+tumor_cols])
            
            # If sub matrix is equivalent to tumor, a possible tumor is found
            if sub_matrix == tumor:
                return "Possible tumor found at " + str(row) + ", " + str(col)
                
    return "No tumors detected"



'''
 This function converts a 2d int array into a 1D string
 array to make it easier to search.
 input/arguments:
     grid - the scanner
 output/returns:
     none
'''
def convert_to_string(grid):

    grid_str = []
    
    for row in grid:
        line = ''
        for col in row:
            line += str(col)
        grid_str.append(line)
            
    return grid_str


'''
This function takes a 2D array and rotates it 90 degrees
'''
def rotate_grid(grid):
    
    row_size = len(grid[0])
    for row in range(row_size // 2):
        for col in range(row, row_size-row-1):
            temp = grid[row][col]
            grid[row][col] = grid[row_size - 1 - col][row]
            grid[row_size-1-col][row] = grid[row_size - 1 - row][row_size - 1 - col]
            grid[row_size-1-row][row_size-1-col] = grid[col][row_size - 1 - row]
            grid[col][row_size-1-row] = temp
    return grid
            
    
main()
