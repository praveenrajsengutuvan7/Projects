import numpy as np

def input_matrix(name):
    print(f"Enter size of {name} (rows columns): ", end="")
    rows, cols = map(int, input().split())
    print(f"Enter elements of {name} row-wise (space separated):")
    elements = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        if len(row) != cols:
            print(f"Expected {cols} values, got {len(row)}. Please re-enter the row.")
            row = list(map(float, input(f"Row {i+1}: ").split()))
        elements.append(row)
    return np.array(elements)

def print_matrix(mat, name):
    print(f"\n{name}:")
    for row in mat:
        print("  ", " ".join(f"{val:8.3f}" for val in row))

def main():
    print("=== Matrix Operations Tool ===")
    print("Enter two matrices, A and B.")
    matrix_a = input_matrix("A")
    matrix_b = input_matrix("B")
    
    while True:
        print("\nSelect operation:")
        print("1. Addition (A + B)")
        print("2. Subtraction (A - B)")
        print("3. Multiplication (A x B)")
        print("4. Transpose A")
        print("5. Transpose B")
        print("6. Determinant of A")
        print("7. Determinant of B")
        print("8. Exit")
        choice = input("Choice (1-8): ")
        
        if choice == "1":
            if matrix_a.shape == matrix_b.shape:
                result = np.add(matrix_a, matrix_b)
                print_matrix(result, "A + B")
            else:
                print("Error: Matrices must be the same shape for addition.")
        elif choice == "2":
            if matrix_a.shape == matrix_b.shape:
                result = np.subtract(matrix_a, matrix_b)
                print_matrix(result, "A - B")
            else:
                print("Error: Matrices must be the same shape for subtraction.")
        elif choice == "3":
            if matrix_a.shape[1] == matrix_b.shape[0]:
                result = np.dot(matrix_a, matrix_b)
                print_matrix(result, "A x B")
            else:
                print("Error: Columns of A must match rows of B for multiplication.")
        elif choice == "4":
            result = np.transpose(matrix_a)
            print_matrix(result, "Transpose of A")
        elif choice == "5":
            result = np.transpose(matrix_b)
            print_matrix(result, "Transpose of B")
        elif choice == "6":
            if matrix_a.shape[0] == matrix_a.shape[1]:
                det = np.linalg.det(matrix_a)
                print(f"\nDeterminant of A: {det:.3f}")
            else:
                print("Error: Matrix A must be square for determinant.")
        elif choice == "7":
            if matrix_b.shape[0] == matrix_b.shape[1]:
                det = np.linalg.det(matrix_b)
                print(f"\nDeterminant of B: {det:.3f}")
            else:
                print("Error: Matrix B must be square for determinant.")
        elif choice == "8":
            print("Exiting Matrix Operations Tool.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()