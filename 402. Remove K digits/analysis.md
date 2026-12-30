## 1. The Core Concept (What is this?)
    Use of stack to ensure that larger numbers are not included.

## 2. Architectural Trade-offs
* **Approach A:** First we need to iterate through the numbers. We maintain a stack and keep pushing it with the current number but before that we always ensure that we keep popping out the larger-than-the-current-number numbers from the stack. Finally, we just return the joined stack after stripping the leading zeroes.
* **Approach B:** 

## 3. Insights
* **Insight A:** Time Complexity: O(n); Space Complexity: O(n)
* **Insight B:** 

## 4. The Pitfall Log
* **Gotcha 1:** If k remains greater than 0 even after iterating through all the numbers then we need to remove the last k elements from the end of the stack.
* **Gotcha 2:** 

## 5. Deep-Dive References
* 