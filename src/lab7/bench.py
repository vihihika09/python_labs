from src.lab4.io_txt_csv import write_csv
import timeit
import random
from src.lab7.search import linear_search, binary_search,two_sum_brute,two_sum_fast
from src.lab7.sorting import bubble_sort,insertion_sort,selection_sort

 
 
def bench_sorts(n):
    rows_sort=[]
    nums=[random.randint(-1000,1000) for _ in range(n)]

    t = timeit.timeit(lambda: sorted(nums), number=1)
    rows_sort.append(("sorting", n , "sorted()",t))
    
    for fn in (bubble_sort,insertion_sort,selection_sort):
        if n>=100_000:
            rows_sort.append(("sorting", n , fn.__name__,'>60c'))
        else:
            t = timeit.timeit(lambda: fn(nums), number=1)
            rows_sort.append(("sorting", n , fn.__name__,t))
    return rows_sort


def bench_search():
    rows_search=[]
    nums=[random.randint(-100000,100000 ) for _ in range(100000)]
    target=[random.randint(-100000,100000) for _ in range(10000)]
    t1= timeit.timeit(lambda: [linear_search(nums,i) for i in target],number=1)
    rows_search.append(('search',100_000,'linear_search()',t1))
    
    t2=timeit.timeit(lambda: sorted(nums),number=1)
    sort_nums=sorted(nums)
    
    rows_search.append(('sort_binar',100000,'sorted()',t2))
    
    t3=timeit.timeit(lambda: [binary_search(sort_nums,i) for i in target],number=1)
    rows_search.append(('search_binar',100000,'binary_search()',t3))
    
    return rows_search


def bench_two_sum(n):
    rows=[]
    nums=[random.randint(-10000,10000) for _ in range (n)]
    i,j=random.sample(range(n),2)
    target=nums[i]+nums[j]
    
    t1=timeit.timeit(lambda: two_sum_brute(nums,target=target),number=1)
    rows.append(('search_sum',n,'two_sum_brute()',t1))
    t2=timeit.timeit(lambda: two_sum_fast(nums,target=target),number=1)
    rows.append(('search_sum',n,'two_sum_fast()',t2))
    
    return rows

if __name__=='__main__':
    random.seed(42)
    
    itogo=[]
    itogo+=bench_sorts(1000)+bench_sorts(10000)+bench_sorts(100000)+bench_search()+bench_two_sum(1000)+bench_two_sum(10000)
    
    write_csv(itogo,'data/lab7/bench.csv',('Тип',"n","Функция","Время"))
    
    len_cnt=0
    
    for tip,n,f,time in itogo:
        len_cnt=max(len_cnt,len(f))
    print(f"{'Тип':<13} | {'n':<7} | {'Функция':<{len_cnt}} | {'Время':<12}")
    print('-'*(41 + len_cnt))
        
    for tip,n,f,time in itogo:
        if isinstance(time,float):
            print(f'{tip:<13} | {n:<7} | {f:<{len_cnt}} | {time:<12.5f}')
        else:
            print(f'{tip:<13} | {n:<7} | {f:<{len_cnt}} | {time:<12}')
    
