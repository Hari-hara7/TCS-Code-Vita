# 6. Hashing and Maps — Java 21

Q95–105 | Priority: High
## Q95. Find the Frequency of Elements Using HashMap
**Approach:** Store each element as a key and its count as the value.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {1, 2, 2, 3, 3, 3, 4};
        HashMap<Integer, Integer> map = new HashMap<>();
        for (int num : arr) {
            map.put(num, map.getOrDefault(num, 0) + 1);
        }
        for (int key : map.keySet()) {
            System.out.println(key + " : " + map.get(key));
        }
    }
}
```
**Output:**
```text
1 : 1
2 : 2
3 : 3
4 : 1
```
**Time:** O(n) average
**Space:** O(n)
## Q96. Find the First Repeating Element
**Approach:** Traverse from left to right and use a HashSet to check whether an element has appeared before.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {10, 5, 3, 4, 3, 5, 6};
        HashSet<Integer> set = new HashSet<>();
        for (int num : arr) {
            if (set.contains(num)) {
                System.out.println("First repeating: " + num);
                return;
            }
            set.add(num);
        }
        System.out.println("No repeating element");
    }
}
```
**Output:**
```text
First repeating: 3
```
**Time:** O(n) average
**Space:** O(n)
## Q97. Find the First Non-Repeating Element
**Approach:** Count the frequency of each element, then find the first element with frequency one.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {4, 5, 1, 2, 1, 4, 5};
        HashMap<Integer, Integer> map = new HashMap<>();
        for (int num : arr) {
            map.put(num, map.getOrDefault(num, 0) + 1);
        }
        for (int num : arr) {
            if (map.get(num) == 1) {
                System.out.println("First non-repeating: " + num);
                return;
            }
        }
        System.out.println("No non-repeating element");
    }
}
```
**Output:**
```text
First non-repeating: 2
```
**Time:** O(n) average
**Space:** O(n)
## Q98. Find Two Elements with a Given Sum
**Approach:** For every element, check whether its required complement is already present in a HashSet.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {2, 7, 11, 15};
        int target = 9;
        HashSet<Integer> set = new HashSet<>();
        for (int num : arr) {
            int required = target - num;
            if (set.contains(required)) {
                System.out.println(required + " " + num);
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
2 7
```
**Time:** O(n) average
**Space:** O(n)
## Q99. Find the Count of Pairs with a Given Sum
**Approach:** Use a HashMap to count how many times each required complement has appeared.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {1, 5, 7, -1, 5};
        int target = 6;
        HashMap<Integer, Integer> map = new HashMap<>();
        int count = 0;
        for (int num : arr) {
            int required = target - num;
            count += map.getOrDefault(required, 0);
            map.put(num, map.getOrDefault(num, 0) + 1);
        }
        System.out.println("Total pairs: " + count);
    }
}
```
**Output:**
```text
Total pairs: 3
```
**Time:** O(n) average
**Space:** O(n)
**Note:** This counts index pairs, so duplicate values at different positions are counted separately.
## Q100. Find the Longest Consecutive Sequence
**Approach:** Use a HashSet. Start counting only when the previous number does not exist.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {100, 4, 200, 1, 3, 2};
        HashSet<Integer> set = new HashSet<>();
        for (int num : arr) {
            set.add(num);
        }
        int maxLength = 0;
        for (int num : set) {
            if (!set.contains(num - 1)) {
                int current = num;
                int length = 1;
                while (set.contains(current + 1)) {
                    current++;
                    length++;
                }
                maxLength = Math.max(maxLength, length);
            }
        }
        System.out.println("Longest sequence: " + maxLength);
    }
}
```
**Output:**
```text
Longest sequence: 4
```
**Time:** O(n) average
**Space:** O(n)
## Q101. Find the Intersection of Two Arrays Using Hashing
**Approach:** Store the first array in a HashSet and check which elements are present in the second array.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr1 = {1, 2, 2, 3, 4};
        int[] arr2 = {2, 2, 4, 5};
        HashSet<Integer> set = new HashSet<>();
        for (int num : arr1) {
            set.add(num);
        }
        HashSet<Integer> result = new HashSet<>();
        for (int num : arr2) {
            if (set.contains(num)) {
                result.add(num);
            }
        }
        System.out.println(result);
    }
}
```
**Output:**
```text
[2, 4]
```
**Time:** O(n + m) average
**Space:** O(n + m)
**Note:** This returns unique common elements.
## Q102. Group Anagrams Together
**Approach:** Sort each word alphabetically. Anagrams will have the same sorted form, so use it as a HashMap key.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        String[] words = {"eat", "tea", "tan", "ate", "nat", "bat"};
        HashMap<String, ArrayList<String>> map = new HashMap<>();
        for (String word : words) {
            char[] chars = word.toCharArray();
            Arrays.sort(chars);
            String key = new String(chars);
            map.putIfAbsent(key, new ArrayList<>());
            map.get(key).add(word);
        }
        for (ArrayList<String> group : map.values()) {
            System.out.println(group);
        }
    }
}
```
**Possible Output:**
```text
[eat, tea, ate]
[bat]
[tan, nat]
```
**Time:** O(n × k log k)
**Space:** O(n × k)
## Q103. Find Subarrays with Sum Equal to K
**Approach:** Use prefix sum and HashMap to count how many previous prefix sums can form the required sum.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {10, 2, -2, -20, 10};
        int k = -10;
        HashMap<Integer, Integer> map = new HashMap<>();
        map.put(0, 1);
        int sum = 0;
        int count = 0;
        for (int num : arr) {
            sum += num;
            count += map.getOrDefault(sum - k, 0);
            map.put(sum, map.getOrDefault(sum, 0) + 1);
        }
        System.out.println("Number of subarrays: " + count);
    }
}
```
**Output:**
```text
Number of subarrays: 3
```
**Time:** O(n) average
**Space:** O(n)
## Q104. Find the Majority Element Using Hashing
**Approach:** Count the frequency of each element. The majority element appears more than n/2 times.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {2, 2, 1, 1, 1, 2, 2};
        HashMap<Integer, Integer> map = new HashMap<>();
        for (int num : arr) {
            map.put(num, map.getOrDefault(num, 0) + 1);
        }
        for (int key : map.keySet()) {
            if (map.get(key) > arr.length / 2) {
                System.out.println("Majority element: " + key);
                return;
            }
        }
        System.out.println("No majority element");
    }
}
```
**Output:**
```text
Majority element: 2
```
**Time:** O(n) average
**Space:** O(n)
## Q105. Find the Most Frequent Element in an Array
**Approach:** Count frequencies using HashMap and find the element with the highest frequency.
```java
import java.util.*;
public class Main {
    public static void main(String[] args) {
        int[] arr = {1, 3, 2, 3, 4, 3, 2};
        HashMap<Integer, Integer> map = new HashMap<>();
        for (int num : arr) {
            map.put(num, map.getOrDefault(num, 0) + 1);
        }
        int maxFrequency = 0;
        int answer = arr[0];
        for (int key : map.keySet()) {
            if (map.get(key) > maxFrequency) {
                maxFrequency = map.get(key);
                answer = key;
            }
        }
        System.out.println("Most frequent element: " + answer);
        System.out.println("Frequency: " + maxFrequency);
    }
}
```
**Output:**
```text
Most frequent element: 3
Frequency: 3
```
**Time:** O(n) average
**Space:** O(n)

---
