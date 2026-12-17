
n = [4,11,2,1,8,9,0]

def quicksort(n):
    if len(n)<=1:
        return n
    mid = len(n)//2
    middle = [x for x in n if x==n[mid]]
    left = [x for x in n if x<n[mid]]
    right = [x for x in n if x>n[mid]]
    return quicksort(left) + middle + quicksort(right)
print(f'исходный: {n}')
print(f'отсортированный: {quicksort(n)}')
