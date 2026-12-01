## 1. The Core Concept (What is this?)
    The concept is about number counting.

## 2. Architectural Trade-offs
* **Approach A:** In order to find out the number of divisibles of a from 1 to x, we must do `x // a`. When we do this for all three numbers a, b, c then we also end up adding a few numbers multiple times which are just divisible by both (a,b) or (b,c) or (c,a). Hence we subtract those by using the LCMs of these. During this time we may also end up entirely deleting the number divisible by all (a, b, c). Hence we add that by using their LCM too.
    Then we search across `1` to `2 * (10**9)` using binary search and try to find out the first left-most occurrence where ugly >= n.
* **Approach B:** 

## 3. Insights
* **Insight A:** Time Complexity: O(Log(2 * 10**9)) and Space Complexity: O(1)
* **Insight B:** 

## 4. The Pitfall Log
* **Gotcha 1:** Try to understand the difference between an exact binary search and a leftmost binary search here.
* **Gotcha 2:** 

## 5. Deep-Dive References
* 