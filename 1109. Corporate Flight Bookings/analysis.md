## 1. The Core Concept (What is this?)
    The concept here is to use ON/OFF during a prefix array.

## 2. Architectural Trade-offs
* **Approach A:** Optimized approach where we add the `seats` on the beginning index and subtract the `seats` from the last + 1 index. This way when we build the prefix `ans` array, we add a certain number of seats till the point where they are supposed to be added and then switch them OFF at the last point. Beyond this point they don't get added.
* **Approach B:** Brute force approach where we ensure that first we traverse through the `bookings` array and then iterate from the beginning index to the ending index on the `ans` array for every booking while incrementing all such `ans` array indices.

## 3. Insights
* **Insight A:** Optimized approach: Time Complexity: O(m + n)
* **Insight B:** Brute Force: Time Complexity: O(m.n)

## 4. The Pitfall Log
* **Gotcha 1:** 
* **Gotcha 2:** 

## 5. Deep-Dive References
* 