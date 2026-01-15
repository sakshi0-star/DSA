class Matrix:
    def __init__(self, arr):
        self.arr = arr

    def traverse(self):
        for row in self.arr:
            for val in row:
                print(val, end=" ")
            print()


matrix = Matrix([
    [1, 2, 3],
    [4, 5, 6],
    [8, 9, 0]
])

matrix.traverse()
