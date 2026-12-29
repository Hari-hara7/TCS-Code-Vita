# 7. Recursion and Backtracking

## Q106. Find Factorial Using Recursion
**Approach:** Multiply the number by the factorial of the previous number.
```java
public class Main {
    static int factorial(int n) {
        if (n == 0 || n == 1) {
            return 1;
        }
        return n * factorial(n - 1);
    }
    public static void main(String[] args) {
        int n = 5;
        System.out.println(factorial(n));
    }
}
```
**Output:**
```text
120
```
**Time:** O(n)
**Space:** O(n)
## Q107. Generate Fibonacci Numbers Using Recursion
**Approach:** Each Fibonacci number is the sum of the previous two numbers.
```java
public class Main {
    static int fibonacci(int n) {
        if (n <= 1) {
            return n;
        }
        return fibonacci(n - 1) + fibonacci(n - 2);
    }
    public static void main(String[] args) {
        int n = 7;
        for (int i = 0; i < n; i++) {
            System.out.print(fibonacci(i) + " ");
        }
    }
}
```
**Output:**
```text
0 1 1 2 3 5 8
```
**Time:** O(2ⁿ) approximately
**Space:** O(n) recursion stack
## Q108. Find Sum of Array Elements Using Recursion
**Approach:** Add the current element to the sum of the remaining elements.
```java
public class Main {
    static int sum(int[] arr, int index) {
        if (index == arr.length) {
            return 0;
        }
        return arr[index] + sum(arr, index + 1);
    }
    public static void main(String[] args) {
        int[] arr = {1, 2, 3, 4, 5};
        System.out.println("Sum: " + sum(arr, 0));
    }
}
```
**Output:**
```text
Sum: 15
```
**Time:** O(n)
**Space:** O(n)
## Q109. Reverse a String Using Recursion
**Approach:** Print the last character first, then recursively process the remaining string.
```java
public class Main {
    static void reverse(String str, int index) {
        if (index < 0) {
            return;
        }
        System.out.print(str.charAt(index));
        reverse(str, index - 1);
    }
    public static void main(String[] args) {
        String str = "hello";
        reverse(str, str.length() - 1);
    }
}
```
**Output:**
```text
olleh
```
**Time:** O(n)
**Space:** O(n)
## Q110. Generate All Subsets of an Array
**Approach:** For each element, make two choices: include it or exclude it.
```java
import java.util.*;
public class Main {
    static void subsets(int[] arr, int index,
                        ArrayList<Integer> current) {
        if (index == arr.length) {
            System.out.println(current);
            return;
        }
        current.add(arr[index]);
        subsets(arr, index + 1, current);
        current.remove(current.size() - 1);
        subsets(arr, index + 1, current);
    }
    public static void main(String[] args) {
        int[] arr = {1, 2, 3};
        subsets(arr, 0, new ArrayList<>());
    }
}
```
**Output:**
```text
[1, 2, 3]
[1, 2]
[1, 3]
[1]
[2, 3]
[2]
[3]
[]
```
**Time:** O(n × 2ⁿ)
**Space:** O(n) recursion depth, excluding output
## Q111. Generate All Subsequences of a String
**Approach:** Either include or exclude each character.
```java
public class Main {
    static void subsequences(String str, int index,
                             String current) {
        if (index == str.length()) {
            System.out.println(current);
            return;
        }
        subsequences(str, index + 1,
                     current + str.charAt(index));
        subsequences(str, index + 1, current);
    }
    public static void main(String[] args) {
        String str = "abc";
        subsequences(str, 0, "");
    }
}
```
**Output:**
```text
abc
ab
ac
a
bc
b
c
```
**Time:** O(n × 2ⁿ)
**Space:** O(n) recursion depth, excluding output
## Q112. Generate All Permutations of an Array
**Approach:** Fix one element at a time by swapping it with the remaining elements.
```java
import java.util.*;
public class Main {
    static void permute(int[] arr, int index) {
        if (index == arr.length) {
            System.out.println(Arrays.toString(arr));
            return;
        }
        for (int i = index; i < arr.length; i++) {
            swap(arr, index, i);
            permute(arr, index + 1);
            swap(arr, index, i);
        }
    }
    static void swap(int[] arr, int i, int j) {
        int temp = arr[i];
        arr[i] = arr[j];
        arr[j] = temp;
    }
    public static void main(String[] args) {
        int[] arr = {1, 2, 3};
        permute(arr, 0);
    }
}
```
**Output:**
```text
Six permutations.
```
**Time:** O(n × n!)
**Space:** O(n) recursion depth
## Q113. Generate Combinations of Given Elements
**Approach:** Select K elements from the array without changing their relative order.
```java
import java.util.*;
public class Main {
    static void combinations(int[] arr, int start, int k,
                             ArrayList<Integer> current) {
        if (current.size() == k) {
            System.out.println(current);
            return;
        }
        for (int i = start; i < arr.length; i++) {
            current.add(arr[i]);
            combinations(arr, i + 1, k, current);
            current.remove(current.size() - 1);
        }
    }
    public static void main(String[] args) {
        int[] arr = {1, 2, 3, 4};
        int k = 2;
        combinations(arr, 0, k, new ArrayList<>());
    }
}
```
**Output:**
```text
[1, 2]
[1, 3]
[1, 4]
[2, 3]
[2, 4]
[3, 4]
```
**Time:** O(k × C(n,k)) for generating combinations
**Space:** O(k) recursion depth
## Q114. Generate Combinations Using Limited Quantities of Three Different Items
**Approach:** Try every valid quantity of each item without exceeding the available stock.
```java
public class Main {
    static void generate(int a, int b, int c,
                         int x, int y, int z) {
        for (int i = 0; i <= x; i++) {
            for (int j = 0; j <= y; j++) {
                for (int k = 0; k <= z; k++) {
                    System.out.println(
                        "Item A: " + i +
                        ", Item B: " + j +
                        ", Item C: " + k
                    );
                }
            }
        }
    }
    public static void main(String[] args) {
        int a = 2;
        int b = 3;
        int c = 1;
        generate(a, b, c, 2, 3, 1);
    }
}
```
**Output:**
```text
All 24 possible quantity combinations.
```
**Time:** O((x+1)(y+1)(z+1))
**Space:** O(1), excluding output
**TAG tip:** If the question gives a target weight or total cost, add a condition inside the innermost loop to check whether the combination satisfies it.
## Q115. Subset Sum Problem
**Approach:** Check whether any subset has a sum equal to the target.
```java
public class Main {
    static boolean subsetSum(int[] arr, int index, int target) {
        if (target == 0) {
            return true;
        }
        if (index == arr.length) {
            return false;
        }
        if (subsetSum(arr, index + 1, target - arr[index])) {
            return true;
        }
        return subsetSum(arr, index + 1, target);
    }
    public static void main(String[] args) {
        int[] arr = {3, 4, 5, 2};
        int target = 9;
        System.out.println(
            subsetSum(arr, 0, target) ? "Yes" : "No"
        );
    }
}
```
**Output:**
```text
Yes
```
**Time:** O(2ⁿ)
**Space:** O(n)
**Assumption:** Array elements are non-negative.
## Q116. Find a Subset Whose Sum Equals a Target
**Approach:** Include or exclude elements and print a subset when its sum reaches the target.
```java
import java.util.*;
public class Main {
    static void findSubset(int[] arr, int index, int target,
                           ArrayList<Integer> current) {
        if (target == 0) {
            System.out.println(current);
            return;
        }
        if (index == arr.length || target < 0) {
            return;
        }
        current.add(arr[index]);
        findSubset(arr, index + 1,
                   target - arr[index], current);
        current.remove(current.size() - 1);
        findSubset(arr, index + 1, target, current);
    }
    public static void main(String[] args) {
        int[] arr = {2, 3, 5, 7};
        int target = 10;
        findSubset(arr, 0, target, new ArrayList<>());
    }
}
```
**Output:**
```text
[3, 7]
```
**Time:** O(2ⁿ)
**Space:** O(n), excluding output
**Assumption:** Array elements are non-negative.
## Q117. Find All Combinations That Add Up to a Target
**Approach:** Use backtracking to generate combinations. Each element can be selected only once.
```java
import java.util.*;
public class Main {
    static void find(int[] arr, int start, int target,
                     ArrayList<Integer> current) {
        if (target == 0) {
            System.out.println(current);
            return;
        }
        for (int i = start; i < arr.length; i++) {
            if (i > start && arr[i] == arr[i - 1]) {
                continue;
            }
            if (arr[i] > target) {
                break;
            }
            current.add(arr[i]);
            find(arr, i + 1, target - arr[i], current);
            current.remove(current.size() - 1);
        }
    }
    public static void main(String[] args) {
        int[] arr = {10, 1, 2, 7, 6, 1, 5};
        int target = 8;
        Arrays.sort(arr);
        find(arr, 0, target, new ArrayList<>());
    }
}
```
**Output:**
```text
[1, 1, 6]
[1, 2, 5]
[1, 7]
[2, 6]
```
**Time:** O(2ⁿ) search, excluding output costs
**Space:** O(n) recursion depth
## Q118. Rat in a Maze
**Approach:** Move the rat in four directions and mark visited cells to avoid visiting the same cell again.
```java
public class Main {
    static int n;
    static boolean[][] visited;
    static int[] rowMove = {-1, 1, 0, 0};
    static int[] colMove = {0, 0, -1, 1};
    static void solve(int[][] maze, int r, int c) {
        if (r == n - 1 && c == n - 1) {
            System.out.println("Path found");
            return;
        }
        visited[r][c] = true;
        for (int i = 0; i < 4; i++) {
            int nr = r + rowMove[i];
            int nc = c + colMove[i];
            if (nr >= 0 && nc >= 0 && nr < n && nc < n
                    && maze[nr][nc] == 1
                    && !visited[nr][nc]) {
                solve(maze, nr, nc);
            }
        }
        visited[r][c] = false;
    }
    public static void main(String[] args) {
        int[][] maze = {
            {1, 0, 0, 0},
            {1, 1, 0, 1},
            {0, 1, 0, 0},
            {1, 1, 1, 1}
        };
        n = maze.length;
        visited = new boolean[n][n];
        solve(maze, 0, 0);
    }
}
```
**Output:**
```text
Path found
```
**Time:** Exponential in the number of cells in the worst case
**Space:** O(n²)
## Q119. N-Queens Problem
**Approach:** Place one queen in each row. Check that no two queens attack each other.
```java
public class Main {
    static int n = 4;
    static boolean safe(int[][] board, int row, int col) {
        for (int i = 0; i < row; i++) {
            if (board[i][col] == 1) {
                return false;
            }
            if (col - (row - i) >= 0 &&
                board[i][col - (row - i)] == 1) {
                return false;
            }
            if (col + (row - i) < n &&
                board[i][col + (row - i)] == 1) {
                return false;
            }
        }
        return true;
    }
    static void solve(int[][] board, int row) {
        if (row == n) {
            for (int[] line : board) {
                for (int value : line) {
                    System.out.print(value + " ");
                }
                System.out.println();
            }
            System.out.println();
            return;
        }
        for (int col = 0; col < n; col++) {
            if (safe(board, row, col)) {
                board[row][col] = 1;
                solve(board, row + 1);
                board[row][col] = 0;
            }
        }
    }
    public static void main(String[] args) {
        int[][] board = new int[n][n];
        solve(board, 0);
    }
}
```
**Output:**
```text
Two valid board arrangements for N = 4.
```
**Time:** O(n!) upper-bound style estimate
**Space:** O(n²) for the board and O(n) recursion
## Q120. Generate Balanced Parentheses
**Approach:** Add an opening bracket if available. Add a closing bracket only when it does not exceed the number of opening brackets.
```java
public class Main {
    static void generate(int open, int close,
                         int n, String current) {
        if (current.length() == 2 * n) {
            System.out.println(current);
            return;
        }
        if (open < n) {
            generate(open + 1, close, n, current + "(");
        }
        if (close < open) {
            generate(open, close + 1, n, current + ")");
        }
    }
    public static void main(String[] args) {
        int n = 3;
        generate(0, 0, n, "");
    }
}
```
**Output:**
```text
((()))
(()())
(())()
()(())
()()()
```
**Time:** O(Cₙ × n), where Cₙ is the nth Catalan number
**Space:** O(n) recursion depth, excluding output
## Q121. Combination Sum
**Approach:** Find combinations that add up to the target. An element can be reused multiple times.
```java
import java.util.*;
public class Main {
    static void find(int[] arr, int start, int target,
                     ArrayList<Integer> current) {
        if (target == 0) {
            System.out.println(current);
            return;
        }
        for (int i = start; i < arr.length; i++) {
            if (arr[i] > target) {
                break;
            }
            current.add(arr[i]);
            find(arr, i, target - arr[i], current);
            current.remove(current.size() - 1);
        }
    }
    public static void main(String[] args) {
        int[] arr = {2, 3, 6, 7};
        int target = 7;
        Arrays.sort(arr);
        find(arr, 0, target, new ArrayList<>());
    }
}
```
**Output:**
```text
[2, 2, 3]
[7]
```
**Time:** Exponential in the worst case
**Space:** O(target / minimum element) recursion depth
## Q122. Partition an Array into Two Subsets
**Approach:** Generate two groups by including each element in either the first or second subset.
```java
import java.util.*;
public class Main {
    static void partition(int[] arr, int index,
                          ArrayList<Integer> first,
                          ArrayList<Integer> second) {
        if (index == arr.length) {
            System.out.println("First: " + first);
            System.out.println("Second: " + second);
            System.out.println();
            return;
        }
        first.add(arr[index]);
        partition(arr, index + 1, first, second);
        first.remove(first.size() - 1);
        second.add(arr[index]);
        partition(arr, index + 1, first, second);
        second.remove(second.size() - 1);
    }
    public static void main(String[] args) {
        int[] arr = {1, 2, 3};
        partition(arr, 0,
                  new ArrayList<>(),
                  new ArrayList<>());
    }
}
```
**Output:**
```text
All possible partitions into two groups.
```
**Time:** O(n × 2ⁿ)
**Space:** O(n), excluding output
## Q123. Divide Elements into Two Disjoint Subsets with Equal Sum
**Approach:** Find a subset whose sum is half of the total array sum.
```java
public class Main {
    static boolean find(int[] arr, int index, int target) {
        if (target == 0) {
            return true;
        }
        if (index == arr.length || target < 0) {
            return false;
        }
        return find(arr, index + 1, target - arr[index])
            || find(arr, index + 1, target);
    }
    public static void main(String[] args) {
        int[] arr = {1, 5, 11, 5};
        int sum = 0;
        for (int num : arr) {
            sum += num;
        }
        if (sum % 2 != 0) {
            System.out.println("Equal partition not possible");
        } else {
            boolean result = find(arr, 0, sum / 2);
            System.out.println(result
                ? "Equal partition possible"
                : "Equal partition not possible");
        }
    }
}
```
**Output:**
```text
Equal partition possible
```
**Time:** O(2ⁿ)
**Space:** O(n)
**Assumption:** Array elements are non-negative.
## Q124. Maximum Possible Equal Height of Two Towers Using Disjoint Subsets
**Approach:** Every rod has three choices: 1. Add it to tower 1. 2. Add it to tower 2. 3. Do not use it. Find the maximum equal height.
```java
public class Main {
    static int solve(int[] rods, int index,
                     int tower1, int tower2) {
        if (index == rods.length) {
            if (tower1 == tower2) {
                return tower1;
            }
            return 0;
        }
        int option1 = solve(
            rods, index + 1,
            tower1 + rods[index], tower2
        );
        int option2 = solve(
            rods, index + 1,
            tower1, tower2 + rods[index]
        );
        int option3 = solve(
            rods, index + 1, tower1, tower2
        );
        return Math.max(option1,
               Math.max(option2, option3));
    }
    public static void main(String[] args) {
        int[] rods = {1, 2, 3, 6};
        System.out.println(
            "Maximum equal height: " +
            solve(rods, 0, 0, 0)
        );
    }
}
```
**Output:**
```text
Maximum equal height: 6
```
**Time:** O(3ⁿ)
**Space:** O(n)
**Note:** This is a simple recursive solution for understanding. For larger inputs, use dynamic programming with memoization.

---
