def bubble_sort(nums):
    """Новый список, отсортированный по возрастанию. Исходный не меняется.
 
    bubble_sort([3, 1, 2]) -> [1, 2, 3]
    bubble_sort([2, 2, 1]) -> [1, 2, 2]
    bubble_sort([]) -> []
    """
    pipl=nums.copy()
    for i in nums:
        for j in range(len(pipl)-1):
            if pipl[j]>pipl[j+1]:
                pipl[j],pipl[j+1]=pipl[j+1],pipl[j]
    return pipl


def insertion_sort(nums):
    """Новый список, отсортированный по возрастанию. Исходный не меняется."""
    
    pipl=nums.copy()
    for i in range(1,len(pipl)):
        karta=pipl[i]
        ind=i-1
        while ind>=0 and pipl[ind]>karta:
            pipl[ind+1]=pipl[ind]
            ind-=1
        pipl[ind+1]=karta
    return pipl    
 
 
 
def selection_sort(nums):
    """Новый список, отсортированный по возрастанию. Исходный не меняется."""
    pipl=nums.copy()
    
    for grani in range(len(pipl)-1):
        line=grani
        for j in range(line+1,len(pipl)):
            if pipl[j]<pipl[line]:
                line=j
        pipl[line],pipl[grani]=pipl[grani],pipl[line]
    return pipl
        

if __name__=="__main__":
    print(bubble_sort([88, 1, 55]))
    print(bubble_sort([4, 4, 1]))
    print(bubble_sort([]))

    print(insertion_sort([7, 15, 2]))
    print(insertion_sort([22, 22, 1]))
    print(insertion_sort([]))

    print(selection_sort([33, 1, 22]))
    print(selection_sort([2, 2, 1]))
    print(selection_sort([]))