import random
from src.lab7.sorting import bubble_sort, insertion_sort, selection_sort
from src.lab7.search import linear_search,binary_search,two_sum_brute,two_sum_fast

 
def check_sorting(fn, trials=100):
    """сравнивает fn(nums) со sorted(nums)"""
    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-100, 100) for _ in range(n)]
        original = list(nums)
        result = fn(nums)
        assert result == sorted(nums), f"{fn.__name__} ошиблась на {nums}: {result}"
        assert nums == original, f"{fn.__name__} изменила исходный список"
 
 
def check_search(trials=100):
    """сравнивает linear_search и binary_search с list.index"""
    for _ in range(trials):
        n=random.randint(0,50)
        nums=[random.randint(-100,100) for _ in range(n)]
        x=random.randint(-200,200)
        
        itog_my=linear_search(nums,x)
        
        try:
            italon=nums.index(x)
        except ValueError:
            italon=-1
        
        assert itog_my==italon, f"linear_search ошиблась в {nums}: {itog_my}"
        
        sort_nums=sorted(nums)
        itog_bi=binary_search(sort_nums,x)
        

        if itog_bi!=-1:
            assert sort_nums[itog_bi]==x, f"binary_search ошиблась в {nums}: {itog_bi}"
        else:
            try:
                italon=nums.index(x)
            except ValueError:
                italon=-1
            assert italon==itog_bi, f"binary_search ошиблась в {nums}: {itog_bi}"
        
        if sort_nums:
            assert sort_nums[binary_search(sort_nums, sort_nums[0])] == sort_nums[0]
            assert sort_nums[binary_search(sort_nums, sort_nums[-1])] == sort_nums[-1]
            assert binary_search(sort_nums, sort_nums[0] - 1) == -1
            assert binary_search(sort_nums, sort_nums[-1] + 1) == -1
    assert binary_search([], 5) == -1
    
    
    

def check_two_sum(trials=100):
    """ оба способа должны давать пару с нужной суммой или оба None"""
    for _ in range(trials):
        n=random.randint(0,50)
        nums=[random.randint(-100,100) for _ in range(n)]
        target=random.randint(-200,200)
        
        italon=two_sum_brute(nums,target)
        itog_fast=two_sum_fast(nums,target)
        
        if italon==None:
            assert itog_fast==None, f"two_sum_fast ошиблась на {nums}:{itog_fast}"
        else:
            assert itog_fast != None, f"Ошибка на {nums}, target={target}: эталон {italon}, а fast=None"
            i,j=itog_fast
            assert 0 <= i < j < len(nums), f"Неверные индексы {itog_fast} для {nums}"
            assert nums[i] + nums[j] == target, f"Неверная сумма для {itog_fast} в {nums}, target={target}"
            
    

if __name__ == "__main__":
    random.seed(42)
    cnt=0
    for fn in (bubble_sort, insertion_sort, selection_sort):
        check_sorting(fn)
        cnt+=100
    check_search()
    cnt+=100
    
    check_two_sum(trials=100)
    cnt+=100
    
    print(f"OK: {cnt} проверок")