# # def merge_sort(a):
# #     if len(a)<=1:
# #         return a

# #     m=len(a)//2
# #     l=merge_sort(a[:m])
# #     r=merge_sort(a[m:])
# #     result=[]


# #     while l and r:
# #         if l[0]<=r[0]:
# #             result.append(l.pop(0))
# #         else:
# #             result.append(r.pop(0))

# #     return result+l+r

# # a=list(map(int,input("Enter elements:").split()))
# # print("Sorted:",a)

# def merge_sort(a):
#     if len(a)<=1:
#         return a

#     m=len(a)//2
#     l=merge_sort(a[:m])
#     r=merge_sort(a[m:])
#     result=[]

#     while l and r:
#         if l[0]<=r[0]:
#             result.append(l.pop(0))
#         else:
#             result.append(r.append(0))

#     result+l+r

# a = list(map(int, input ("Enter elements:").split()))
# print("Sorted",a)

# p=c=0
# def merge_Sort(a):
#     global p,c
#     if len(a)<=1:
#         return a
        
#     p += 1
#     m= len(a)//2
#     l=merge_Sort(a[m:])
#     r=merge_Sort(a[:m])
#     result=[]

#     while l and r:
#         c+=1
#         if l[0] <= r[0]:
#             result.append(l.pop(0))
#         else:
#             result.append(r.pop(0))

#     return result+l+r

# a=list(map(int,input("Enter elements:").split()))
# print("Sorted elements :",merge_Sort(a))
# print(p)
# print(c)

p=c=0
def merge_sort(a):
    global p,c
    if len(a)<=1:
        return a
    p+=1
    m=len(a)//2
    left=merge_sort(a[:m])
    right=merge_sort(a[m:])
    result=[]

    while left and right:
        c+=1
        if left[0]<= right[0]:
            result.append(left.pop(0))
        else:
            result.append(right.pop(0))

    return result + left + right

a=list(map(int , input("Enter Elements:").split()))
print("Sorted elements:",merge_sort(a))
print("Total Partition:",p)
print("Total Comparision:",c)
