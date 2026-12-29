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
#             result.append(r.pop(0))

#     return result+l+r

# a=list(map(int,input("Enter elements:").split()))
# print("Sorted:",a)

def merge_sort(a):
    if len(a)<=1:
        return a

    m=len(a)//2
    l=merge_sort(a[:m])
    r=merge_sort(a[m:])
    result=[]

    while l and r:
        if l[0]<=r[0]:
            result.append(l.pop(0))
        else:
            result.append(r.append(0))

    result+l+r

a = list(map(int, input ("Enter elements:").split()))
print("Sorted",a)