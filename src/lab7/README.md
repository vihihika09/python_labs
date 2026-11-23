# ЛР7 — Поиск, сортировка и измерение времени
## Задание A: Модуль `src/lab07/search.py` с функциями поиска
### `linear_search(nums, x)`:
Cложность алгоритма **_O(n)_**

```python 
def linear_search(nums, x):
    """Индекс первого вхождения x или -1.
 
    linear_search([4, 2, 7, 2], 2) -> 1
    linear_search([4, 2, 7, 2], 9) -> -1
    linear_search([], 1) -> -1
    """
    for i in range(len(nums)):
        if nums[i]==x:
            return i
    return -1
```
---
### `binary_search(sorted_nums, x)`:
Сложность алгоритма: **_O(log n)_** (из-за **mid=(lo+hi)//2** уменьшается в двое на каждом шаге)
```python 
def binary_search(sorted_nums, x):
    """Индекс x в отсортированном по возрастанию списке или -1.
    На неотсортированном списке результат не определён.
 
    binary_search([1, 3, 5, 7], 5) -> 2
    binary_search([1, 3, 5, 7], 4) -> -1
    binary_search([5], 5) -> 0
    binary_search([], 5) -> -1
    """
    lo=0
    hi=len(sorted_nums)-1
    while lo<=hi:
        mid=(lo+hi)//2
        if sorted_nums[mid]<x:
            lo=mid+1
        elif sorted_nums[mid]>x:
            hi=mid-1
        elif sorted_nums[mid]==x:
            return mid
    return -1
```
---
### `two_sum_brute(nums, target)`:
Сложность алгоритма: **_O(n*n)_** из-за двух вложенных циклов
```python 
def two_sum_brute(nums, target):
    """Пара индексов (i, j), i < j, nums[i] + nums[j] == target, или None.
 
    two_sum_brute([2, 7, 11, 15], 9) -> (0, 1)
    two_sum_brute([1, 2], 10) -> None
    """
    for i in range(len(nums)-1):
        for j in range(i+1,len(nums)):
            if nums[i]+nums[j]==target:
                return (i,j)
    return None
```
---
### `two_sum_fast(nums, target)`:
Сложность алгоритма: **_O(n)_** 
```python 
def two_sum_fast(nums, target):
    """То же, что two_sum_brute, но за один проход со словарём."""
    slovar={}
    for i, num in enumerate(nums):
        nedostatok=target-num
        if nedostatok in slovar:
            return slovar[nedostatok],i
        slovar[num]=i
    return None
```



## Задание В: Модуль `src/lab07/search.py` с функциями поиска

### `bubble_sort(nums)`:
Сложность алгоритма: **_O(n*n)_** при неотсортированном списке 
```python 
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
```
---
### `insertion_sort(nums)`:
Сложность алгоритма: **_O(n*n)_** (так как while вложен в цикл for)
```python 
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
```
---
### `selection_sort(nums)`:
Сложность алгоритма: **_O(n*n)_** (так как 2 вложенных цикла for)
```python 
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
```

## Задание С: Модуль `src/lab07/check.py` Проверка против эталона на случайных данных: 
### **Необходимые импорты**:
``` python
import random
from src.lab7.sorting import bubble_sort, insertion_sort, selection_sort
from src.lab7.search import linear_search,binary_search,two_sum_brute,two_sum_fast
```
---
### `check_sorting(fn, trials=100)`:
Генерирует рандомные числа от -100 до 100 длиной от 0 до 50. Создает из низ список и сравнивает результаты работы эталона python sorted() с bubble_sort / insertion_sort / selection_sort
```python 
def check_sorting(fn, trials=100):
    """сравнивает fn(nums) со sorted(nums)"""
    for _ in range(trials):
        n = random.randint(0, 50)
        nums = [random.randint(-100, 100) for _ in range(n)]
        original = list(nums)
        result = fn(nums)
        assert result == sorted(nums), f"{fn.__name__} ошиблась на {nums}: {result}"
        assert nums == original, f"{fn.__name__} изменила исходный список"
```
---
### `check_search(trials=100):`
Генерирует рандомные числа от -100 до 100 длиной от 0 до 50. Создает из низ список и сравнивает результаты работы эталона python list.index с linear_search(). Для binary_search() сортирует список отдельно, и так же сравнивает с list.index
```python 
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
```
---
### `check_two_sum(trials=100):`
Генерирует target от -200 до 200 и рандомные числа от -100 до 100 длиной от 0 до 50. Создает из низ список и сравнивает результаты работы функций two_sum_brute() и two_sum_fast().
```python 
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
```

### Запуск:
```python 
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
```
#### Результат в терминале 
![](../../images/lab07/check.png) 
---


 
## Задание D: Модуль `src/lab07/bench.py` Замеры через timeit и таблица результатов:
#### Impots
```python
from src.lab4.io_txt_csv import write_csv
import timeit
import random
from src.lab7.search import linear_search, binary_search,two_sum_brute,two_sum_fast
from src.lab7.sorting import bubble_sort,insertion_sort,selection_sort
```
---
### bench_sorts(n):
Замеряет время sorted() и трёх моих сортировок на списках размером 1_000, 10_000 и 100_000 элементов. Для 100_000 элементов написанные сортировки не запускает (т.к. слишком долго) —> ">60".
```python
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
```
---
### `bench_search():`
Генерирует числа для списка и target. Замеряет время sorted() для бинарной сортировки, linear_search() и binary_search() на списках размером 100_000 элементов.
```python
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
```
---
### `bench_two_sum(n):`
Генерирует числа для списка, и неповторяющиеся i и j. Замеряет время two_sum_brute() и two_sum_fast() на списках размером 1000 и 10000 элементов.
```python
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
```
---
### if __name__=='__main__':

Собирает результаты всех бенчмарков, сохраняет их в CSV и печатает выровненную таблицу в терминал.
```python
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
```
---
#### Вывод в терминале
![](../../images/lab07/вывод_точно_терминал.png)
---
#### Данные в CSV
![](../../images/lab07/вывод_терминал.png)
---
### Ответы на контрольные вопросы ЛР7
- Разная скокрость замедления у пузырька и sorted() происходит из-за их разной сложности алгориитмов.
    - Пузырек O(n*n)-> время должно было вырасти ровно в 100 раз, но на практике время выросло более чем в 300 раз из-за одиночного замера (number=1), который на 32 секундах захватил фоновую нагрузку системы. 
    - Sorted() O(n*log n) отработало как надо:  время увеличилось примерно в 12.2  
  
- Без предварительной сортировки в бинарном поиске очень велик шанс отбросить ту часть списка, где находится правильный ответ. Предварительная сортировка окупается при многочисленных поисковых запросах (время тратится на сортировку всего один раз, а затем тысячи запросов выполняются почти мгновенно)
  
- Модуль check.py выполнил 500 тестовых прогонов. Нашлась ошибка в check_search в binary_search: по ошибке сначала передавался неотсортированный список nums вместо sorted(nums), из-за чего бинарный поиск выдавал неверные индексы. Все было исправлено.