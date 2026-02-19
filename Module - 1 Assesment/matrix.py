def input_matrix(rows, cols, matrix_number):
    print(f"\nEnter elements for Matrix {matrix_number}:")
    matrix = []

    for i in range(rows):
        row = []
        for j in range(cols):
            value = int(input(f"Enter element at position [{i+1}][{j+1}]: "))
            row.append(value)
        matrix.append(row)

    return matrix


def display_matrix(matrix, name):
    print(f"\n{name}:")
    for row in matrix:
        for element in row:
            print(element, end="\t")
        print()


def multiply_matrix(matrix1, matrix2, r1, c1, r2, c2):
    

    result = [[0 for _ in range(c2)] for _ in range(r1)]

    for i in range(r1):
        for j in range(c2):
            for k in range(c1):
                result[i][j] += matrix1[i][k] * matrix2[k][j]

    return result


while True:
    print("\n====== MATRIX MULTIPLICATION PROGRAM ======")

    
    r1 = int(input("Enter number of rows for Matrix 1: "))
    c1 = int(input("Enter number of columns for Matrix 1: "))

    r2 = int(input("Enter number of rows for Matrix 2: "))
    c2 = int(input("Enter number of columns for Matrix 2: "))


    if c1 != r2:
        print("\n Matrix multiplication not possible!")
        print("Number of columns of Matrix 1 must be equal to number of rows of Matrix 2.")
        continue

    matrix1 = input_matrix(r1, c1, 1)
    matrix2 = input_matrix(r2, c2, 2)

    display_matrix(matrix1, "Matrix 1")
    display_matrix(matrix2, "Matrix 2")

    result = multiply_matrix(matrix1, matrix2, r1, c1, r2, c2)
   
    display_matrix(result, "Final Result Matrix")
   
    choice = input("\nDo you want to multiply another matrix? (yes/no): ")
    if choice.lower() != "yes":
        print("\nProgram Ended Successfully ✅")
        break
