# TCS TAG: Arrays (Java 21), 21-48

**Question range:** Q21–Q48  
**Priority:** Very High  
**Language:** Java 21

## Questions

- [21. Largest and smallest element](#21-largest-and-smallest-element)
- [22. Second-largest element](#22-second-largest-element)
- [23. Second-smallest element](#23-second-smallest-element)
- [24. Sum and average](#24-sum-and-average)
- [25. Reverse an array](#25-reverse-an-array)
- [26. Sort ascending and descending](#26-sort-ascending-and-descending)
- [27. Remove duplicates (sorted output)](#27-remove-duplicates-sorted-output)
- [28. Find duplicates](#28-find-duplicates)
- [29. Frequency of each element](#29-frequency-of-each-element)
- [30. Missing number](#30-missing-number)
- [31. Element appearing once](#31-element-appearing-once)
- [32. Majority element](#32-majority-element)
- [33. Move zeros to the end](#33-move-zeros-to-the-end)
- [34. Move negatives to one side](#34-move-negatives-to-one-side)
- [35. Separate even and odd](#35-separate-even-and-odd)
- [36. Merge two sorted arrays](#36-merge-two-sorted-arrays)
- [37. Intersection of two arrays](#37-intersection-of-two-arrays)
- [38. Union of two arrays](#38-union-of-two-arrays)
- [39. Pairs with target sum](#39-pairs-with-target-sum)
- [40. Triplets with target sum](#40-triplets-with-target-sum)
- [41. Maximum subarray sum (Kadane)](#41-maximum-subarray-sum-kadane)
- [42. Equilibrium index (0-based)](#42-equilibrium-index-0-based)
- [43. Leaders in an array](#43-leaders-in-an-array)
- [44. Product except self](#44-product-except-self)
- [45. Maximum difference](#45-maximum-difference)
- [46. Rotate right by K](#46-rotate-right-by-k)
- [47. Longest consecutive sequence](#47-longest-consecutive-sequence)
- [48. Maximum sum subarray of size K](#48-maximum-sum-subarray-of-size-k)


**Input:** `n`, then `n` integers, unless a question says otherwise. Only `main` is `static`.

## 21. Largest and smallest element
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        long largest = a[0], smallest = a[0];
        for (long x : a) {
            if (x > largest) largest = x;
            if (x < smallest) smallest = x;
        }
        System.out.println("Largest = " + largest);
        System.out.print("Smallest = " + smallest);
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
5
4 9 1 7 3
```
**Output**
```
Largest = 9
Smallest = 1
```

## 22. Second-largest element
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        long first = Long.MIN_VALUE, second = Long.MIN_VALUE;
        for (long x : a) {
            if (x > first) {
                second = first;
                first = x;
            } else if (x > second && x != first) {
                second = x;
            }
        }
        if (second == Long.MIN_VALUE) System.out.print("No second largest element");
        else System.out.print(second);
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
5
10 5 10 8 2
```
**Output**
```
8
```

## 23. Second-smallest element
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        long first = Long.MAX_VALUE, second = Long.MAX_VALUE;
        for (long x : a) {
            if (x < first) {
                second = first;
                first = x;
            } else if (x < second && x != first) {
                second = x;
            }
        }
        if (second == Long.MAX_VALUE) System.out.print("No second smallest element");
        else System.out.print(second);
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
5
10 5 10 8 2
```
**Output**
```
5
```

## 24. Sum and average
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        long sum = 0;
        for (long x : a) sum += x;
        System.out.println("Sum = " + sum);
        System.out.print("Average = " + (double) sum / n);
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
2
2 3
```
**Output**
```
Sum = 5
Average = 2.5
```

## 25. Reverse an array
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        for (int i = 0, j = n - 1; i < j; i++, j--) swap(a, i, j);
        for (long x : a) System.out.print(x + " ");
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }

    void swap(long[] a, int i, int j) {
        long t = a[i];
        a[i] = a[j];
        a[j] = t;
    }
}
```
**Sample input**
```
5
1 2 3 4 5
```
**Output**
```
5 4 3 2 1
```

## 26. Sort ascending and descending
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        Arrays.sort(a);
        System.out.print("Ascending: ");
        for (long x : a) System.out.print(x + " ");
        System.out.print("\nDescending: ");
        for (int i = n - 1; i >= 0; i--) System.out.print(a[i] + " ");
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
4
3 1 4 2
```
**Output**
```
Ascending: 1 2 3 4 
Descending: 4 3 2 1
```

## 27. Remove duplicates (sorted output)
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        Set<Long> s = new TreeSet<>();
        for (long x : a) s.add(x);
        for (long x : s) System.out.print(x + " ");
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
6
4 2 4 1 2 5
```
**Output**
```
1 2 4 5
```

## 28. Find duplicates
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        Map<Long, Integer> freq = new TreeMap<>();
        for (long x : a) freq.put(x, freq.getOrDefault(x, 0) + 1);
        for (long x : freq.keySet()) {
            if (freq.get(x) > 1) System.out.print(x + " ");
        }
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
6
4 2 4 1 2 5
```
**Output**
```
2 4
```

## 29. Frequency of each element
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        Map<Long, Integer> freq = new TreeMap<>();
        for (long x : a) freq.put(x, freq.getOrDefault(x, 0) + 1);
        for (long x : freq.keySet()) {
            System.out.println(x + " occurs " + freq.get(x) + " times");
        }
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
5
2 3 2 2 3
```
**Output**
```
2 occurs 3 times
3 occurs 2 times
```

## 30. Missing number
**Input:** `N`, then `N-1` integers.
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        long n = sc.nextLong();
        long sum = 0;
        for (int i = 0; i < n - 1; i++) sum += sc.nextLong();
        System.out.print(n * (n + 1) / 2 - sum);
    }
}
```
**Sample input**
```
5
1 2 4 5
```
**Output**
```
3
```

## 31. Element appearing once
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        long ans = 0;
        for (long x : a) ans ^= x;
        System.out.print(ans);
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
5
2 3 5 3 2
```
**Output**
```
5
```

## 32. Majority element
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        long candidate = 0;
        int count = 0;
        for (long x : a) {
            if (count == 0) candidate = x;
            if (x == candidate) count++;
            else count--;
        }
        count = 0;
        for (long x : a) if (x == candidate) count++;
        if (count > n / 2) System.out.print(candidate);
        else System.out.print("No majority element");
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
7
2 2 1 1 1 2 2
```
**Output**
```
2
```

## 33. Move zeros to the end
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        int index = 0;
        for (int i = 0; i < n; i++) {
            if (a[i] != 0) a[index++] = a[i];
        }
        while (index < n) a[index++] = 0;
        for (long x : a) System.out.print(x + " ");
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
5
0 1 0 3 12
```
**Output**
```
1 3 12 0 0
```

## 34. Move negatives to one side
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        int index = 0;
        for (int i = 0; i < n; i++) {
            if (a[i] < 0) swap(a, i, index++);
        }
        for (long x : a) System.out.print(x + " ");
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }

    void swap(long[] a, int i, int j) {
        long t = a[i];
        a[i] = a[j];
        a[j] = t;
    }
}
```
**Sample input**
```
6
1 -2 3 -4 -1 4
```
**Output**
```
-2 -4 -1 1 3 4
```

## 35. Separate even and odd
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        System.out.print("Even numbers: ");
        for (long x : a) if (x % 2 == 0) System.out.print(x + " ");
        System.out.print("\nOdd numbers: ");
        for (long x : a) if (x % 2 != 0) System.out.print(x + " ");
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
5
1 2 3 4 5
```
**Output**
```
Even numbers: 2 4 
Odd numbers: 1 3 5
```

## 36. Merge two sorted arrays
**Input:** `n m`, then both arrays.
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        int m = sc.nextInt();
        long[] a = read(n);
        long[] b = read(m);
        int i = 0, j = 0;
        while (i < n && j < m) System.out.print((a[i] < b[j] ? a[i++] : b[j++]) + " ");
        while (i < n) System.out.print(a[i++] + " ");
        while (j < m) System.out.print(b[j++] + " ");
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
3 3
1 3 5
2 4 6
```
**Output**
```
1 2 3 4 5 6
```

## 37. Intersection of two arrays
**Input:** `n m`, then both arrays.
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        int m = sc.nextInt();
        long[] a = read(n);
        long[] b = read(m);
        Set<Long> s = new HashSet<>();
        for (long x : a) s.add(x);
        Set<Long> ans = new TreeSet<>();
        for (long x : b) if (s.contains(x)) ans.add(x);
        for (long x : ans) System.out.print(x + " ");
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
4 3
1 2 2 3
2 3 4
```
**Output**
```
2 3
```

## 38. Union of two arrays
**Input:** `n m`, then both arrays.
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        int m = sc.nextInt();
        long[] a = read(n);
        long[] b = read(m);
        Set<Long> s = new TreeSet<>();
        for (long x : a) s.add(x);
        for (long x : b) s.add(x);
        for (long x : s) System.out.print(x + " ");
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
3 3
1 2 3
3 4 5
```
**Output**
```
1 2 3 4 5
```

## 39. Pairs with target sum
**Input:** `n`, array, target.
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        long target = sc.nextLong();
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                if (a[i] + a[j] == target) System.out.println(a[i] + " " + a[j]);
            }
        }
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
5
1 5 7 -1 5
6
```
**Output**
```
1 5
1 5
7 -1
```

## 40. Triplets with target sum
**Input:** `n`, array, target.
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        long target = sc.nextLong();
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                for (int k = j + 1; k < n; k++) {
                    if (a[i] + a[j] + a[k] == target) {
                        System.out.println(a[i] + " " + a[j] + " " + a[k]);
                    }
                }
            }
        }
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
5
1 2 3 4 5
9
```
**Output**
```
1 3 5
2 3 4
```

## 41. Maximum subarray sum (Kadane)
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        long current = a[0], maximum = a[0];
        for (int i = 1; i < n; i++) {
            current = Math.max(a[i], current + a[i]);
            maximum = Math.max(maximum, current);
        }
        System.out.print(maximum);
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
9
-2 1 -3 4 -1 2 1 -5 4
```
**Output**
```
6
```

## 42. Equilibrium index (0-based)
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        long total = 0, leftSum = 0;
        for (long x : a) total += x;
        for (int i = 0; i < n; i++) {
            total -= a[i];
            if (leftSum == total) {
                System.out.print(i);
                return;
            }
            leftSum += a[i];
        }
        System.out.print(-1);
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
7
-7 1 5 2 -4 3 0
```
**Output**
```
3
```

## 43. Leaders in an array
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        List<Long> leaders = new ArrayList<>();
        long maximum = a[n - 1];
        leaders.add(maximum);
        for (int i = n - 2; i >= 0; i--) {
            if (a[i] >= maximum) {
                maximum = a[i];
                leaders.add(a[i]);
            }
        }
        Collections.reverse(leaders);
        for (long x : leaders) System.out.print(x + " ");
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
6
16 17 4 3 5 2
```
**Output**
```
17 5 2
```

## 44. Product except self
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        long[] ans = new long[n];
        long left = 1, right = 1;
        for (int i = 0; i < n; i++) {
            ans[i] = left;
            left *= a[i];
        }
        for (int i = n - 1; i >= 0; i--) {
            ans[i] *= right;
            right *= a[i];
        }
        for (long x : ans) System.out.print(x + " ");
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
4
1 2 3 4
```
**Output**
```
24 12 8 6
```

## 45. Maximum difference
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        if (n < 2) {
            System.out.print("None");
            return;
        }
        long minimum = a[0], best = Long.MIN_VALUE;
        for (int i = 1; i < n; i++) {
            best = Math.max(best, a[i] - minimum);
            minimum = Math.min(minimum, a[i]);
        }
        System.out.print(best);
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
6
7 1 5 3 6 4
```
**Output**
```
5
```

## 46. Rotate right by K
**Input:** `n`, array, `k`.
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        int k = sc.nextInt() % n;
        reverse(a, 0, n - 1);
        reverse(a, 0, k - 1);
        reverse(a, k, n - 1);
        for (long x : a) System.out.print(x + " ");
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }

    void reverse(long[] a, int i, int j) {
        while (i < j) {
            long t = a[i];
            a[i++] = a[j];
            a[j--] = t;
        }
    }
}
```
**Sample input**
```
5
1 2 3 4 5
2
```
**Output**
```
4 5 1 2 3
```

## 47. Longest consecutive sequence
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        Set<Long> s = new HashSet<>();
        for (long x : a) s.add(x);
        int longest = 0;
        for (long x : s) {
            if (!s.contains(x - 1)) {
                long current = x;
                int count = 1;
                while (s.contains(current + 1)) {
                    current++;
                    count++;
                }
                longest = Math.max(longest, count);
            }
        }
        System.out.print(longest);
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
6
100 4 200 1 3 2
```
**Output**
```
4
```

## 48. Maximum sum subarray of size K
**Input:** `n`, array, `k`.
```java
import java.util.*;

public class Main {
    Scanner sc = new Scanner(System.in);

    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        int n = sc.nextInt();
        long[] a = read(n);
        int k = sc.nextInt();
        if (k <= 0 || k > n) {
            System.out.print("Invalid K");
            return;
        }
        long sum = 0;
        for (int i = 0; i < k; i++) sum += a[i];
        long maximum = sum;
        for (int i = k; i < n; i++) {
            sum += a[i] - a[i - k];
            maximum = Math.max(maximum, sum);
        }
        System.out.print(maximum);
    }

    long[] read(int n) {
        long[] a = new long[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextLong();
        return a;
    }
}
```
**Sample input**
```
6
2 1 5 1 3 2
3
```
**Output**
```
9
```

---

[Back to the preparation guide](../README.md)

