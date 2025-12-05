#!/usr/bin/env python
# coding: utf-8

# In[1]:


def insert(nums:list[int], index:int, val:int):
    if index > 0 and index < len(nums):
        nums.append(0)
        for i in range(len(nums)-1,index,-1):
            nums[i] = nums[i-1]
        nums[index] = val
        return True
    else:
        return false
a=[1,2,3,4,5,6]
ind=3
valv=19
b=insert(a,ind,valv)
print(b)
print(a)


# In[2]:


def delete(nums:list[int],index:int):
    if index>0 and index <len(nums):
        for i in range(index,len(nums)-1):
            nums[i] = nums[i+1]
        nums.pop()
        return True
    else:
        return False
a=[1,2,3,4,5,6,7]
b=delete(a,3)
print(b)
print(a)


# In[3]:


def removeDuplicates(nums):
    if not nums:
        return 0
    j = 1
    for i in range(1, len(nums)):
        if nums[i] != nums[i-1]:
            nums[j] = nums[i]
            j += 1
    return j

nums = [0,1,1,1,2,2,2,3,3]
b = removeDuplicates(nums)
print(b)  # 4


# In[1]:


def BubbleSortarray(nums: list[int]):
    n = len(nums)
    for i in range(n-1):
        for j in range(n-i-1):
            if nums[j] > nums[j+1]:
                nums[j],nums[j+1] = nums[j+1],nums[j]
    return nums
n = [2,3,4,1,7,9,3,2,4]
m = BubbleSortarray(n)
print(m)
print(n)


# In[18]:


def selectarray(nums:list[int]):
    n=len(nums)
    for i in range(n-1):
        mis = i
        for j in range(i+1,n):
            if nums[mis]>nums[j]:
                mis = j
        if mis != i:
            nums[i], nums[mis] = nums[mis],nums[i] 
    return nums
n = [2,3,4,1,7,9,3,2,4]
m = selectarray(n)
print(m)


# In[20]:


def inesrtarray(nums:list[int]):
    n = len(nums)
    for i in range(1,n):
        j=i
        temp = nums[i]
        while j > 0 and nums[j-1]>temp:
            nums[j]=nums[j-1]
            j-=1
        nums[j] = temp
    return nums
n = [2,3,4,1,7,9,3,2,4]
m = inesrtarray(n)
print(m)


# In[32]:


def shellarray(nums:list[int]):
    size = len(nums)
    gap = size//2
    while gap>0:
        for i in range(gap,size):
            temp = nums[i]
            j=i
            while j>=gap and nums[j-gap]>temp:
                nums[j] = nums[j-gap]
                j -=gap
            nums[j] = temp
        gap//=2
    return nums
n = [2,3,4,1,7,9,3,2,4]
m = shellarray(n)
print(m)


# In[8]:


class Solution:
    def merge(left:list[int],right:list[int]):
        nums=[]
        i,j=0 
        while i < len(left) and j < len(right):
            if left[i]<=right[j]:
                nums.append(left[i])
                i+=1
            else:
                nums.append(right[j])
                j+=1
        while i < len(left):
            nums.append(left[i])
            i+=1
        while j < len(right):
            nums.append(right[j])
            j+=1
        return nums
    def mergesort(num:list[int]):
        if len(num)<=1:
            return num
        mid=len(num)//2
        leftnum = mergesort(num[0:mid])
        rightnum = mergesort(num[mid:])
        return merge(leftnum,rightnum)
    


# In[9]:


def middle(nums:list[int],target:int):
    left,right = 0,len(nums)
    while left < right:
        mid = left+(right-left)//2
        if nums[mid]< target:
            left = mid + 1
        else:
            right = mid
    return left if nums[left] == target else -1
num = [1,2,3,4,5,6,7,8,9,9,10]
b = middle(num,9)
print(b)


# In[10]:


def violencecheck(nums:list[int],val:int) -> list[int]:
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i]+nums[j] == val:
                return [i+1,j+1]
            return[-1,-1]

    


# In[11]:


def doublepoint(nums:list[int],val:int) -> list[int]:
    left,right = 0,len(nums)-1
    while left < right:
        if nums[left]+nums[right]<val:
            left+=1
        elif nums[left]+nums[right]>val:
            right-=1
        else:
            return [left+1,right+1]
        return[-1,-1]


# In[12]:


def fastslow(nums:list[int]):#需要review
    slow,fast = 0,1
    if len(nums) <=1:
        return len(nums)
    while fast < len(nums):
        if nums[slow]!=nums[fast]:
            slow+=1
            nums[slow]=nums[fast]
        fast+=1
    return slow+1          


# In[13]:


def intersection(nums1:list[int],nums2:list[int]) -> list[int]:#需要review
    left1=0
    left2=0
    res=[]
    nums1.sort()
    nums2.sort()
    while left1<len(nums1) and left2< len(nums2):
        if nums1[left1]==nums2[left2]:
            if not res and nums1[left] != res[-1]:
                res.append(nums1[left1])
            left1+=1
            left2+=1
        elif nums1[left1] > nums2[left2]:
            left2+=1
        elif nums1[left1] < nums2[left2]:
            left1+=1
    return res
    


# In[14]:


def window(nums:list[int],k:int,threshold:int):#需要review
    left=0
    right=0
    anc=0
    winsum = 0
    while right<len(nums):
        winsum+=nums[right]
        if right-left+1>=k:
            if winsum >=threshold*k:
                anc+=1
            winsum-=nums[left]
            left+=1
        right+=1
    return anc


# In[15]:


def varwindow(s:str) -> int:#需要review
    left = 0
    right = 0
    window = dict()
    ans = 0
    while right<len(nums):
        if s[right] not in window:
            window[s[right]] = 1
        else:
            window[s[right]] +=1
        while window[s[right]] > 1:
            window[s[left]] -= 1
            left+=1
        ans = max(ans,right-left+1)
        right+=1
    return ans


# In[ ]:




