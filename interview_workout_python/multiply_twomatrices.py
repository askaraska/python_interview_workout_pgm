'''import numpy as np
A = [[12,7,3],
     [4,5,6],
     [7,8,9]]

B = [[5,8,1,2],
     [6,7,3,0],
     [4,5,9,1]]

res = np.dot(A,B)
print(res)
for row in res:
    print(row)
'''

#using loop

x = [[1, 2],[3, 4]]
y = [[1, 2],[3, 4]]

result = [[0,0],[0,0]]
for i in range(len(x)):
    for j in range(len(y[0])):
        for k in range(len(y)):
            result[i][j] = result[i][j] + x[i][k] * y[k][j]
            print(result[i][j])
for row in result:
    print(row)