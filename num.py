import numpy as np
a= np.array([[1,3,5,6],[1,9,0,3]])
print(a)
print(a[1,1])
print(a[0, :])  #for row
print(a[:,0]) # for col
z=np.zeros((1,5,7))  # 1= block,5=row,7=coloums
print(z)
b=np.full((2,2),99)
print(b)


arr=np.array([[1,2,3],[1,2,3],[1,2,3]])
ar=arr.reshape(3,3)
print(ar)


p=arr.flatten()
print("Flanted",p)