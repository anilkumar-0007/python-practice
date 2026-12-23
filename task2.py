# print even numbers and odd numbers from a list
# nums=[2,5,8,11,14,17,20]
# even=[]
# odd=[]
# for n in nums:
#      if(n%2==0):
#          even.append(n)
#      else:
#          odd.append(n)
# print("Even numbers are:", even)
# print("Odd numbers are:", odd)

#print positive numbers and negative or zeronumbers from a list
# nums=[-3,11,-7,5,9,-2,0,0,4,-1]
# positive=[]
# negative=[]
# zero=[]
# for n in nums:
#      if(n>0):
#          positive.append(n)
#      elif(n<0):
#          negative.append(n)
#      else:
#          zero.append(n)
# print("Positive numbers are:", positive)
# print("Negative numbers are:", negative)
# print("Zero numbers are:", zero)


#divisible by 5 from a list
# nums=[10,12,15,23,25,30]
# num=[]
# for i in nums:
#     if(i%5==0):
#         num.append(i)
# print(num)        

#greater than 10 from a list
# nums=[10,1,9,23,25,30,5]
# num=[]
# for i in nums:
#     if(i>10):
#         num.append(i)
# print(num) 


#square of even numbers from a list
# nums=[10,6,9,23,25,30,5]
# num=[]
# num1=[]
# for i in nums:
#     if(i%2==0):
#         num.append(i)      
# for j in num:
#     a=j*j
#     num1.append(a)
# print(num1)

#cube of odd numbers from a list
# nums=[1,2,3,4,5,6,7]
# num=[]
# num1=[]
# for i in nums:
#     if(i%2!=0):
#         num.append(i)      
# for j in num:
#     a=j*j*j
#     num1.append(a)
# print(num1)

#count odd numbers, even numbers from a list
# nums=[6,2,33,42,5,6,71]
# even_count=0
# odd_count=0
# for i in nums:
#     if(i%2==0):
#         even_count+=1
#     elif (i%2!=0):
#         odd_count+=1
# print("even count is:",even_count)
# print("odd count is:",odd_count)

#sum of even numbers, odd numbers from a list
# nums=[3,2,23,55,52,6,71,22]
# even_sum=0
# odd_sum=0
# for i in nums:
#     if(i%2==0):
#       even_sum+=i    
#     elif (i%2!=0):
#         odd_sum+=i      
# print("even numbers sum is:",even_sum)
# print("odd numbers sum is:",odd_sum)


#print pass and fail students from a list
# marks=[90,25,65,30,80,45]
# for i in marks:
#     if(i>=35):
#         print(i,"pass")
#     else:
#         print(i,"fail")

#print 1 to 100 prime  umbers
# for i in range(2,101):
#     count=0
#     for j in range(1,i+1):
#         if(i%j==0):
#             count+=1
#     if(count==2):
#         print(i)

#find the second largest number from a list
# nums =[10,25,5,40,30,40,15]
# largest=nums[0]
# second=0
# for j in nums:
#     if(j>largest):
#         largest=j
#     if(j>second and j<largest):
#         second=j
# print(second)

#find the duplicate numbers from a list
# nums =[5,10,40,15,40,30,40]
# for i in range(len(nums)):
#     for j in range(i+1,len(nums)):
#         if(nums[i]==nums[j]):
#             print(nums[i])

#checking armstrong number
# num=153
# power=len(str(num))
# total=0
# digit=num
# while(digit>0):
#     rem=digit%10
#     total=total+rem**power
#     digit=digit//10 
# if(total==num):
#     print("armstrong number")
# else:
#     print("not a armstrong number")

#print armstrong numbers from list
# nums=[153,123,370,245,407,1634]
# for i in range(len(nums)):
#     num=nums[i]
#     power=len(str(num))
#     total=0
#     digit=num
#     while(digit>0):
#         rem=digit%10
#         total=total+rem**power
#         digit=digit//10 
#     if(total==num):
#         print(num)
    