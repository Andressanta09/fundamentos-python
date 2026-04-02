s = "1234"

def anagrams(s):
    if s == "":
        return [s]
    else:
        ans = []
        for w in anagrams(s[1:]):
            for pos in range(len(w) + 1):
                ans.append(w[:pos] + s[0] + w[pos:])
        return ans

#print(anagrams(s))

def recPower(a, n):
    if n == 0:
        return 1
    else:
        factor = recPower(a, n//2)
        if n % 2 == 0:
            return factor * factor
        else:
            return factor * factor * a

#print(recPower(5, 6))

def merge_sort(nums):
    if len(nums) > 1:
        mid = len(nums) // 2
        left_half = nums[:mid]
        right_half = nums[mid:]

        merge_sort(left_half)        
        merge_sort(right_half)

        i = j = k = 0
        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                nums[k] = left_half[i]
                i += 1

            else:
                nums[k] = right_half[j]
                j += 1
            k += 1
        while i < len(left_half):
            nums[k] = left_half[i]


n = 10

def loop_fib(n):    
    curr, prev = 1, 1    
    for i in range(n - 2):        
        curr, prev = curr + prev, curr    
    return curr

def fib(n):
    if n < 3:
        return 1    
    else:        
        return fib(n - 1) + fib(n - 2)
    
#print(loop_fib(n))
#print(fib(n))     

def move_tower(n, source, dest, temp):
    if n == 1:        
        print(f"Move disk from {source} to {dest}.")    
    else:        
        move_tower(n - 1, source, temp, dest)        
        move_tower(1, source, dest, temp)        
        move_tower(n - 1, temp, dest, source) 

def hanoi(n):    
    move_tower(n, "A", "C", "B")

print(hanoi(4))


