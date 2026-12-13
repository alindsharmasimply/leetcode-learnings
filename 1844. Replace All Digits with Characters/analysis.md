## 1. The Core Concept (What is this?)
    The concept is to just increment the alphabet by the digit given.

## 2. Architectural Trade-offs
* **Approach A:** We start from index 1 and the step size would be `2`.
* **Approach B:** 

## 3. Insights
* **Insight A:** The thing to notice here is the use of `list()` so that a string can be converted into a list.
* **Insight B:** Use `chr()` to convert an ASCII back to an alphabet. Time Complexity: O(n)

## 4. The Pitfall Log
* **Gotcha 1:** Do not use `split()` method to convert the string into a list.
* **Gotcha 2:** 

## 5. Deep-Dive References
* 