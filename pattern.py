# square pattern
# n=5
# for r in range(n):
#     for c in range(n):
#         print("*", end=" ")
#     print()

# Hallow square pattern(space inside)
# n=5
# for r in range(n):
#     for c in range(n):
#         if r==0 or r==n-1 or c==0 or c==n-1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")t
#     print()

#increasing triangle pattern
# n=5
# for i in range(n):
#     for j in range(i+1):
#         print("*", end=" ")
#     print()

#decreasing triangle pattern
# n=6
# for i in range(n):
#     for j in range(n-i):
#         print("*", end=" ")
#     print()

#increasing pattern using numbers
# n=6
# num=0
# for i in range(n):
#     for j in range(1,i+1):
#         num+=1
#         print(num, end=" ")
#     print()

#pyramid pattern
# n=7
# for i in range(n):
#     for j in range(i,n):
#         print("", end=" ")
#     for k in range(i+1):
#         print("*", end=" ")
#     print()

#inverse pyramid pattern
# n=7
# for i in range(n):
#     for j in range(i):
#         print(" ",end="")
#     for k in range(n-i):
#         print("*",end=" ")
#     print()

#equilateral triangle pattern
# n=7
# for i in range(n):
#     for j in range(i,n):
#         print(" ", end=" ")
#     for k in range(i):
#         print("*", end=" ")
#     for l in range(i+1):
#         print("*",end=" ")
#     print()

#hallow equilateral triangle pattern
# n=7
# for i in range(n):
#     for j in range(i,n):
#         print(" ", end=" ")
#     for k in range(2*i+1):
#         if(k==0 or k==2*i or i==n-1):
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()