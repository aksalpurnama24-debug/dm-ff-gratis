#isi matrix 4x4
matrix = ([0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0])
for i in range(4):
    for j in range(4):
        if i == j:
            matrix[i][j]=i+1
        elif i<j:
            matrix[i][j]=j+1
        else:
            matrix[i][j]=0

for i in range(4):
    print(matrix[i])
