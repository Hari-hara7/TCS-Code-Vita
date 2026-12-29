# 5. Two Pointers and Sliding Window

## Q82. Two Sum in a Sorted Array
**Approach:** Use two pointers, one at the beginning and one at the end.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {1, 2, 4, 6, 8, 9};
        int target = 10;
        int left = 0;
        int right = arr.length - 1;
        while (left < right) {
            int sum = arr[left] + arr[right];
            if (sum == target) {
                System.out.println(arr[left] + " " + arr[right]);
                return;
            } else if (sum < target) {
                left++;
            } else {
                right--;
            }
        }
        System.out.println("Pair not found");
    }
}
```
**Output:**
```text
1 9
```
**Time:** O(n)
**Space:** O(1)
## Q83. Three Sum Problem
**Approach:** Sort the array and use two pointers to find three numbers whose sum is zero.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {-1, 0, 1, 2, -1, -4};
        Arrays.sort(arr);
        for (int i = 0; i < arr.length - 2; i++) {
            if (i > 0 && arr[i] == arr[i - 1]) {
                continue;
            }
            int left = i + 1;
            int right = arr.length - 1;
            while (left < right) {
                int sum = arr[i] + arr[left] + arr[right];
                if (sum == 0) {
                    System.out.println(
                        arr[i] + " " + arr[left] + " " + arr[right]
                    );
                    left++;
                    right--;
                } else if (sum < 0) {
                    left++;
                } else {
                    right--;
                }
            }
        }
    }
}
```
**Output:**
```text
-1 -1 2
-1 0 1
```
**Time:** O(n²)
**Space:** O(1) auxiliary, excluding sorting.
## Q84. Find Pairs with a Given Difference
**Approach:** Use a HashSet to check whether the required difference exists.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {1, 5, 3, 4, 2};
        int difference = 2;
        HashSet<Integer> set = new HashSet<>();
        for (int num : arr) {
            if (set.contains(num - difference) ||
                set.contains(num + difference)) {
                System.out.println("Pair found");
                return;
            }
            set.add(num);
        }
        System.out.println("Pair not found");
    }
}
```
**Output:**
```text
Pair found
```
**Time:** O(n) average
**Space:** O(n)
## Q85. Remove Duplicates from a Sorted Array
**Approach:** Use two pointers to keep only unique elements.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {1, 1, 2, 2, 3, 4, 4};
        int j = 0;
        for (int i = 1; i < arr.length; i++) {
            if (arr[i] != arr[j]) {
                j++;
                arr[j] = arr[i];
            }
        }
        for (int i = 0; i <= j; i++) {
            System.out.print(arr[i] + " ");
        }
    }
}
```
**Output:**
```text
1 2 3 4
```
**Time:** O(n)
**Space:** O(1)
## Q86. Container With Most Water
**Approach:** Calculate the area between two pointers and move the pointer with the smaller height.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] height = {1, 8, 6, 2, 5, 4, 8, 3, 7};
        int left = 0;
        int right = height.length - 1;
        int maxArea = 0;
        while (left < right) {
            int width = right - left;
            int area = Math.min(height[left], height[right]) * width;
            maxArea = Math.max(maxArea, area);
            if (height[left] < height[right]) {
                left++;
            } else {
                right--;
            }
        }
        System.out.println("Maximum Area: " + maxArea);
    }
}
```
**Output:**
```text
Maximum Area: 49
```
**Time:** O(n)
**Space:** O(1)
## Q87. Maximum Sum Subarray of Size K
**Approach:** Use a sliding window to calculate the maximum sum of K consecutive elements.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {2, 1, 5, 1, 3, 2};
        int k = 3;
        int sum = 0;
        for (int i = 0; i < k; i++) {
            sum += arr[i];
        }
        int maxSum = sum;
        for (int i = k; i < arr.length; i++) {
            sum += arr[i];
            sum -= arr[i - k];
            maxSum = Math.max(maxSum, sum);
        }
        System.out.println("Maximum Sum: " + maxSum);
    }
}
```
**Output:**
```text
Maximum Sum: 9
```
**Time:** O(n)
**Space:** O(1)
## Q88. Smallest Subarray with Sum Greater Than or Equal to Target
**Approach:** Expand the window by adding elements. Shrink it when the sum reaches the target. Assumption: All array elements are positive.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {2, 3, 1, 2, 4, 3};
        int target = 7;
        int left = 0;
        int sum = 0;
        int minLength = Integer.MAX_VALUE;
        for (int right = 0; right < arr.length; right++) {
            sum += arr[right];
            while (sum >= target) {
                minLength = Math.min(minLength, right - left + 1);
                sum -= arr[left];
                left++;
            }
        }
        System.out.println(minLength == Integer.MAX_VALUE
                ? -1 : minLength);
    }
}
```
**Output:**
```text
2
```
**Time:** O(n)
**Space:** O(1)
## Q89. Longest Subarray with a Given Sum
**Approach:** Use prefix sum and HashMap. This version also works with negative numbers.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {10, 5, 2, 7, 1, 9};
        int target = 15;
        HashMap<Integer, Integer> map = new HashMap<>();
        int sum = 0;
        int maxLength = 0;
        for (int i = 0; i < arr.length; i++) {
            sum += arr[i];
            if (sum == target) {
                maxLength = i + 1;
            }
            if (map.containsKey(sum - target)) {
                maxLength = Math.max(
                    maxLength, i - map.get(sum - target)
                );
            }
            map.putIfAbsent(sum, i);
        }
        System.out.println("Longest Length: " + maxLength);
    }
}
```
**Output:**
```text
Longest Length: 4
```
**Time:** O(n) average
**Space:** O(n)
## Q90. Longest Substring Without Repeating Characters
**Approach:** Use a sliding window and HashSet to maintain unique characters.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        String str = "abcabcbb";
        HashSet<Character> set = new HashSet<>();
        int left = 0;
        int maxLength = 0;
        for (int right = 0; right < str.length(); right++) {
            while (set.contains(str.charAt(right))) {
                set.remove(str.charAt(left));
                left++;
            }
            set.add(str.charAt(right));
            maxLength = Math.max(maxLength, right - left + 1);
        }
        System.out.println("Maximum Length: " + maxLength);
    }
}
```
**Output:**
```text
Maximum Length: 3
```
**Time:** O(n) average
**Space:** O(min(n, character set size))
## Q91. Maximum Number of Consecutive Ones
**Approach:** Count consecutive ones and update the maximum count.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {1, 1, 0, 1, 1, 1};
        int count = 0;
        int maxCount = 0;
        for (int num : arr) {
            if (num == 1) {
                count++;
                maxCount = Math.max(maxCount, count);
            } else {
                count = 0;
            }
        }
        System.out.println("Maximum Consecutive Ones: " + maxCount);
    }
}
```
**Output:**
```text
Maximum Consecutive Ones: 3
```
**Time:** O(n)
**Space:** O(1)
## Q92. Longest Subarray Containing at Most K Distinct Elements
**Approach:** Use a HashMap to track element frequencies inside the sliding window.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {1, 2, 1, 2, 3};
        int k = 2;
        HashMap<Integer, Integer> map = new HashMap<>();
        int left = 0;
        int maxLength = 0;
        for (int right = 0; right < arr.length; right++) {
            map.put(arr[right],
                map.getOrDefault(arr[right], 0) + 1);
            while (map.size() > k) {
                int value = arr[left];
                map.put(value, map.get(value) - 1);
                if (map.get(value) == 0) {
                    map.remove(value);
                }
                left++;
            }
            maxLength = Math.max(maxLength, right - left + 1);
        }
        System.out.println("Maximum Length: " + maxLength);
    }
}
```
**Output:**
```text
Maximum Length: 4
```
**Time:** O(n) average
**Space:** O(k)
## Q93. Maximum Average Subarray of Size K
**Approach:** Find the maximum sum of K consecutive elements and divide it by K.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {1, 12, -5, -6, 50, 3};
        int k = 4;
        int sum = 0;
        for (int i = 0; i < k; i++) {
            sum += arr[i];
        }
        int maxSum = sum;
        for (int i = k; i < arr.length; i++) {
            sum += arr[i] - arr[i - k];
            maxSum = Math.max(maxSum, sum);
        }
        double average = (double) maxSum / k;
        System.out.println("Maximum Average: " + average);
    }
}
```
**Output:**
```text
Maximum Average: 12.75
```
**Time:** O(n)
**Space:** O(1)
## Q94. Minimum Window Substring
**Approach:** Use a sliding window and character frequency arrays to find the smallest substring containing all characters of the target.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        String s = "ADOBECODEBANC";
        String t = "ABC";
        int[] freq = new int[128];
        for (char c : t.toCharArray()) {
            freq[c]++;
        }
        int left = 0;
        int count = t.length();
        int minLength = Integer.MAX_VALUE;
        int start = 0;
        for (int right = 0; right < s.length(); right++) {
            char c = s.charAt(right);
            if (freq[c] > 0) {
                count--;
            }
            freq[c]--;
            while (count == 0) {
                if (right - left + 1 < minLength) {
                    minLength = right - left + 1;
                    start = left;
                }
                char ch = s.charAt(left);
                freq[ch]++;
                if (freq[ch] > 0) {
                    count++;
                }
                left++;
            }
        }
        if (minLength == Integer.MAX_VALUE) {
            System.out.println("No window found");
        } else {
            System.out.println(
                s.substring(start, start + minLength)
            );
        }
    }
}
```
**Output:**
```text
BANC
```
**Time:** O(n + m)
**Space:** O(1) for the fixed ASCII frequency array.

---
