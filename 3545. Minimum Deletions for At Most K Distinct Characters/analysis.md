## 1. The Core Concept (What is this?)
    Just a dictionary of the character count is needed.

## 2. Architectural Trade-offs
* **Approach A:** We need to obtain a sorted list of the count values from the dictionary. If the number of unique characters is less than `k` then just return 0 but otherwise we need to iteratively sum up the initial values of the sorted array till `len(counts) - k`.
* **Approach B:** 

## 3. Insights
* **Insight A:** Time Complexity: O(n) and Space Complexity: O(26)
* **Insight B:** 

## 4. The Pitfall Log
* **Gotcha 1:** 
* **Gotcha 2:** 

## 5. Deep-Dive References
* 