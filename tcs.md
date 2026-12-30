<a id="top"></a>
# TCS TAG practice in Java 21 with Scanner

**100 standalone programs** · 40 easy questions for Q1 · 60 medium questions for Q2 · 12 topics

Each numbered section contains a complete `Main.java`, the input format, the required output and a sample you can run. The numbers match the original checklist. **★** marks a suggested priority. **2025** and **2026** point to [unofficial question recollections](#sources).

## Using the coding editor

1. Select **Java 21** if the assessment offers it. For a blank full-program editor, copy **one** Java block, from the imports through the last brace. Each one has its own `public class Main` and `main` method. Omit package declarations.
2. Follow the editor’s starter code. If it specifies `Solution` or another class name, use that name. If it provides a method and a driver, fit the logic to the supplied method and leave input and output to the driver.
3. Put only the contents of **Sample input** into the custom input box. The judge supplies that data through `System.in`. Run the program and compare the result with **Sample output**.
4. Print only what the statement asks for through `System.out`. Match capitalization, separators, decimal places, index numbering and line breaks. Remove prompts, debugging output and labels unless the question explicitly requests them.

**These are practice formats.** The live statement determines the input order, constraints, required text and edge cases. The original checklist left some details open, including the billing slabs in #33 and the overlap rule in #48. Each section states its assumptions. The class name, available Java versions and exact judge format can vary by assessment.

### Reading the input

Every program starts its main method with `Scanner sc = new Scanner(System.in);`. Use `sc.nextInt()` for integers, `sc.next()` for a single word and `sc.nextLine()` for a complete line. Each program prints the result with `System.out.println()`.

| What the input contains | How to handle it | Example |
|---|---|---|
| A length followed by integers | Read `n` and exactly `n` values. `sc.nextInt()` accepts spaces, tabs and line breaks. | [#02](#q002) |
| A bracketed or comma-separated list without a length | Remove brackets, split on commas or whitespace and use the resulting array length. | [#10](#q010) |
| A sentence with spaces | Use `sc.nextLine()` to keep the full sentence. | [#15](#q015) |
| A string followed by a number on the next line | Read the string with `sc.nextLine()`, then read the number with `sc.nextInt()`. | [#53](#q053) |
| A matrix | Read the dimensions, then use nested loops. A square matrix may have a single size. | [#37](#q037) · [#39](#q039) |
| Two arrays and a target | Read fields in the specified order. For #67 it is `n W`, all weights, then all toxicities. | [#67](#q067) |

Each program handles **one case**. If the question supplies a leading test count `T`, read it once, repeat the case logic `T` times and reset case-specific variables. For input that runs to end-of-file, check `sc.hasNextInt()` for integers or `sc.hasNextLine()` for lines. When mixing `Scanner.nextInt()` with a full line that starts on the following line, consume the rest of the numeric line with `nextLine()` first.

Unless stated otherwise, sizes and matrix dimensions are positive, indices start at 0, numeric lists use whitespace, and text is case-sensitive ASCII. The character tables with 128 entries assume ASCII. Input integers fit Java `int` and arithmetic results fit `long` unless the program uses `BigInteger`. Keep target sums small enough for the DP arrays and use short inputs for programs that print every possible result.

**Local run with a JDK 21 terminal** — save one block as `Main.java` and the sample as `sample.in` in the same folder. In Bash or Windows Command Prompt, run

```sh
javac Main.java
java Main < sample.in
```

## Topic index

| Practice level | Questions | Topic |
|---|---|---|
| Q1 · Easy | 01–10 | [Arrays](#topic1) |
| Q1 · Easy | 11–20 | [Strings](#topic11) |
| Q1 · Easy | 21–30 | [Number theory and mathematics](#topic21) |
| Q1 · Easy | 31–36 | [Logic and simulation](#topic31) |
| Q1 · Easy | 37–40 | [Matrices](#topic37) |
| Q2 · Medium | 41–50 | [Subarrays and prefix sums](#topic41) |
| Q2 · Medium | 51–58 | [Sliding windows and two pointers](#topic51) |
| Q2 · Medium | 59–66 | [Recursion and backtracking](#topic59) |
| Q2 · Medium | 67–78 | [Dynamic programming](#topic67) |
| Q2 · Medium | 79–88 | [Sorting, searching and greedy algorithms](#topic79) |
| Q2 · Medium | 89–94 | [Matrices and grids](#topic89) |
| Q2 · Medium | 95–100 | [Stacks, hashing and strings](#topic95) |

**Jump to the reported problems**
[10 · Fencing rods](#q010) · [21 · Prime factors](#q021) · [48 · Equal subarray sums](#q048) · [59 · ABC permutations](#q059) · [67 · Chemical selection](#q067)

---

<a id="topic1"></a>
## Arrays

**Q1 · Easy** · Questions 01–10 · [All topics](#top)

- [01. Second-largest and second-smallest distinct values](#q001) ★
- [02. Move zeroes to the end](#q002) ★
- [03. Missing number from 1 to N](#q003)
- [04. Remove duplicates from a sorted array](#q004)
- [05. Rotate an array by K positions](#q005) ★
- [06. Frequency of every element](#q006)
- [07. Majority element](#q007)
- [08. Count new running maxima](#q008) ★
- [09. Intersection and union of two arrays](#q009)
- [10. Fencing rods that match the tallest rod](#q010) ★

<a id="q001"></a>
### 01. Second-largest and second-smallest distinct values

**Q1 · Easy** · ★ Priority · [Arrays](#topic1)

**Input** — Read `n`, then `n` integers.

**Output** — Print the second largest, then the second smallest. Print `-1` if fewer than two distinct values exist.

**Approach** — Keep two distinct low values and two distinct high values. The long sentinels lie outside the int range. O(n) time.

**Sample input**

```text
7
8 2 8 1 5 2 9
```

**Sample output**

```text
8 2
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long low = Long.MAX_VALUE, low2 = Long.MAX_VALUE;
        long high = Long.MIN_VALUE, high2 = Long.MIN_VALUE;
        for (int i = 0; i < n; i++) {
            int x = sc.nextInt();
            if (x < low) {
                low2 = low;
                low = x;
            } else if (x > low && x < low2) {
                low2 = x;
            }
            if (x > high) {
                high2 = high;
                high = x;
            } else if (x < high && x > high2) {
                high2 = x;
            }
        }
        if (low2 == Long.MAX_VALUE) System.out.println(-1);
        else System.out.println(high2 + " " + low2);
    }
}
```

[Top](#top) · [Topic list](#topic1) · [Next question →](#q002)

<a id="q002"></a>
### 02. Move zeroes to the end

**Q1 · Easy** · ★ Priority · [Arrays](#topic1)

**Input** — Read `n`, then `n` integers.

**Output** — Print the array with nonzero values in their original order, followed by all zeroes.

**Approach** — Write nonzero values from left to right and fill the remaining cells with zeroes. O(n) time.

**Sample input**

```text
6
0 4 0 -1 3 0
```

**Sample output**

```text
4 -1 3 0 0 0
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        int write = 0;
        for (int x : a) {
            if (x != 0) a[write++] = x;
        }
        Arrays.fill(a, write, n, 0);
        StringJoiner out = new StringJoiner(" ");
        for (int x : a) out.add(Integer.toString(x));
        System.out.println(out);
    }
}
```

[Top](#top) · [Topic list](#topic1) · [Next question →](#q003)

<a id="q003"></a>
### 03. Missing number from 1 to N

**Q1 · Easy** · [Arrays](#topic1)

**Input** — Read `n`, then `n - 1` distinct values from 1 through `n`.

**Output** — Print the missing value.

**Approach** — XOR each expected value with each supplied value. Equal values cancel. O(n) time.

**Sample input**

```text
5
2 5 1 3
```

**Sample output**

```text
4
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int missing = n;
        for (int i = 1; i < n; i++) {
            missing ^= i;
            missing ^= sc.nextInt();
        }
        System.out.println(missing);
    }
}
```

[Top](#top) · [Topic list](#topic1) · [Next question →](#q004)

<a id="q004"></a>
### 04. Remove duplicates from a sorted array

**Q1 · Easy** · [Arrays](#topic1)

**Input** — Read `n`, then `n` integers. The array is sorted in ascending order.

**Output** — Print each distinct value once.

**Approach** — Only emit a value when it differs from the previous one. O(n) time.

**Sample input**

```text
7
1 1 2 2 2 4 6
```

**Sample output**

```text
1 2 4 6
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        StringJoiner out = new StringJoiner(" ");
        for (int i = 0; i < n; i++) {
            if (i == 0 || a[i] != a[i - 1]) out.add(Integer.toString(a[i]));
        }
        System.out.println(out);
    }
}
```

[Top](#top) · [Topic list](#topic1) · [Next question →](#q005)

<a id="q005"></a>
### 05. Rotate an array by K positions

**Q1 · Easy** · ★ Priority · [Arrays](#topic1)

**Input** — Read `n k`, then `n` integers.

**Output** — Print the array after a right rotation by `k`. A negative `k` rotates left.

**Approach** — Normalize the shift with floorMod and print from the new start. O(n) time.

**Sample input**

```text
5 2
1 2 3 4 5
```

**Sample output**

```text
4 5 1 2 3
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        k = Math.floorMod(k, n);
        StringJoiner out = new StringJoiner(" ");
        for (int i = 0; i < n; i++) {
            int index = Math.floorMod(i - k, n);
            out.add(Integer.toString(a[index]));
        }
        System.out.println(out);
    }
}
```

[Top](#top) · [Topic list](#topic1) · [Next question →](#q006)

<a id="q006"></a>
### 06. Frequency of every element

**Q1 · Easy** · [Arrays](#topic1)

**Input** — Read `n`, then `n` integers.

**Output** — Print one line per distinct value as `value count`, in order of first appearance.

**Approach** — A LinkedHashMap preserves insertion order. O(n) expected time.

**Sample input**

```text
6
5 2 5 5 1 2
```

**Sample output**

```text
5 3
2 2
1 1
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        Map<Integer, Integer> freq = new LinkedHashMap<>();
        for (int i = 0; i < n; i++) freq.merge(sc.nextInt(), 1, Integer::sum);
        StringBuilder out = new StringBuilder();
        for (var entry : freq.entrySet()) {
            out.append(entry.getKey()).append(' ').append(entry.getValue()).append('\n');
        }
        System.out.println(out.toString().stripTrailing());
    }
}
```

[Top](#top) · [Topic list](#topic1) · [Next question →](#q007)

<a id="q007"></a>
### 07. Majority element

**Q1 · Easy** · [Arrays](#topic1)

**Input** — Read `n`, then `n` integers.

**Output** — Print the value occurring strictly more than `n/2` times, or `-1` if absent.

**Approach** — Boyer–Moore voting finds a candidate. Verify it in a second pass. O(n) time.

**Sample input**

```text
7
2 1 2 3 2 2 2
```

**Sample output**

```text
2
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        int candidate = 0, votes = 0;
        for (int x : a) {
            if (votes == 0) candidate = x;
            votes += (x == candidate) ? 1 : -1;
        }
        int count = 0;
        for (int x : a) if (x == candidate) count++;
        System.out.println(count > n / 2 ? candidate : -1);
    }
}
```

[Top](#top) · [Topic list](#topic1) · [Next question →](#q008)

<a id="q008"></a>
### 08. Count new running maxima

**Q1 · Easy** · ★ Priority · [Arrays](#topic1)

**Input** — Read `n`, then `n` integers.

**Output** — Count values strictly greater than every earlier value. Count the first value too.

**Approach** — Keep the highest value seen so far. O(n) time.

**Sample input**

```text
6
3 4 4 2 7 5
```

**Sample output**

```text
3
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt(), count = 0;
        long best = Long.MIN_VALUE;
        for (int i = 0; i < n; i++) {
            int x = sc.nextInt();
            if (x > best) {
                best = x;
                count++;
            }
        }
        System.out.println(count);
    }
}
```

[Top](#top) · [Topic list](#topic1) · [Next question →](#q009)

<a id="q009"></a>
### 09. Intersection and union of two arrays

**Q1 · Easy** · [Arrays](#topic1)

**Input** — Read `n m`, then `n` integers for A and `m` integers for B.

**Output** — Print the sorted distinct intersection on line 1 and sorted distinct union on line 2. Print `-1` for an empty set.

**Approach** — Use sorted sets to eliminate duplicates and produce ordered output. O((n + m) log(n + m)) time.

**Sample input**

```text
4 4
4 2 2 1
3 4 4 2
```

**Sample output**

```text
2 4
1 2 3 4
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int m = sc.nextInt();
        Set<Integer> a = new TreeSet<>(), b = new TreeSet<>();
        for (int i = 0; i < n; i++) a.add(sc.nextInt());
        for (int i = 0; i < m; i++) b.add(sc.nextInt());
        Set<Integer> common = new TreeSet<>(a);
        common.retainAll(b);
        a.addAll(b);
        printSet(common);
        printSet(a);
    }

    static void printSet(Set<Integer> set) {
        StringJoiner out = new StringJoiner(" ");
        for (int x : set) out.add(Integer.toString(x));
        System.out.println(set.isEmpty() ? "-1" : out.toString());
    }
}
```

[Top](#top) · [Topic list](#topic1) · [Next question →](#q010)

<a id="q010"></a>
### 10. Fencing rods that match the tallest rod

**Q1 · Easy** · ★ Priority · [2025 recall](#sources) · [Arrays](#topic1)

**Input** — Read one line of positive lengths, with no size prefix. Spaces, commas and square brackets are accepted.

**Output** — Print `firstLength secondLength tallestLength` for the first pair completed during a left-to-right scan, or `-1`. The two rods must occupy different positions.

**Approach** — Find the maximum first. For each length, check whether its complement was already seen. O(n) expected time.

**Formatting variant** — Some versions print a sentence. If the sample uses that format, change the success line to `System.out.println("Fencing will be done with rods " + need + " and " + x + " - Max height: " + tallest);` and copy the specified failure message exactly.

**Sample input**

```text
[5, 10, 3, 7]
```

**Sample output**

```text
3 7 10
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String line = sc.nextLine().replace("[", "").replace("]", "");
        String[] parts = line.trim().split("[,\\s]+");
        int[] a = new int[parts.length];
        int tallest = 0;
        for (int i = 0; i < a.length; i++) {
            a[i] = Integer.parseInt(parts[i]);
            tallest = Math.max(tallest, a[i]);
        }
        Set<Integer> seen = new HashSet<>();
        for (int x : a) {
            int need = tallest - x;
            if (seen.contains(need)) {
                System.out.println(need + " " + x + " " + tallest);
                return;
            }
            seen.add(x);
        }
        System.out.println(-1);
    }
}
```

[Top](#top) · [Topic list](#topic1) · [Next question →](#q011)

---

<a id="topic11"></a>
## Strings

**Q1 · Easy** · Questions 11–20 · [All topics](#top)

- [11. Anagram check](#q011) ★
- [12. Palindrome check](#q012)
- [13. First non-repeating character](#q013) ★
- [14. Remove duplicate characters](#q014)
- [15. Reverse the words in a sentence](#q015) ★
- [16. Most frequent character](#q016)
- [17. Sum of numbers embedded in a string](#q017) ★
- [18. String rotation check](#q018)
- [19. Run-length string compression](#q019)
- [20. Longest common prefix](#q020)

<a id="q011"></a>
### 11. Anagram check

**Q1 · Easy** · ★ Priority · [Strings](#topic11)

**Input** — Read two full lines.

**Output** — Print `YES` or `NO`. Compare character counts, including case and spaces.

**Approach** — Add counts from the first line and subtract the second. O(n + m) time.

**Sample input**

```text
listen
silent
```

**Sample output**

```text
YES
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        String t = sc.nextLine();
        int[] count = new int[128];
        for (char c : s.toCharArray()) count[c]++;
        for (char c : t.toCharArray()) count[c]--;
        for (int x : count) {
            if (x != 0) {
                System.out.println("NO");
                return;
            }
        }
        System.out.println("YES");
    }
}
```

[Top](#top) · [Topic list](#topic11) · [Next question →](#q012)

<a id="q012"></a>
### 12. Palindrome check

**Q1 · Easy** · [Strings](#topic11)

**Input** — Read one full line.

**Output** — Print `YES` or `NO`. Compare the line exactly.

**Approach** — Move inward from both ends. O(n) time.

**Sample input**

```text
racecar
```

**Sample output**

```text
YES
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        int left = 0, right = s.length() - 1;
        while (left < right) {
            if (s.charAt(left++) != s.charAt(right--)) {
                System.out.println("NO");
                return;
            }
        }
        System.out.println("YES");
    }
}
```

[Top](#top) · [Topic list](#topic11) · [Next question →](#q013)

<a id="q013"></a>
### 13. First non-repeating character

**Q1 · Easy** · ★ Priority · [Strings](#topic11)

**Input** — Read one full line.

**Output** — Print the first character that occurs once, or `-1` if absent.

**Approach** — Count characters first, then walk the original line in order. O(n) time.

**Sample input**

```text
swiss
```

**Sample output**

```text
w
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        int[] freq = new int[128];
        for (char c : s.toCharArray()) freq[c]++;
        for (char c : s.toCharArray()) {
            if (freq[c] == 1) {
                System.out.println(c);
                return;
            }
        }
        System.out.println(-1);
    }
}
```

[Top](#top) · [Topic list](#topic11) · [Next question →](#q014)

<a id="q014"></a>
### 14. Remove duplicate characters

**Q1 · Easy** · [Strings](#topic11)

**Input** — Read one full line.

**Output** — Keep just the first occurrence of each character in its original order.

**Approach** — Mark each character when it is appended. O(n) time.

**Sample input**

```text
programming
```

**Sample output**

```text
progamin
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        boolean[] seen = new boolean[128];
        StringBuilder out = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (!seen[c]) {
                seen[c] = true;
                out.append(c);
            }
        }
        System.out.println(out);
    }
}
```

[Top](#top) · [Topic list](#topic11) · [Next question →](#q015)

<a id="q015"></a>
### 15. Reverse the words in a sentence

**Q1 · Easy** · ★ Priority · [Strings](#topic11)

**Input** — Read one full line.

**Output** — Print the words in reverse order, separated by a single space.

**Approach** — Split on runs of whitespace after trimming the ends. O(n) time.

**Sample input**

```text
Java   makes coding fun
```

**Sample output**

```text
fun coding makes Java
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        String[] words = s.trim().split("\\s+");
        StringJoiner out = new StringJoiner(" ");
        for (int i = words.length - 1; i >= 0; i--) out.add(words[i]);
        System.out.println(out);
    }
}
```

[Top](#top) · [Topic list](#topic11) · [Next question →](#q016)

<a id="q016"></a>
### 16. Most frequent character

**Q1 · Easy** · [Strings](#topic11)

**Input** — Read a nonempty word.

**Output** — Print the most frequent character. Break ties by earliest appearance.

**Approach** — Compare final frequencies in input order using a strict inequality. O(n) time.

**Sample input**

```text
banana
```

**Sample output**

```text
a
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        int[] freq = new int[128];
        for (char c : s.toCharArray()) freq[c]++;
        char best = s.charAt(0);
        for (char c : s.toCharArray()) {
            if (freq[c] > freq[best]) best = c;
        }
        System.out.println(best);
    }
}
```

[Top](#top) · [Topic list](#topic11) · [Next question →](#q017)

<a id="q017"></a>
### 17. Sum of numbers embedded in a string

**Q1 · Easy** · ★ Priority · [Strings](#topic11)

**Input** — Read one full line.

**Output** — Print the sum of all unsigned decimal numbers. Each run of digits forms one number. A sign is a separator.

**Approach** — Build each number digit by digit, and include the last number after the loop. O(n) time.

**Sample input**

```text
ab12cd3e45
```

**Sample output**

```text
60
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        long sum = 0, value = 0;
        for (char c : s.toCharArray()) {
            if (c >= '0' && c <= '9') {
                value = value * 10 + (c - '0');
            } else {
                sum += value;
                value = 0;
            }
        }
        System.out.println(sum + value);
    }
}
```

[Top](#top) · [Topic list](#topic11) · [Next question →](#q018)

<a id="q018"></a>
### 18. String rotation check

**Q1 · Easy** · [Strings](#topic11)

**Input** — Read two full lines.

**Output** — Print `YES` or `NO`. A rotation moves a prefix of the first line to its end.

**Approach** — A rotation has the same length and occurs inside the doubled original. The substring search can take O(n²) time in the worst case.

**Sample input**

```text
waterbottle
erbottlewat
```

**Sample output**

```text
YES
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        String t = sc.nextLine();
        boolean ok = s.length() == t.length() && (s + s).contains(t);
        System.out.println(ok ? "YES" : "NO");
    }
}
```

[Top](#top) · [Topic list](#topic11) · [Next question →](#q019)

<a id="q019"></a>
### 19. Run-length string compression

**Q1 · Easy** · [Strings](#topic11)

**Input** — Read a word of letters.

**Output** — Print each consecutive run as its character followed by its count, including runs of length 1.

**Approach** — Advance to the first different character to measure a run. O(n) time.

**Sample input**

```text
aaabbcaa
```

**Sample output**

```text
a3b2c1a2
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        StringBuilder out = new StringBuilder();
        for (int i = 0; i < s.length(); ) {
            int j = i + 1;
            while (j < s.length() && s.charAt(j) == s.charAt(i)) j++;
            out.append(s.charAt(i)).append(j - i);
            i = j;
        }
        System.out.println(out);
    }
}
```

[Top](#top) · [Topic list](#topic11) · [Next question →](#q020)

<a id="q020"></a>
### 20. Longest common prefix

**Q1 · Easy** · [Strings](#topic11)

**Input** — Read `n` on the first line, then `n` strings on separate lines.

**Output** — Print their longest common prefix, or `-1` if it is empty.

**Approach** — Keep the first string and shorten the candidate length after each comparison. Time is linear in the total input size.

**Sample input**

```text
3
flower
flow
flight
```

**Sample output**

```text
fl
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        sc.nextLine(); // Consume the newline before reading full lines.
        String first = sc.nextLine();
        int length = first.length();
        for (int i = 1; i < n; i++) {
            String word = sc.nextLine();
            int j = 0;
            while (j < length && j < word.length() && first.charAt(j) == word.charAt(j)) j++;
            length = j;
        }
        System.out.println(length == 0 ? "-1" : first.substring(0, length));
    }
}
```

[Top](#top) · [Topic list](#topic11) · [Next question →](#q021)

---

<a id="topic21"></a>
## Number theory and mathematics

**Q1 · Easy** · Questions 21–30 · [All topics](#top)

- [21. Prime factorization with repetitions](#q021) ★
- [22. Primes in an inclusive range](#q022) ★
- [23. GCD and LCM](#q023)
- [24. Armstrong number](#q024)
- [25. Base 17 to decimal](#q025) ★
- [26. Toggle bits through the highest set bit](#q026)
- [27. Product of digits](#q027)
- [28. Sum of the first N Fibonacci numbers](#q028)
- [29. Perfect number](#q029)
- [30. Nearest multiple](#q030) ★

<a id="q021"></a>
### 21. Prime factorization with repetitions

**Q1 · Easy** · ★ Priority · [2026 recall](#sources) · [Number theory and mathematics](#topic21)

**Input** — Read one positive integer.

**Output** — Print all prime factors in ascending order, including repeats. For `1` print an empty line.

**Approach** — Divide out each factor completely. A remaining value greater than 1 is prime. O(√n) time.

**Sample input**

```text
60
```

**Sample output**

```text
2 2 3 5
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        StringJoiner out = new StringJoiner(" ");
        for (int d = 2; d <= n / d; d++) {
            while (n % d == 0) {
                out.add(Integer.toString(d));
                n /= d;
            }
        }
        if (n > 1) out.add(Integer.toString(n));
        System.out.println(out);
    }
}
```

[Top](#top) · [Topic list](#topic21) · [Next question →](#q022)

<a id="q022"></a>
### 22. Primes in an inclusive range

**Q1 · Easy** · ★ Priority · [Number theory and mathematics](#topic21)

**Input** — Read `L R` with `0 <= L <= R <= 10000000`.

**Output** — Print all primes in order, or `-1` if none exist.

**Approach** — Use the Sieve of Eratosthenes. Start marking at the square of each prime. O(R log log R) time.

**Sample input**

```text
10 25
```

**Sample output**

```text
11 13 17 19 23
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int left = sc.nextInt();
        int right = sc.nextInt();
        boolean[] composite = new boolean[right + 1];
        for (int p = 2; p <= right / p; p++) {
            if (!composite[p]) {
                for (int j = p * p; j <= right; j += p) composite[j] = true;
            }
        }
        StringJoiner out = new StringJoiner(" ");
        for (int i = Math.max(2, left); i <= right; i++) {
            if (!composite[i]) out.add(Integer.toString(i));
        }
        System.out.println(out.length() == 0 ? "-1" : out.toString());
    }
}
```

[Top](#top) · [Topic list](#topic21) · [Next question →](#q023)

<a id="q023"></a>
### 23. GCD and LCM

**Q1 · Easy** · [Number theory and mathematics](#topic21)

**Input** — Read two integers `a b`.

**Output** — Print nonnegative `gcd lcm`. For two zeroes print `0 0`.

**Approach** — Use the Euclidean algorithm and divide before multiplying. O(log(max(|a|, |b|) + 2)) time.

**Sample input**

```text
18 24
```

**Sample output**

```text
6 72
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        long a = Math.abs((long) sc.nextInt()), b = Math.abs((long) sc.nextInt());
        long x = a, y = b;
        while (y != 0) {
            long r = x % y;
            x = y;
            y = r;
        }
        long lcm = x == 0 ? 0 : a / x * b;
        System.out.println(x + " " + lcm);
    }
}
```

[Top](#top) · [Topic list](#topic21) · [Next question →](#q024)

<a id="q024"></a>
### 24. Armstrong number

**Q1 · Easy** · [Number theory and mathematics](#topic21)

**Input** — Read a nonnegative integer in decimal.

**Output** — Print `YES` if it equals the sum of its digits each raised to the number of digits. Otherwise print `NO`.

**Approach** — Compute powers with integer multiplication. O(d²) time for d digits.

**Sample input**

```text
153
```

**Sample output**

```text
YES
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        String digits = Integer.toString(n);
        long sum = 0;
        for (char c : digits.toCharArray()) {
            int digit = c - '0';
            long power = 1;
            for (int i = 0; i < digits.length(); i++) power *= digit;
            sum += power;
        }
        System.out.println(sum == n ? "YES" : "NO");
    }
}
```

[Top](#top) · [Topic list](#topic21) · [Next question →](#q025)

<a id="q025"></a>
### 25. Base 17 to decimal

**Q1 · Easy** · ★ Priority · [Number theory and mathematics](#topic21)

**Input** — Read a valid nonnegative base-17 number. Digits A through G stand for 10 through 16.

**Output** — Print its decimal value.

**Approach** — Use the radix constructor of BigInteger to avoid overflow on long inputs.

**Sample input**

```text
23GF
```

**Sample output**

```text
10980
```

```java
import java.util.*;
import java.math.BigInteger;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String digits = sc.next();
        BigInteger value = new BigInteger(digits, 17);
        System.out.println(value);
    }
}
```

[Top](#top) · [Topic list](#topic21) · [Next question →](#q026)

<a id="q026"></a>
### 26. Toggle bits through the highest set bit

**Q1 · Easy** · [Number theory and mathematics](#topic21)

**Input** — Read one positive integer.

**Output** — Flip every bit in the binary representation without adding leading zeroes. Print the resulting decimal value.

**Approach** — Create a mask with a 1 at each used bit and XOR it with the input. O(1) time for an int.

**Sample input**

```text
10
```

**Sample output**

```text
5
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long mask = 2L * Integer.highestOneBit(n) - 1;
        System.out.println(n ^ mask);
    }
}
```

[Top](#top) · [Topic list](#topic21) · [Next question →](#q027)

<a id="q027"></a>
### 27. Product of digits

**Q1 · Easy** · [Number theory and mathematics](#topic21)

**Input** — Read one nonnegative decimal integer as a digit string.

**Output** — Print the product of every digit, including any zero.

**Approach** — Start at 1 and multiply once per digit. BigInteger keeps large products exact.

**Sample input**

```text
5244
```

**Sample output**

```text
160
```

```java
import java.util.*;
import java.math.BigInteger;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.next();
        BigInteger product = BigInteger.ONE;
        for (char c : s.toCharArray()) {
            product = product.multiply(BigInteger.valueOf(c - '0'));
        }
        System.out.println(product);
    }
}
```

[Top](#top) · [Topic list](#topic21) · [Next question →](#q028)

<a id="q028"></a>
### 28. Sum of the first N Fibonacci numbers

**Q1 · Easy** · [Number theory and mathematics](#topic21)

**Input** — Read `n >= 0`. Start the sequence at `0, 1, 1, 2, 3, ...`.

**Output** — Print the exact sum of the first `n` terms.

**Approach** — Keep the current and next terms and add the current term before advancing. O(n) big-integer additions.

**Sample input**

```text
7
```

**Sample output**

```text
20
```

```java
import java.util.*;
import java.math.BigInteger;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        BigInteger a = BigInteger.ZERO, b = BigInteger.ONE, sum = BigInteger.ZERO;
        for (int i = 0; i < n; i++) {
            sum = sum.add(a);
            BigInteger next = a.add(b);
            a = b;
            b = next;
        }
        System.out.println(sum);
    }
}
```

[Top](#top) · [Topic list](#topic21) · [Next question →](#q029)

<a id="q029"></a>
### 29. Perfect number

**Q1 · Easy** · [Number theory and mathematics](#topic21)

**Input** — Read one positive integer.

**Output** — Print `YES` if the sum of all positive proper divisors equals the number, otherwise `NO`.

**Approach** — Count divisors in pairs, adding a square root only once. O(√n) time.

**Sample input**

```text
28
```

**Sample output**

```text
YES
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long sum = n == 1 ? 0 : 1;
        for (int d = 2; d <= n / d; d++) {
            if (n % d == 0) {
                sum += d;
                if (d != n / d) sum += n / d;
            }
        }
        System.out.println(sum == n ? "YES" : "NO");
    }
}
```

[Top](#top) · [Topic list](#topic21) · [Next question →](#q030)

<a id="q030"></a>
### 30. Nearest multiple

**Q1 · Easy** · ★ Priority · [Number theory and mathematics](#topic21)

**Input** — Read integers `n m` with `m != 0`.

**Output** — Print the multiple of `m` nearest to `n`. On an equal distance choose the one with greater absolute value.

**Approach** — Use floor division for negative inputs, then compare the neighboring multiples. O(1) time.

**Sample input**

```text
17 5
```

**Sample output**

```text
15
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        long n = sc.nextInt(), m = Math.abs((long) sc.nextInt());
        long low = Math.floorDiv(n, m) * m, high = low + m;
        long left = n - low, right = high - n;
        if (left == right) System.out.println(Math.abs(low) > Math.abs(high) ? low : high);
        else System.out.println(left < right ? low : high);
    }
}
```

[Top](#top) · [Topic list](#topic21) · [Next question →](#q031)

---

<a id="topic31"></a>
## Logic and simulation

**Q1 · Easy** · Questions 31–36 · [All topics](#top)

- [31. Count Sundays in N days](#q031) ★
- [32. Final coordinates after a spiral walk](#q032) ★
- [33. Electricity bill with progressive slabs](#q033)
- [34. Matching pairs of shoes](#q034)
- [35. Peak passengers on a bus](#q035) ★
- [36. Minimum currency pieces for a fixed denomination set](#q036)

<a id="q031"></a>
### 31. Count Sundays in N days

**Q1 · Easy** · ★ Priority · [Logic and simulation](#topic31)

**Input** — Read a three-letter starting weekday and a nonnegative number of days, e.g. `Mon 13`.

**Output** — Print how many Sundays occur, including the starting day if it is Sunday and the period is nonempty.

**Approach** — Each full week contributes one Sunday. Check the leftover days separately. O(1) time.

**Sample input**

```text
Mon 13
```

**Sample output**

```text
1
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String day = sc.next().toLowerCase(Locale.ROOT);
        int n = sc.nextInt();
        int start = List.of("sun", "mon", "tue", "wed", "thu", "fri", "sat").indexOf(day);
        int offset = (7 - start) % 7;
        System.out.println(n / 7 + (offset < n % 7 ? 1 : 0));
    }
}
```

[Top](#top) · [Topic list](#topic31) · [Next question →](#q032)

<a id="q032"></a>
### 32. Final coordinates after a spiral walk

**Q1 · Easy** · ★ Priority · [Logic and simulation](#topic31)

**Input** — Read the number of moves `n >= 0`. Start at `(0, 0)`. Move right, up, left, down repeatedly. Move number `i` travels `10 × i` units, starting at 1.

**Output** — Print the final coordinates as `x y`.

**Approach** — Every four moves change both coordinates by −20. Simulate at most three leftover moves. O(1) time.

**Sample input**

```text
3
```

**Sample output**

```text
-20 20
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long x = -20L * (n / 4), y = x;
        long done = n - n % 4;
        if (n % 4 >= 1) x += 10 * (done + 1);
        if (n % 4 >= 2) y += 10 * (done + 2);
        if (n % 4 >= 3) x -= 10 * (done + 3);
        System.out.println(x + " " + y);
    }
}
```

[Top](#top) · [Topic list](#topic31) · [Next question →](#q033)

<a id="q033"></a>
### 33. Electricity bill with progressive slabs

**Q1 · Easy** · [Logic and simulation](#topic31)

**Input** — Read a nonnegative whole number of units. Practice rates per unit are 1.50 for the first 100, 2.50 for the next 100 and 4.00 thereafter. No fixed fees apply.

**Output** — Print the total bill with exactly two decimal places.

**Approach** — Charge each slab separately in hundredths to avoid rounding errors. O(1) time.

**Sample input**

```text
250
```

**Sample output**

```text
600.00
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int units = sc.nextInt();
        long cents = 150L * Math.min(units, 100)
                   + 250L * Math.max(0, Math.min(units - 100, 100))
                   + 400L * Math.max(0, units - 200);
        System.out.println(String.format(Locale.ROOT, "%d.%02d", cents / 100, cents % 100));
    }
}
```

[Top](#top) · [Topic list](#topic31) · [Next question →](#q034)

<a id="q034"></a>
### 34. Matching pairs of shoes

**Q1 · Easy** · [Logic and simulation](#topic31)

**Input** — Read `n`, then `n` records containing an integer size and a side, `L` or `R`.

**Output** — Print the maximum number of pairs with one left and one right shoe of the same size.

**Approach** — For each size, take the smaller of the two side counts. O(n) expected time.

**Sample input**

```text
6
8 L
8 R
9 L
8 R
9 L
9 R
```

**Sample output**

```text
2
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        Map<Integer, int[]> counts = new HashMap<>();
        for (int i = 0; i < n; i++) {
            int size = sc.nextInt();
            String side = sc.next();
            int[] pair = counts.computeIfAbsent(size, key -> new int[2]);
            pair[side.equals("L") ? 0 : 1]++;
        }
        int total = 0;
        for (int[] pair : counts.values()) total += Math.min(pair[0], pair[1]);
        System.out.println(total);
    }
}
```

[Top](#top) · [Topic list](#topic31) · [Next question →](#q035)

<a id="q035"></a>
### 35. Peak passengers on a bus

**Q1 · Easy** · ★ Priority · [Logic and simulation](#topic31)

**Input** — Read `n` stops, then `n` pairs `exiting boarding`. The bus starts empty, passengers exit before boarding and the counts are valid.

**Output** — Print the maximum occupancy during the journey.

**Approach** — Track the running passenger count and its maximum. O(n) time.

**Sample input**

```text
4
0 5
2 8
6 1
6 0
```

**Sample output**

```text
11
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long current = 0, peak = 0;
        for (int i = 0; i < n; i++) {
            int exiting = sc.nextInt();
        int boarding = sc.nextInt();
            current -= exiting;
            current += boarding;
            peak = Math.max(peak, current);
        }
        System.out.println(peak);
    }
}
```

[Top](#top) · [Topic list](#topic31) · [Next question →](#q036)

<a id="q036"></a>
### 36. Minimum currency pieces for a fixed denomination set

**Q1 · Easy** · [Logic and simulation](#topic31)

**Input** — Read a nonnegative integer amount. Use unlimited pieces of `500, 200, 100, 50, 20, 10, 5, 2, 1`.

**Output** — Print the fewest pieces needed.

**Approach** — Take as many of each denomination as possible, largest first. This fixed set permits greedy selection. See #72 for arbitrary coins. O(1) time.

**Sample input**

```text
786
```

**Sample output**

```text
7
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int amount = sc.nextInt(), count = 0;
        int[] values = {500, 200, 100, 50, 20, 10, 5, 2, 1};
        for (int value : values) {
            count += amount / value;
            amount %= value;
        }
        System.out.println(count);
    }
}
```

[Top](#top) · [Topic list](#topic31) · [Next question →](#q037)

---

<a id="topic37"></a>
## Matrices

**Q1 · Easy** · Questions 37–40 · [All topics](#top)

- [37. Transpose a matrix](#q037)
- [38. Row with the maximum sum](#q038) ★
- [39. Absolute difference of diagonal sums](#q039)
- [40. Clockwise matrix boundary](#q040)

<a id="q037"></a>
### 37. Transpose a matrix

**Q1 · Easy** · [Matrices](#topic37)

**Input** — Read `r c`, then `r` rows of `c` integers.

**Output** — Print the transposed matrix with `c` rows and `r` columns.

**Approach** — Read columns in the original matrix as rows in the output. O(r × c) time.

**Sample input**

```text
2 3
1 2 3
4 5 6
```

**Sample output**

```text
1 4
2 5
3 6
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int r = sc.nextInt();
        int c = sc.nextInt();
        int[][] a = new int[r][c];
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++) a[i][j] = sc.nextInt();
        }
        for (int j = 0; j < c; j++) {
            StringJoiner row = new StringJoiner(" ");
            for (int i = 0; i < r; i++) row.add(Integer.toString(a[i][j]));
            System.out.println(row);
        }
    }
}
```

[Top](#top) · [Topic list](#topic37) · [Next question →](#q038)

<a id="q038"></a>
### 38. Row with the maximum sum

**Q1 · Easy** · ★ Priority · [Matrices](#topic37)

**Input** — Read `r c`, then `r` rows of `c` integers.

**Output** — Print the zero-based row index followed by its sum. Break ties by earliest row.

**Approach** — Accumulate one row at a time. Initialize the maximum below every possible sum. O(r × c) time.

**Sample input**

```text
3 2
1 2
9 3
4 0
```

**Sample output**

```text
1 12
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int r = sc.nextInt();
        int c = sc.nextInt();
        long best = Long.MIN_VALUE;
        int index = -1;
        for (int i = 0; i < r; i++) {
            long sum = 0;
            for (int j = 0; j < c; j++) sum += sc.nextInt();
            if (sum > best) {
                best = sum;
                index = i;
            }
        }
        System.out.println(index + " " + best);
    }
}
```

[Top](#top) · [Topic list](#topic37) · [Next question →](#q039)

<a id="q039"></a>
### 39. Absolute difference of diagonal sums

**Q1 · Easy** · [Matrices](#topic37)

**Input** — Read `n`, then `n` rows of `n` integers.

**Output** — Print the absolute difference between the main and secondary diagonal sums.

**Approach** — Check both conditions independently so the middle cell contributes to both diagonals. O(n²) time including input.

**Sample input**

```text
3
11 2 4
4 5 6
10 8 -12
```

**Sample output**

```text
15
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long main = 0, other = 0;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {
                int x = sc.nextInt();
                if (i == j) main += x;
                if (i + j == n - 1) other += x;
            }
        }
        System.out.println(Math.abs(main - other));
    }
}
```

[Top](#top) · [Topic list](#topic37) · [Next question →](#q040)

<a id="q040"></a>
### 40. Clockwise matrix boundary

**Q1 · Easy** · [Matrices](#topic37)

**Input** — Read `r c`, then `r` rows of `c` integers.

**Output** — Print just the outer boundary clockwise, starting at the top left. Print each cell once.

**Approach** — Traverse four edges. Guard the bottom and left edges for a single row or column. O(r × c) time with input.

**Sample input**

```text
3 3
1 2 3
4 5 6
7 8 9
```

**Sample output**

```text
1 2 3 6 9 8 7 4
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int r = sc.nextInt();
        int c = sc.nextInt();
        int[][] a = new int[r][c];
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++) a[i][j] = sc.nextInt();
        }
        int top = 0, bottom = r - 1, left = 0, right = c - 1;
        StringJoiner out = new StringJoiner(" ");

        for (int j = left; j <= right; j++) out.add(Integer.toString(a[top][j]));
        for (int i = top + 1; i <= bottom; i++) out.add(Integer.toString(a[i][right]));
        if (top < bottom) {
            for (int j = right - 1; j >= left; j--) out.add(Integer.toString(a[bottom][j]));
        }
        if (left < right) {
            for (int i = bottom - 1; i > top; i--) out.add(Integer.toString(a[i][left]));
        }
        System.out.println(out);
    }
}
```

[Top](#top) · [Topic list](#topic37) · [Next question →](#q041)

---

<a id="topic41"></a>
## Subarrays and prefix sums

**Q2 · Medium** · Questions 41–50 · [All topics](#top)

- [41. Maximum subarray sum](#q041) ★
- [42. Longest subarray with sum K](#q042) ★
- [43. Count subarrays with sum K](#q043) ★
- [44. Count subarrays divisible by K](#q044)
- [45. Equilibrium index](#q045)
- [46. Longest subarray with equal zeroes and ones](#q046) ★
- [47. Maximum product subarray](#q047)
- [48. Largest sum shared by two subarrays](#q048) ★
- [49. Shortest positive subarray reaching K](#q049)
- [50. Product of array except self](#q050)

<a id="q041"></a>
### 41. Maximum subarray sum

**Q2 · Medium** · ★ Priority · [Subarrays and prefix sums](#topic41)

**Input** — Read `n`, then `n` integers.

**Output** — Print the largest sum of a nonempty contiguous subarray.

**Approach** — Kadane’s algorithm either extends the previous subarray or starts again. Initialize with the first value to handle all-negative input. O(n) time.

**Sample input**

```text
9
-2 1 -3 4 -1 2 1 -5 4
```

**Sample output**

```text
6
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long ending = sc.nextInt(), best = ending;
        for (int i = 1; i < n; i++) {
            int x = sc.nextInt();
            ending = Math.max(x, ending + x);
            best = Math.max(best, ending);
        }
        System.out.println(best);
    }
}
```

[Top](#top) · [Topic list](#topic41) · [Next question →](#q042)

<a id="q042"></a>
### 42. Longest subarray with sum K

**Q2 · Medium** · ★ Priority · [Subarrays and prefix sums](#topic41)

**Input** — Read `n k`, then `n` integers. Values can be negative.

**Output** — Print the maximum length of a subarray summing to `k`, or `0` if none exists.

**Approach** — Store the earliest index of each prefix sum. An earlier prefix of value `sum - k` gives a valid start. O(n) expected time.

**Sample input**

```text
6 3
1 -1 5 -2 3 1
```

**Sample output**

```text
4
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        Map<Long, Integer> first = new HashMap<>();
        first.put(0L, -1);
        long sum = 0;
        int best = 0;
        for (int i = 0; i < n; i++) {
            sum += sc.nextInt();
            Integer j = first.get(sum - k);
            if (j != null) best = Math.max(best, i - j);
            first.putIfAbsent(sum, i);
        }
        System.out.println(best);
    }
}
```

[Top](#top) · [Topic list](#topic41) · [Next question →](#q043)

<a id="q043"></a>
### 43. Count subarrays with sum K

**Q2 · Medium** · ★ Priority · [Subarrays and prefix sums](#topic41)

**Input** — Read `n k`, then `n` integers. Values can be negative.

**Output** — Print the number of nonempty contiguous subarrays whose sum is `k`.

**Approach** — Count earlier occurrences of `sum - k` before inserting the current prefix. O(n) expected time.

**Sample input**

```text
5 3
1 2 1 2 1
```

**Sample output**

```text
4
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        Map<Long, Integer> freq = new HashMap<>();
        freq.put(0L, 1);
        long sum = 0, count = 0;
        for (int i = 0; i < n; i++) {
            sum += sc.nextInt();
            count += freq.getOrDefault(sum - k, 0);
            freq.merge(sum, 1, Integer::sum);
        }
        System.out.println(count);
    }
}
```

[Top](#top) · [Topic list](#topic41) · [Next question →](#q044)

<a id="q044"></a>
### 44. Count subarrays divisible by K

**Q2 · Medium** · [Subarrays and prefix sums](#topic41)

**Input** — Read `n k`, then `n` integers. Use `k > 0`.

**Output** — Print the number of nonempty subarrays whose sum is divisible by `k`.

**Approach** — Two prefixes with the same remainder enclose a valid subarray. floorMod handles negatives. O(n) expected time.

**Sample input**

```text
6 5
4 5 0 -2 -3 1
```

**Sample output**

```text
7
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        Map<Integer, Integer> freq = new HashMap<>();
        freq.put(0, 1);
        long sum = 0, count = 0;
        for (int i = 0; i < n; i++) {
            sum += sc.nextInt();
            int rem = Math.floorMod(sum, k);
            count += freq.getOrDefault(rem, 0);
            freq.merge(rem, 1, Integer::sum);
        }
        System.out.println(count);
    }
}
```

[Top](#top) · [Topic list](#topic41) · [Next question →](#q045)

<a id="q045"></a>
### 45. Equilibrium index

**Q2 · Medium** · [Subarrays and prefix sums](#topic41)

**Input** — Read `n`, then `n` integers.

**Output** — Print the first index whose left and right sums are equal, excluding the indexed element. Print `-1` if none exists.

**Approach** — Subtract each current value from the right total before comparing sums. O(n) time.

**Sample input**

```text
6
1 7 3 6 5 6
```

**Sample output**

```text
3
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        long left = 0, right = 0;
        for (int x : a) right += x;
        for (int i = 0; i < n; i++) {
            right -= a[i];
            if (left == right) {
                System.out.println(i);
                return;
            }
            left += a[i];
        }
        System.out.println(-1);
    }
}
```

[Top](#top) · [Topic list](#topic41) · [Next question →](#q046)

<a id="q046"></a>
### 46. Longest subarray with equal zeroes and ones

**Q2 · Medium** · ★ Priority · [Subarrays and prefix sums](#topic41)

**Input** — Read `n`, then `n` integers. Each value is 0 or 1.

**Output** — Print the longest balanced length, or `0` if none exists.

**Approach** — Treat 0 as −1. Equal prefix balances identify a balanced subarray. O(n) expected time.

**Sample input**

```text
6
0 0 1 0 1 1
```

**Sample output**

```text
6
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt(), balance = 0, best = 0;
        Map<Integer, Integer> first = new HashMap<>();
        first.put(0, -1);
        for (int i = 0; i < n; i++) {
            balance += sc.nextInt() == 0 ? -1 : 1;
            first.putIfAbsent(balance, i);
            best = Math.max(best, i - first.get(balance));
        }
        System.out.println(best);
    }
}
```

[Top](#top) · [Topic list](#topic41) · [Next question →](#q047)

<a id="q047"></a>
### 47. Maximum product subarray

**Q2 · Medium** · [Subarrays and prefix sums](#topic41)

**Input** — Read `n`, then `n` integers. All contiguous products must fit in a signed `long`.

**Output** — Print the greatest product of a nonempty contiguous subarray.

**Approach** — Keep both extremes ending here. Multiplication by a negative number reverses their order. O(n) time.

**Sample input**

```text
4
2 3 -2 4
```

**Sample output**

```text
6
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long high = sc.nextInt(), low = high, best = high;
        for (int i = 1; i < n; i++) {
            long x = sc.nextInt();
            long p = high * x, q = low * x;
            high = Math.max(x, Math.max(p, q));
            low = Math.min(x, Math.min(p, q));
            best = Math.max(best, high);
        }
        System.out.println(best);
    }
}
```

[Top](#top) · [Topic list](#topic41) · [Next question →](#q048)

<a id="q048"></a>
### 48. Largest sum shared by two subarrays

**Q2 · Medium** · ★ Priority · [2025 recall](#sources) · [Subarrays and prefix sums](#topic41)

**Input** — Read `n`, then `n` integers. Use `n <= 1200` for this quadratic version.

**Output** — Print the largest sum attained by two different nonempty index ranges. This version allows overlap. Print `0` if no sum repeats.

**Approach** — Enumerate by right endpoint. The map records the earliest ending index for each sum. If the question requires disjoint ranges, replace `end != null` with `end != null && end < left`. O(n²) expected time and O(n²) worst-case space.

**Check the overlap rule** — For `1 1 1 1` the answer is `3` with overlap and `2` without it. The recalled examples and implementation differ on this point. Check the live samples and limits before choosing a version.

**Sample input**

```text
4
1 2 1 2
```

**Sample output**

```text
3
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        Map<Long, Integer> firstEnd = new HashMap<>();
        long best = Long.MIN_VALUE;
        for (int right = 0; right < n; right++) {
            long sum = 0;
            for (int left = right; left >= 0; left--) {
                sum += a[left];
                Integer end = firstEnd.putIfAbsent(sum, right);
                if (end != null) best = Math.max(best, sum);
            }
        }
        System.out.println(best == Long.MIN_VALUE ? 0 : best);
    }
}
```

[Top](#top) · [Topic list](#topic41) · [Next question →](#q049)

<a id="q049"></a>
### 49. Shortest positive subarray reaching K

**Q2 · Medium** · [Subarrays and prefix sums](#topic41)

**Input** — Read `n k`, then `n` integers. All values and `k` are positive.

**Output** — Print the smallest length with sum at least `k`, or `0` if impossible.

**Approach** — Expand right and shrink left while the sum is large enough. Positivity makes this safe. O(n) time.

**Sample input**

```text
6 7
2 3 1 2 4 3
```

**Sample output**

```text
2
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        int left = 0, best = n + 1;
        long sum = 0;
        for (int right = 0; right < n; right++) {
            sum += a[right];
            while (sum >= k) {
                best = Math.min(best, right - left + 1);
                sum -= a[left++];
            }
        }
        System.out.println(best == n + 1 ? 0 : best);
    }
}
```

[Top](#top) · [Topic list](#topic41) · [Next question →](#q050)

<a id="q050"></a>
### 50. Product of array except self

**Q2 · Medium** · [Subarrays and prefix sums](#topic41)

**Input** — Read `n`, then `n` integers. All prefix, suffix and output products must fit in a signed `long`.

**Output** — At each position print the product of all other elements. The empty product is 1.

**Approach** — Store the prefix product and multiply by a suffix product in reverse order. No division is needed. O(n) time.

**Sample input**

```text
4
1 2 3 4
```

**Sample output**

```text
24 12 8 6
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        long[] result = new long[n];
        long prefix = 1, suffix = 1;
        for (int i = 0; i < n; i++) {
            result[i] = prefix;
            prefix *= a[i];
        }
        for (int i = n - 1; i >= 0; i--) {
            result[i] *= suffix;
            suffix *= a[i];
        }
        StringJoiner out = new StringJoiner(" ");
        for (long x : result) out.add(Long.toString(x));
        System.out.println(out);
    }
}
```

[Top](#top) · [Topic list](#topic41) · [Next question →](#q051)

---

<a id="topic51"></a>
## Sliding windows and two pointers

**Q2 · Medium** · Questions 51–58 · [All topics](#top)

- [51. Longest substring without repeating characters](#q051) ★
- [52. Maximum sum of a window of size K](#q052) ★
- [53. Maximum vowels in a length K substring](#q053)
- [54. Longest substring with at most K distinct characters](#q054) ★
- [55. Distinct values in each window of size K](#q055)
- [56. Three Sum](#q056) ★
- [57. Container with most water](#q057)
- [58. Sort zeroes, ones and twos](#q058)

<a id="q051"></a>
### 51. Longest substring without repeating characters

**Q2 · Medium** · ★ Priority · [Sliding windows and two pointers](#topic51)

**Input** — Read one full line.

**Output** — Print the length of the longest substring containing no repeated character.

**Approach** — Advance the left edge past the last occurrence of each duplicate, without moving it backward. O(n) time.

**Sample input**

```text
abcabcbb
```

**Sample output**

```text
3
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        int[] nextStart = new int[128];
        int left = 0, best = 0;
        for (int right = 0; right < s.length(); right++) {
            char c = s.charAt(right);
            left = Math.max(left, nextStart[c]);
            nextStart[c] = right + 1;
            best = Math.max(best, right - left + 1);
        }
        System.out.println(best);
    }
}
```

[Top](#top) · [Topic list](#topic51) · [Next question →](#q052)

<a id="q052"></a>
### 52. Maximum sum of a window of size K

**Q2 · Medium** · ★ Priority · [Sliding windows and two pointers](#topic51)

**Input** — Read `n k`, then `n` integers. Use `1 <= k <= n`.

**Output** — Print the largest sum of exactly `k` consecutive values.

**Approach** — Add the incoming element and subtract the outgoing one. Compare only complete windows. O(n) time.

**Sample input**

```text
6 3
2 1 5 1 3 2
```

**Sample output**

```text
9
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        long sum = 0, best = Long.MIN_VALUE;
        for (int i = 0; i < n; i++) {
            sum += a[i];
            if (i >= k) sum -= a[i - k];
            if (i >= k - 1) best = Math.max(best, sum);
        }
        System.out.println(best);
    }
}
```

[Top](#top) · [Topic list](#topic51) · [Next question →](#q053)

<a id="q053"></a>
### 53. Maximum vowels in a length K substring

**Q2 · Medium** · [Sliding windows and two pointers](#topic51)

**Input** — Read a full line, then `k` on the next line. Use `1 <= k <= length`.

**Output** — Print the maximum number of vowels in one such substring. Count A, E, I, O and U in either case.

**Approach** — Track only vowels entering and leaving the current window. O(n) time.

**Sample input**

```text
abciiidef
3
```

**Sample output**

```text
3
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        int k = sc.nextInt();
        String vowels = "aeiouAEIOU";
        int count = 0, best = 0;
        for (int i = 0; i < s.length(); i++) {
            if (vowels.indexOf(s.charAt(i)) >= 0) count++;
            if (i >= k && vowels.indexOf(s.charAt(i - k)) >= 0) count--;
            if (i >= k - 1) best = Math.max(best, count);
        }
        System.out.println(best);
    }
}
```

[Top](#top) · [Topic list](#topic51) · [Next question →](#q054)

<a id="q054"></a>
### 54. Longest substring with at most K distinct characters

**Q2 · Medium** · ★ Priority · [Sliding windows and two pointers](#topic51)

**Input** — Read a full line, then `k` on the next line. Use `k >= 0`.

**Output** — Print the maximum valid substring length.

**Approach** — Maintain a character count and shrink whenever the distinct count exceeds k. O(n) time.

**Sample input**

```text
eceba
2
```

**Sample output**

```text
3
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        int k = sc.nextInt();
        int[] freq = new int[128];
        int left = 0, distinct = 0, best = 0;
        for (int right = 0; right < s.length(); right++) {
            if (freq[s.charAt(right)]++ == 0) distinct++;
            while (distinct > k) {
                if (--freq[s.charAt(left++)] == 0) distinct--;
            }
            best = Math.max(best, right - left + 1);
        }
        System.out.println(best);
    }
}
```

[Top](#top) · [Topic list](#topic51) · [Next question →](#q055)

<a id="q055"></a>
### 55. Distinct values in each window of size K

**Q2 · Medium** · [Sliding windows and two pointers](#topic51)

**Input** — Read `n k`, then `n` integers. Use `1 <= k <= n`.

**Output** — Print the distinct count in every window from left to right.

**Approach** — Remove a key as soon as its count reaches zero. The map size is the distinct count. O(n) expected time.

**Sample input**

```text
7 4
1 2 1 3 4 2 3
```

**Sample output**

```text
3 4 4 3
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        Map<Integer, Integer> freq = new HashMap<>();
        StringJoiner out = new StringJoiner(" ");
        for (int i = 0; i < n; i++) {
            freq.merge(a[i], 1, Integer::sum);
            if (i >= k) {
                int old = a[i - k];
                if (freq.merge(old, -1, Integer::sum) == 0) freq.remove(old);
            }
            if (i >= k - 1) out.add(Integer.toString(freq.size()));
        }
        System.out.println(out);
    }
}
```

[Top](#top) · [Topic list](#topic51) · [Next question →](#q056)

<a id="q056"></a>
### 56. Three Sum

**Q2 · Medium** · ★ Priority · [Sliding windows and two pointers](#topic51)

**Input** — Read `n`, then `n` integers.

**Output** — Print unique zero-sum triplets, one sorted triplet per line in lexicographic order. Use three different indices. Print `-1` if no triplet exists.

**Approach** — Sort, fix the first value and scan the remainder from both ends. Skip equal values after a match. O(n²) time.

**Sample input**

```text
6
-1 0 1 2 -1 -4
```

**Sample output**

```text
-1 -1 2
-1 0 1
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        Arrays.sort(a);
        boolean found = false;
        for (int i = 0; i < n - 2; i++) {
            if (i > 0 && a[i] == a[i - 1]) continue;
            int left = i + 1, right = n - 1;
            while (left < right) {
                long sum = (long) a[i] + a[left] + a[right];
                if (sum < 0) left++;
                else if (sum > 0) right--;
                else {
                    int x = a[left], y = a[right];
                    System.out.println(a[i] + " " + x + " " + y);
                    found = true;
                    while (left < right && a[left] == x) left++;
                    while (left < right && a[right] == y) right--;
                }
            }
        }
        if (!found) System.out.println(-1);
    }
}
```

[Top](#top) · [Topic list](#topic51) · [Next question →](#q057)

<a id="q057"></a>
### 57. Container with most water

**Q2 · Medium** · [Sliding windows and two pointers](#topic51)

**Input** — Read `n`, then `n` integers. Each value is a nonnegative height. Adjacent positions are one unit apart.

**Output** — Print the maximum area between two lines, using the shorter height multiplied by the distance.

**Approach** — Move the shorter side inward because it limits the area. O(n) time.

**Sample input**

```text
9
1 8 6 2 5 4 8 3 7
```

**Sample output**

```text
49
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        int left = 0, right = n - 1;
        long best = 0;
        while (left < right) {
            long height = Math.min(a[left], a[right]);
            best = Math.max(best, height * (right - left));
            if (a[left] <= a[right]) left++;
            else right--;
        }
        System.out.println(best);
    }
}
```

[Top](#top) · [Topic list](#topic51) · [Next question →](#q058)

<a id="q058"></a>
### 58. Sort zeroes, ones and twos

**Q2 · Medium** · [Sliding windows and two pointers](#topic51)

**Input** — Read `n`, then `n` integers. Each value is 0, 1 or 2.

**Output** — Print the sorted array.

**Approach** — The Dutch national flag algorithm grows the zero region on the left and the two region on the right. Inspect the item swapped from the right again. O(n) time.

**Sample input**

```text
6
2 0 2 1 1 0
```

**Sample output**

```text
0 0 1 1 2 2
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        int low = 0, mid = 0, high = n - 1;
        while (mid <= high) {
            if (a[mid] == 0) {
                swap(a, low++, mid++);
            } else if (a[mid] == 1) {
                mid++;
            } else {
                swap(a, mid, high--);
            }
        }
        StringJoiner out = new StringJoiner(" ");
        for (int x : a) out.add(Integer.toString(x));
        System.out.println(out);
    }

    static void swap(int[] a, int i, int j) {
        int temp = a[i];
        a[i] = a[j];
        a[j] = temp;
    }
}
```

[Top](#top) · [Topic list](#topic51) · [Next question →](#q059)

---

<a id="topic59"></a>
## Recursion and backtracking

**Q2 · Medium** · Questions 59–66 · [All topics](#top)

- [59. Unique permutations of A, B and C](#q059) ★
- [60. Generate all subsets](#q060) ★
- [61. Combination Sum with reusable candidates](#q061) ★
- [62. Generate balanced parentheses](#q062)
- [63. Binary strings without consecutive ones](#q063)
- [64. Palindrome partitions](#q064)
- [65. Phone keypad letter combinations](#q065)
- [66. Next lexicographical permutation](#q066)

<a id="q059"></a>
### 59. Unique permutations of A, B and C

**Q2 · Medium** · ★ Priority · [2025 recall](#sources) · [Recursion and backtracking](#topic59)

**Input** — Read three nonnegative counts `a b c`. Use a small positive total because every result must be printed.

**Output** — Print each distinct permutation once, in alphabetical order, one per line.

**Approach** — Choose a letter with a positive remaining count and restore the count after recursion. Equal letters never create duplicate branches. For P permutations of length n, printing takes O(P × n) time.

**Sample input**

```text
2 1 1
```

**Sample output**

```text
AABC
AACB
ABAC
ABCA
ACAB
ACBA
BAAC
BACA
BCAA
CAAB
CABA
CBAA
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int[] left = {sc.nextInt(), sc.nextInt(), sc.nextInt()};
        char[] word = new char[left[0] + left[1] + left[2]];
        generate(left, word, 0);
    }

    static void generate(int[] left, char[] word, int pos) {
        if (pos == word.length) {
            System.out.println(word);
            return;
        }
        for (int i = 0; i < 3; i++) {
            if (left[i] == 0) continue;
            word[pos] = (char) ('A' + i);
            left[i]--;
            generate(left, word, pos + 1);
            left[i]++;
        }
    }
}
```

[Top](#top) · [Topic list](#topic59) · [Next question →](#q060)

<a id="q060"></a>
### 60. Generate all subsets

**Q2 · Medium** · ★ Priority · [Recursion and backtracking](#topic59)

**Input** — Read `n`, then `n` integers. Use distinct values and a small `n`.

**Output** — Print every subset in input order, using Java list notation. Start with `[]`, then extend each prefix in increasing index order.

**Approach** — Each recursive call prints its current subset. Only choose later positions from that point. O(n × 2ⁿ) time including output.

**Sample input**

```text
3
1 2 3
```

**Sample output**

```text
[]
[1]
[1, 2]
[1, 2, 3]
[1, 3]
[2]
[2, 3]
[3]
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        subsets(a, 0, new ArrayList<>());
    }

    static void subsets(int[] a, int start, List<Integer> path) {
        System.out.println(path);
        for (int i = start; i < a.length; i++) {
            path.add(a[i]);
            subsets(a, i + 1, path);
            path.remove(path.size() - 1);
        }
    }
}
```

[Top](#top) · [Topic list](#topic59) · [Next question →](#q061)

<a id="q061"></a>
### 61. Combination Sum with reusable candidates

**Q2 · Medium** · ★ Priority · [Recursion and backtracking](#topic59)

**Input** — Read `n k`, then `n` integers. The candidates are positive. Use a small nonnegative target `k`.

**Output** — Print unique nondecreasing combinations totaling `k`, one Java list per line in lexicographic order. Values may be reused. Print `-1` if none exists.

**Approach** — Sort and skip duplicate choices at the same level. Recurse at the same index to allow reuse. The number of combinations can be exponential.

**Sample input**

```text
4 7
2 3 6 7
```

**Sample output**

```text
[2, 2, 3]
[7]
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        Arrays.sort(a);
        search(a, 0, k, new ArrayList<>());
        if (!found) System.out.println(-1);
    }

    static boolean found;

    static void search(int[] a, int start, int remaining, List<Integer> path) {
        if (remaining == 0) {
            System.out.println(path);
            found = true;
            return;
        }
        for (int i = start; i < a.length && a[i] <= remaining; i++) {
            if (i > start && a[i] == a[i - 1]) continue;
            path.add(a[i]);
            search(a, i, remaining - a[i], path);
            path.remove(path.size() - 1);
        }
    }
}
```

[Top](#top) · [Topic list](#topic59) · [Next question →](#q062)

<a id="q062"></a>
### 62. Generate balanced parentheses

**Q2 · Medium** · [Recursion and backtracking](#topic59)

**Input** — Read the number of pairs `n >= 1`.

**Output** — Print every balanced string of `n` pairs, one per line, trying an opening parenthesis first.

**Approach** — Open if pairs remain. Close only if there are more opens than closes. Runtime grows with the number of strings printed.

**Sample input**

```text
3
```

**Sample output**

```text
((()))
(()())
(())()
()(())
()()()
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        generate(n, 0, 0, new char[2 * n]);
    }

    static void generate(int n, int open, int close, char[] path) {
        int i = open + close;
        if (i == path.length) {
            System.out.println(path);
            return;
        }
        if (open < n) {
            path[i] = '(';
            generate(n, open + 1, close, path);
        }
        if (close < open) {
            path[i] = ')';
            generate(n, open, close + 1, path);
        }
    }
}
```

[Top](#top) · [Topic list](#topic59) · [Next question →](#q063)

<a id="q063"></a>
### 63. Binary strings without consecutive ones

**Q2 · Medium** · [Recursion and backtracking](#topic59)

**Input** — Read a positive length `n`.

**Output** — Print valid binary strings in ascending lexicographic order, one per line. Leading zeroes are allowed.

**Approach** — Always try 0 and only try 1 at the first position or after 0. The output size grows exponentially.

**Sample input**

```text
3
```

**Sample output**

```text
000
001
010
100
101
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        generate(new char[n], 0);
    }

    static void generate(char[] word, int i) {
        if (i == word.length) {
            System.out.println(word);
            return;
        }
        word[i] = '0';
        generate(word, i + 1);
        if (i == 0 || word[i - 1] == '0') {
            word[i] = '1';
            generate(word, i + 1);
        }
    }
}
```

[Top](#top) · [Topic list](#topic59) · [Next question →](#q064)

<a id="q064"></a>
### 64. Palindrome partitions

**Q2 · Medium** · [Recursion and backtracking](#topic59)

**Input** — Read a nonempty word.

**Output** — Print every way to split it into palindromes, using spaces between pieces and one line per partition. Try shorter prefixes first.

**Approach** — Check each possible prefix before recursing on the rest. A word of equal letters has 2ⁿ⁻¹ partitions.

**Sample input**

```text
aab
```

**Sample output**

```text
a a b
aa b
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        partition(s, 0, new ArrayList<>());
    }

    static boolean palindrome(String s, int l, int r) {
        while (l < r) {
            if (s.charAt(l++) != s.charAt(r--)) return false;
        }
        return true;
    }

    static void partition(String s, int start, List<String> path) {
        if (start == s.length()) {
            System.out.println(String.join(" ", path));
            return;
        }
        for (int end = start; end < s.length(); end++) {
            if (!palindrome(s, start, end)) continue;
            path.add(s.substring(start, end + 1));
            partition(s, end + 1, path);
            path.remove(path.size() - 1);
        }
    }
}
```

[Top](#top) · [Topic list](#topic59) · [Next question →](#q065)

<a id="q065"></a>
### 65. Phone keypad letter combinations

**Q2 · Medium** · [Recursion and backtracking](#topic59)

**Input** — Read a nonempty sequence of digits 2 through 9.

**Output** — Print each possible lowercase letter combination in alphabetical order, one per line.

**Approach** — Choose one letter per digit from the phone keypad mapping. At most 4ⁿ words are generated.

**Sample input**

```text
23
```

**Sample output**

```text
ad
ae
af
bd
be
bf
cd
ce
cf
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String digits = sc.next();
        generate(digits, 0, new char[digits.length()]);
    }

    static final String[] KEYS = {
        "", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"
    };

    static void generate(String digits, int i, char[] word) {
        if (i == word.length) {
            System.out.println(word);
            return;
        }
        String choices = KEYS[digits.charAt(i) - '0'];
        for (char ch : choices.toCharArray()) {
            word[i] = ch;
            generate(digits, i + 1, word);
        }
    }
}
```

[Top](#top) · [Topic list](#topic59) · [Next question →](#q066)

<a id="q066"></a>
### 66. Next lexicographical permutation

**Q2 · Medium** · [Recursion and backtracking](#topic59)

**Input** — Read `n`, then `n` integers.

**Output** — Print the next greater permutation. Wrap the largest permutation to the smallest.

**Approach** — Find the rightmost ascending pair, swap the pivot with its next larger value on the right, then reverse the suffix. O(n) time.

**Sample input**

```text
4
1 3 2 2
```

**Sample output**

```text
2 1 2 3
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        int i = n - 2;
        while (i >= 0 && a[i] >= a[i + 1]) i--;
        if (i >= 0) {
            int j = n - 1;
            while (a[j] <= a[i]) j--;
            swap(a, i, j);
        }
        for (int l = i + 1, r = n - 1; l < r; l++, r--) swap(a, l, r);
        StringJoiner out = new StringJoiner(" ");
        for (int x : a) out.add(Integer.toString(x));
        System.out.println(out);
    }

    static void swap(int[] a, int i, int j) {
        int temp = a[i];
        a[i] = a[j];
        a[j] = temp;
    }
}
```

[Top](#top) · [Topic list](#topic59) · [Next question →](#q067)

---

<a id="topic67"></a>
## Dynamic programming

**Q2 · Medium** · Questions 67–78 · [All topics](#top)

- [67. Minimum toxicity with non-adjacent chemicals](#q067) ★
- [68. Subset Sum](#q068) ★
- [69. Maximum sum of non-adjacent values](#q069) ★
- [70. Partition into two equal sums](#q070) ★
- [71. Minimum difference between two subset sums](#q071)
- [72. Minimum coins for a target amount](#q072) ★
- [73. Count coin change combinations](#q073)
- [74. Zero-one knapsack](#q074)
- [75. Longest increasing subsequence](#q075)
- [76. Longest common subsequence](#q076)
- [77. Minimum cost to climb stairs](#q077)
- [78. Count grid paths with obstacles](#q078)

<a id="q067"></a>
### 67. Minimum toxicity with non-adjacent chemicals

**Q2 · Medium** · ★ Priority · [2026 recall](#sources) · [Dynamic programming](#topic67)

**Input** — Read `n W`, then `n` positive weights, then `n` nonnegative toxicity values. Use a positive target `W` and `n × W <= 10000000`.

**Output** — Select chemicals of total weight exactly `W`. No two selected indices may be adjacent. Minimize total toxicity and print `firstIndex lastIndex minimumToxicity`, or `-1` if impossible. Indices start at 0. On a tie, skip the later item at each decision.

**Approach** — Let `dp[i][w]` be the minimum toxicity for weight w among the first i chemicals. Skipping uses row i−1. Taking uses row i−2 to exclude the neighbor. Walk backward through the table to recover the endpoints. O(n × W) time and space.

**Sample check** — Positions 1 and 4 have weights 4 and 3 and toxicities 1 and 3. Positions 1 and 2 are cheaper but adjacent. For one-based output, print `(first + 1)` and `(last + 1)` in the success branch.

**Sample input**

```text
6 7
2 4 3 5 3 2
6 1 1 4 3 3
```

**Sample output**

```text
1 4 4
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int target = sc.nextInt();
        int[] weight = new int[n], toxicity = new int[n];
        for (int i = 0; i < n; i++) weight[i] = sc.nextInt();
        for (int i = 0; i < n; i++) toxicity[i] = sc.nextInt();

        final long INF = Long.MAX_VALUE / 4;
        long[][] dp = new long[n + 1][target + 1];
        Arrays.fill(dp[0], INF);
        dp[0][0] = 0;

        for (int i = 1; i <= n; i++) {
            int index = i - 1;
            int previous = Math.max(0, i - 2);
            for (int w = 0; w <= target; w++) {
                dp[i][w] = dp[i - 1][w];  // Skip this chemical.
                if (w >= weight[index]) {
                    long base = dp[previous][w - weight[index]];
                    if (base != INF) {
                        dp[i][w] = Math.min(dp[i][w], base + toxicity[index]);
                    }
                }
            }
        }
        if (dp[n][target] == INF) {
            System.out.println(-1);
            return;
        }

        int first = -1, last = -1, i = n, w = target;
        while (i > 0 && w > 0) {
            if (dp[i][w] == dp[i - 1][w]) {
                i--;
            } else {
                int index = i - 1;
                if (last == -1) last = index;
                first = index;
                w -= weight[index];
                i -= 2;
            }
        }
        System.out.println(first + " " + last + " " + dp[n][target]);
    }
}
```

[Top](#top) · [Topic list](#topic67) · [Next question →](#q068)

<a id="q068"></a>
### 68. Subset Sum

**Q2 · Medium** · ★ Priority · [Dynamic programming](#topic67)

**Input** — Read `n k`, then `n` integers. Values and target `k` are nonnegative. Each position can be chosen once.

**Output** — Print `YES` if a subset totals exactly `k`, otherwise `NO`. The empty subset totals 0.

**Approach** — Update reachable sums downward so one number cannot be reused. O(n × (k + 1)) time.

**Sample input**

```text
6 9
3 34 4 12 5 2
```

**Sample output**

```text
YES
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();

        boolean[] possible = new boolean[k + 1];
        possible[0] = true;
        for (int x : a) {
            for (int sum = k; sum >= x; sum--) {
                possible[sum] |= possible[sum - x];
            }
        }
        System.out.println(possible[k] ? "YES" : "NO");
    }
}
```

[Top](#top) · [Topic list](#topic67) · [Next question →](#q069)

<a id="q069"></a>
### 69. Maximum sum of non-adjacent values

**Q2 · Medium** · ★ Priority · [Dynamic programming](#topic67)

**Input** — Read `n`, then `n` integers.

**Output** — Print the maximum sum with no adjacent positions selected. The empty selection is allowed.

**Approach** — Compare skipping the current value with including it and using the best sum from two steps ago. O(n) time.

**Sample input**

```text
5
2 7 9 3 1
```

**Sample output**

```text
12
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long twoBack = 0, oneBack = 0;
        for (int i = 0; i < n; i++) {
            int x = sc.nextInt();
            long best = Math.max(oneBack, twoBack + x);
            twoBack = oneBack;
            oneBack = best;
        }
        System.out.println(oneBack);
    }
}
```

[Top](#top) · [Topic list](#topic67) · [Next question →](#q070)

<a id="q070"></a>
### 70. Partition into two equal sums

**Q2 · Medium** · ★ Priority · [Dynamic programming](#topic67)

**Input** — Read `n`, then `n` integers. Values are nonnegative and their total fits in an int.

**Output** — Print `YES` if all elements can be divided into two groups with equal sums, otherwise `NO`.

**Approach** — An odd total is impossible. For an even total, test whether half the total is reachable. O(n × (total + 1)) time.

**Sample input**

```text
4
1 5 11 5
```

**Sample output**

```text
YES
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        int total = 0;
        for (int x : a) total += x;

        if (total % 2 != 0) {
            System.out.println("NO");
            return;
        }
        int k = total / 2;

        boolean[] possible = new boolean[k + 1];
        possible[0] = true;
        for (int x : a) {
            for (int sum = k; sum >= x; sum--) {
                possible[sum] |= possible[sum - x];
            }
        }
        System.out.println(possible[k] ? "YES" : "NO");
    }
}
```

[Top](#top) · [Topic list](#topic67) · [Next question →](#q071)

<a id="q071"></a>
### 71. Minimum difference between two subset sums

**Q2 · Medium** · [Dynamic programming](#topic67)

**Input** — Read `n`, then `n` integers. Values are nonnegative and their total fits in an int.

**Output** — Partition all elements into two groups. Print the smallest absolute difference between their sums.

**Approach** — Find the largest reachable sum at most half the total. Subtract twice that sum from the total. O(n × (total + 1)) time.

**Sample input**

```text
4
1 6 11 5
```

**Sample output**

```text
1
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        int total = 0;
        for (int x : a) total += x;
        int k = total / 2;

        boolean[] possible = new boolean[k + 1];
        possible[0] = true;
        for (int x : a) {
            for (int sum = k; sum >= x; sum--) {
                possible[sum] |= possible[sum - x];
            }
        }

        while (!possible[k]) k--;
        System.out.println(total - 2 * k);
    }
}
```

[Top](#top) · [Topic list](#topic67) · [Next question →](#q072)

<a id="q072"></a>
### 72. Minimum coins for a target amount

**Q2 · Medium** · ★ Priority · [Dynamic programming](#topic67)

**Input** — Read `n k`, then `n` integers. Use distinct positive denominations and a nonnegative amount `k`. Each denomination is unlimited.

**Output** — Print the minimum number of coins needed, or `-1` if impossible.

**Approach** — For each amount try every coin as the last one used. O(n × (k + 1)) time.

**Sample input**

```text
3 6
1 3 4
```

**Sample output**

```text
2
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        int[] dp = new int[k + 1];
        Arrays.fill(dp, k + 1);
        dp[0] = 0;
        for (int sum = 1; sum <= k; sum++) {
            for (int coin : a) {
                if (coin <= sum) dp[sum] = Math.min(dp[sum], 1 + dp[sum - coin]);
            }
        }
        System.out.println(dp[k] > k ? -1 : dp[k]);
    }
}
```

[Top](#top) · [Topic list](#topic67) · [Next question →](#q073)

<a id="q073"></a>
### 73. Count coin change combinations

**Q2 · Medium** · [Dynamic programming](#topic67)

**Input** — Read `n k`, then `n` integers. Use distinct positive denominations and a nonnegative amount `k`. Each denomination is unlimited.

**Output** — Print the number of ways to form `k`, ignoring the order of coins. There is one way to form 0.

**Approach** — Process each coin first and amounts in increasing order. BigInteger keeps the count exact. O(n × (k + 1)) additions.

**Sample input**

```text
3 5
1 2 5
```

**Sample output**

```text
4
```

```java
import java.util.*;
import java.math.BigInteger;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        BigInteger[] ways = new BigInteger[k + 1];
        Arrays.fill(ways, BigInteger.ZERO);
        ways[0] = BigInteger.ONE;
        for (int coin : a) {
            for (int sum = coin; sum <= k; sum++) {
                ways[sum] = ways[sum].add(ways[sum - coin]);
            }
        }
        System.out.println(ways[k]);
    }
}
```

[Top](#top) · [Topic list](#topic67) · [Next question →](#q074)

<a id="q074"></a>
### 74. Zero-one knapsack

**Q2 · Medium** · [Dynamic programming](#topic67)

**Input** — Read `n capacity`, then `n` positive weights followed by `n` values. Capacity is nonnegative.

**Output** — Print the maximum total value with weight at most the capacity, taking each item at most once. The empty selection is allowed.

**Approach** — Traverse capacities backward to keep each item from being chosen twice. O(n × (capacity + 1)) time.

**Sample input**

```text
3 50
10 20 30
60 100 120
```

**Sample output**

```text
220
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int capacity = sc.nextInt();
        int[] weight = new int[n];
        for (int i = 0; i < n; i++) weight[i] = sc.nextInt();
        long[] dp = new long[capacity + 1];
        for (int i = 0; i < n; i++) {
            int value = sc.nextInt();
            for (int w = capacity; w >= weight[i]; w--) {
                dp[w] = Math.max(dp[w], dp[w - weight[i]] + value);
            }
        }
        System.out.println(dp[capacity]);
    }
}
```

[Top](#top) · [Topic list](#topic67) · [Next question →](#q075)

<a id="q075"></a>
### 75. Longest increasing subsequence

**Q2 · Medium** · [Dynamic programming](#topic67)

**Input** — Read `n`, then `n` integers.

**Output** — Print the length of a strictly increasing subsequence of maximum length. Indices may have gaps.

**Approach** — For each length keep the smallest possible last element. Replace the first tail greater than or equal to x. O(n log n) time.

**Sample input**

```text
8
10 9 2 5 3 7 101 18
```

**Sample output**

```text
4
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt(), length = 0;
        int[] tails = new int[n];
        for (int i = 0; i < n; i++) {
            int x = sc.nextInt();
            int left = 0, right = length;
            while (left < right) {
                int mid = left + (right - left) / 2;
                if (tails[mid] < x) left = mid + 1;
                else right = mid;
            }
            tails[left] = x;
            if (left == length) length++;
        }
        System.out.println(length);
    }
}
```

[Top](#top) · [Topic list](#topic67) · [Next question →](#q076)

<a id="q076"></a>
### 76. Longest common subsequence

**Q2 · Medium** · [Dynamic programming](#topic67)

**Input** — Read two full lines.

**Output** — Print the maximum length of a sequence appearing in order in both lines. Characters may be skipped.

**Approach** — Maintain a single row of the table. Save the previous diagonal before overwriting a cell. O(n × m) time and O(m) extra space.

**Sample input**

```text
abcde
ace
```

**Sample output**

```text
3
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        String t = sc.nextLine();
        int[] dp = new int[t.length() + 1];
        for (int i = 1; i <= s.length(); i++) {
            int diagonal = 0;
            for (int j = 1; j <= t.length(); j++) {
                int above = dp[j];
                if (s.charAt(i - 1) == t.charAt(j - 1)) dp[j] = diagonal + 1;
                else dp[j] = Math.max(dp[j], dp[j - 1]);
                diagonal = above;
            }
        }
        System.out.println(dp[t.length()]);
    }
}
```

[Top](#top) · [Topic list](#topic67) · [Next question →](#q077)

<a id="q077"></a>
### 77. Minimum cost to climb stairs

**Q2 · Medium** · [Dynamic programming](#topic67)

**Input** — Read `n`, then `n` integers. These are nonnegative step costs. Start at step 0 or 1. Pay for a step when leaving it and move up one or two steps.

**Output** — Print the minimum cost to reach the top at position `n`.

**Approach** — To reach each position, compare the two possible previous steps including their costs. O(n) time.

**Sample input**

```text
3
10 15 20
```

**Sample output**

```text
15
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        long prev2 = 0, prev1 = 0;
        for (int i = 2; i <= n; i++) {
            long current = Math.min(prev1 + a[i - 1], prev2 + a[i - 2]);
            prev2 = prev1;
            prev1 = current;
        }
        System.out.println(prev1);
    }
}
```

[Top](#top) · [Topic list](#topic67) · [Next question →](#q078)

<a id="q078"></a>
### 78. Count grid paths with obstacles

**Q2 · Medium** · [Dynamic programming](#topic67)

**Input** — Read `r c`, then `r` rows of `c` integers. A 1 is blocked and a 0 is open.

**Output** — Print the number of routes from the top left to the bottom right moving only right or down. A blocked endpoint gives 0.

**Approach** — Reset blocked cells to zero. Otherwise add paths from above and from the left. O(r × c) big-integer operations.

**Sample input**

```text
3 3
0 0 0
0 1 0
0 0 0
```

**Sample output**

```text
2
```

```java
import java.util.*;
import java.math.BigInteger;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int r = sc.nextInt();
        int c = sc.nextInt();
        BigInteger[] dp = new BigInteger[c];
        Arrays.fill(dp, BigInteger.ZERO);
        dp[0] = BigInteger.ONE;
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++) {
                int cell = sc.nextInt();
                if (cell == 1) dp[j] = BigInteger.ZERO;
                else if (j > 0) dp[j] = dp[j].add(dp[j - 1]);
            }
        }
        System.out.println(dp[c - 1]);
    }
}
```

[Top](#top) · [Topic list](#topic67) · [Next question →](#q079)

---

<a id="topic79"></a>
## Sorting, searching and greedy algorithms

**Q2 · Medium** · Questions 79–88 · [All topics](#top)

- [79. Merge overlapping intervals](#q079) ★
- [80. Maximum profit from one stock transaction](#q080) ★
- [81. Minimum railway platforms](#q081)
- [82. Maximum non-overlapping meetings](#q082) ★
- [83. Search a rotated sorted array](#q083)
- [84. First and last occurrence in a sorted array](#q084)
- [85. Allocate books to minimize the maximum pages](#q085) ★
- [86. Minimum ship capacity within D days](#q086)
- [87. Kth largest element](#q087)
- [88. Largest concatenated number](#q088)

<a id="q079"></a>
### 79. Merge overlapping intervals

**Q2 · Medium** · ★ Priority · [Sorting, searching and greedy algorithms](#topic79)

**Input** — Read `n`, then `n` pairs `start end` with `start <= end`.

**Output** — Print merged closed intervals in ascending order, one pair per line. Intervals sharing an endpoint merge.

**Approach** — Sort by start. Only the current merged interval can overlap the next one. O(n log n) time.

**Sample input**

```text
4
1 3
2 6
8 10
15 18
```

**Sample output**

```text
1 6
8 10
15 18
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[][] intervals = new int[n][2];
        for (int i = 0; i < n; i++) {
            intervals[i][0] = sc.nextInt();
            intervals[i][1] = sc.nextInt();
        }

        Arrays.sort(intervals, Comparator.comparingInt(row -> row[0]));
        int start = intervals[0][0], end = intervals[0][1];
        for (int i = 1; i < n; i++) {
            if (intervals[i][0] <= end) {
                end = Math.max(end, intervals[i][1]);
            } else {
                System.out.println(start + " " + end);
                start = intervals[i][0];
                end = intervals[i][1];
            }
        }
        System.out.println(start + " " + end);
    }
}
```

[Top](#top) · [Topic list](#topic79) · [Next question →](#q080)

<a id="q080"></a>
### 80. Maximum profit from one stock transaction

**Q2 · Medium** · ★ Priority · [Sorting, searching and greedy algorithms](#topic79)

**Input** — Read `n`, then `n` integers. Prices are in chronological order.

**Output** — Print the largest profit from buying once and selling later. Print `0` if no profitable trade exists.

**Approach** — Remember the cheapest earlier price and test each possible sale. O(n) time.

**Sample input**

```text
6
7 1 5 3 6 4
```

**Sample output**

```text
5
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        long minimum = sc.nextInt(), profit = 0;
        for (int i = 1; i < n; i++) {
            long price = sc.nextInt();
            profit = Math.max(profit, price - minimum);
            minimum = Math.min(minimum, price);
        }
        System.out.println(profit);
    }
}
```

[Top](#top) · [Topic list](#topic79) · [Next question →](#q081)

<a id="q081"></a>
### 81. Minimum railway platforms

**Q2 · Medium** · [Sorting, searching and greedy algorithms](#topic79)

**Input** — Read `n`, then `n` arrival times followed by `n` departure times in 24-hour HHMM format. Each train arrives and departs on the same day.

**Output** — Print the fewest platforms needed. An arrival at the same minute as a departure needs a separate platform.

**Approach** — Sort arrivals and departures separately. Process arrivals first on ties and track peak occupancy. O(n log n) time.

**Sample input**

```text
6
0900 0940 0950 1100 1500 1800
0910 1200 1120 1130 1900 2000
```

**Sample output**

```text
3
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] arrival = new int[n], departure = new int[n];
        for (int i = 0; i < n; i++) arrival[i] = sc.nextInt();
        for (int i = 0; i < n; i++) departure[i] = sc.nextInt();
        Arrays.sort(arrival);
        Arrays.sort(departure);
        int i = 0, j = 0, current = 0, peak = 0;
        while (i < n) {
            if (arrival[i] <= departure[j]) {
                peak = Math.max(peak, ++current);
                i++;
            } else {
                current--;
                j++;
            }
        }
        System.out.println(peak);
    }
}
```

[Top](#top) · [Topic list](#topic79) · [Next question →](#q082)

<a id="q082"></a>
### 82. Maximum non-overlapping meetings

**Q2 · Medium** · ★ Priority · [Sorting, searching and greedy algorithms](#topic79)

**Input** — Read `n`, then `n` pairs `start end` with `start < end`.

**Output** — Print the maximum number of meetings in one room. A meeting may start exactly when another ends.

**Approach** — Select the earliest finishing compatible meeting each time. O(n log n) time.

**Sample input**

```text
5
1 3
2 4
3 5
0 7
5 6
```

**Sample output**

```text
3
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[][] intervals = new int[n][2];
        for (int i = 0; i < n; i++) {
            intervals[i][0] = sc.nextInt();
            intervals[i][1] = sc.nextInt();
        }

        Arrays.sort(intervals, Comparator.comparingInt(row -> row[1]));
        int lastEnd = Integer.MIN_VALUE, count = 0;
        for (int[] meeting : intervals) {
            if (meeting[0] >= lastEnd) {
                lastEnd = meeting[1];
                count++;
            }
        }
        System.out.println(count);
    }
}
```

[Top](#top) · [Topic list](#topic79) · [Next question →](#q083)

<a id="q083"></a>
### 83. Search a rotated sorted array

**Q2 · Medium** · [Sorting, searching and greedy algorithms](#topic79)

**Input** — Read `n k`, then `n` integers. The input is a rotation of a strictly increasing array with distinct values.

**Output** — Print the index of target `k`, or `-1` if absent.

**Approach** — At least one half is sorted. Check whether the target lies within that half. O(log n) search time after input.

**Sample input**

```text
7 0
4 5 6 7 0 1 2
```

**Sample output**

```text
4
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        int left = 0, right = n - 1;
        while (left <= right) {
            int mid = left + (right - left) / 2;
            if (a[mid] == k) {
                System.out.println(mid);
                return;
            }
            if (a[left] <= a[mid]) {
                if (a[left] <= k && k < a[mid]) right = mid - 1;
                else left = mid + 1;
            } else {
                if (a[mid] < k && k <= a[right]) left = mid + 1;
                else right = mid - 1;
            }
        }
        System.out.println(-1);
    }
}
```

[Top](#top) · [Topic list](#topic79) · [Next question →](#q084)

<a id="q084"></a>
### 84. First and last occurrence in a sorted array

**Q2 · Medium** · [Sorting, searching and greedy algorithms](#topic79)

**Input** — Read `n k`, then `n` integers. The values are sorted in nondecreasing order.

**Output** — Print the first and last indices of `k`, or `-1 -1` if absent.

**Approach** — Binary search for the first element at least k, then for the first element greater than k. O(log n) search time after input.

**Sample input**

```text
6 8
5 7 7 8 8 10
```

**Sample output**

```text
3 4
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        int first = bound(a, k, false);
        if (first == n || a[first] != k) {
            System.out.println("-1 -1");
        } else {
            int last = bound(a, k, true) - 1;
            System.out.println(first + " " + last);
        }
    }

    static int bound(int[] a, int k, boolean upper) {
        int left = 0, right = a.length;
        while (left < right) {
            int mid = left + (right - left) / 2;
            if (a[mid] < k || (upper && a[mid] == k)) left = mid + 1;
            else right = mid;
        }
        return left;
    }
}
```

[Top](#top) · [Topic list](#topic79) · [Next question →](#q085)

<a id="q085"></a>
### 85. Allocate books to minimize the maximum pages

**Q2 · Medium** · ★ Priority · [Sorting, searching and greedy algorithms](#topic79)

**Input** — Read `n k` for books and students, then `n` positive page counts in shelf order. Use `k >= 1`.

**Output** — Assign each student one nonempty contiguous block. Allocate every book once. Print the smallest possible largest block sum, or `-1` if impossible.

**Approach** — Binary search a page limit. A feasible partition using fewer than k blocks can be split further if k ≤ n. O(n log(total + 1)) time.

**Sample input**

```text
4 2
12 34 67 90
```

**Sample output**

```text
113
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        if (k > n) {
            System.out.println(-1);
            return;
        }

        long low = 0, high = 0;
        for (int x : a) {
            low = Math.max(low, x);
            high += x;
        }
        while (low < high) {
            long mid = low + (high - low) / 2;
            if (groupsNeeded(a, mid) <= k) high = mid;
            else low = mid + 1;
        }
        System.out.println(low);
    }

    static int groupsNeeded(int[] a, long limit) {
        int groups = 1;
        long used = 0;
        for (int x : a) {
            if (used + x > limit) {
                groups++;
                used = 0;
            }
            used += x;
        }
        return groups;
    }
}
```

[Top](#top) · [Topic list](#topic79) · [Next question →](#q086)

<a id="q086"></a>
### 86. Minimum ship capacity within D days

**Q2 · Medium** · [Sorting, searching and greedy algorithms](#topic79)

**Input** — Read `n D`, then `n` positive package weights in delivery order. Use `D >= 1`.

**Output** — Print the minimum daily capacity needed to deliver every package in order within at most D days. Packages cannot be split.

**Approach** — Binary search capacity and greedily fill each day. Each group represents one day. O(n log(total + 1)) time.

**Sample input**

```text
10 5
1 2 3 4 5 6 7 8 9 10
```

**Sample output**

```text
15
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();

        long low = 0, high = 0;
        for (int x : a) {
            low = Math.max(low, x);
            high += x;
        }
        while (low < high) {
            long mid = low + (high - low) / 2;
            if (groupsNeeded(a, mid) <= k) high = mid;
            else low = mid + 1;
        }
        System.out.println(low);
    }

    static int groupsNeeded(int[] a, long limit) {
        int groups = 1;
        long used = 0;
        for (int x : a) {
            if (used + x > limit) {
                groups++;
                used = 0;
            }
            used += x;
        }
        return groups;
    }
}
```

[Top](#top) · [Topic list](#topic79) · [Next question →](#q087)

<a id="q087"></a>
### 87. Kth largest element

**Q2 · Medium** · [Sorting, searching and greedy algorithms](#topic79)

**Input** — Read `n k`, then `n` integers. Use `1 <= k <= n`.

**Output** — Print the kth largest element, counting duplicates separately.

**Approach** — Keep the k largest values in a min-heap. Its root is the answer. O(n log(k + 1)) time.

**Sample input**

```text
6 2
3 2 1 5 6 4
```

**Sample output**

```text
5
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int k = sc.nextInt();
        PriorityQueue<Integer> heap = new PriorityQueue<>();
        for (int i = 0; i < n; i++) {
            heap.add(sc.nextInt());
            if (heap.size() > k) heap.remove();
        }
        System.out.println(heap.element());
    }
}
```

[Top](#top) · [Topic list](#topic79) · [Next question →](#q088)

<a id="q088"></a>
### 88. Largest concatenated number

**Q2 · Medium** · [Sorting, searching and greedy algorithms](#topic79)

**Input** — Read `n`, then `n` integers. Values are nonnegative.

**Output** — Arrange all numbers to form the largest decimal string. If all are zero, print a single `0`.

**Approach** — Order each pair by comparing the two possible concatenations. O(n log n) comparisons.

**Sample input**

```text
5
3 30 34 5 9
```

**Sample output**

```text
9534330
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        String[] parts = new String[n];
        for (int i = 0; i < n; i++) parts[i] = Integer.toString(sc.nextInt());
        Arrays.sort(parts, (x, y) -> (y + x).compareTo(x + y));
        System.out.println(parts[0].equals("0") ? "0" : String.join("", parts));
    }
}
```

[Top](#top) · [Topic list](#topic79) · [Next question →](#q089)

---

<a id="topic89"></a>
## Matrices and grids

**Q2 · Medium** · Questions 89–94 · [All topics](#top)

- [89. Spiral traversal](#q089) ★
- [90. Rotate a square matrix clockwise](#q090) ★
- [91. Set matrix zeroes](#q091)
- [92. Search a row-wise and column-wise sorted matrix](#q092)
- [93. Minimum path sum in a grid](#q093)
- [94. Number of islands](#q094)

<a id="q089"></a>
### 89. Spiral traversal

**Q2 · Medium** · ★ Priority · [Matrices and grids](#topic89)

**Input** — Read `r c`, then `r` rows of `c` integers.

**Output** — Print all entries clockwise in spiral order beginning at the top left.

**Approach** — Visit the outer boundary and shrink all four sides. Handle a final single row or column only once. O(r × c) time.

**Sample input**

```text
3 4
1 2 3 4
5 6 7 8
9 10 11 12
```

**Sample output**

```text
1 2 3 4 8 12 11 10 9 5 6 7
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int r = sc.nextInt();
        int c = sc.nextInt();
        int[][] a = new int[r][c];
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++) a[i][j] = sc.nextInt();
        }
        int top = 0, bottom = r - 1, left = 0, right = c - 1;
        StringJoiner out = new StringJoiner(" ");
        while (top <= bottom && left <= right) {
            for (int j = left; j <= right; j++) out.add(Integer.toString(a[top][j]));
            for (int i = top + 1; i <= bottom; i++) out.add(Integer.toString(a[i][right]));
            if (top < bottom) {
                for (int j = right - 1; j >= left; j--) out.add(Integer.toString(a[bottom][j]));
            }
            if (left < right) {
                for (int i = bottom - 1; i > top; i--) out.add(Integer.toString(a[i][left]));
            }
            top++;
            bottom--;
            left++;
            right--;
        }
        System.out.println(out);
    }
}
```

[Top](#top) · [Topic list](#topic89) · [Next question →](#q090)

<a id="q090"></a>
### 90. Rotate a square matrix clockwise

**Q2 · Medium** · ★ Priority · [Matrices and grids](#topic89)

**Input** — Read `n`, then `n` rows of `n` integers.

**Output** — Print the matrix after a 90-degree clockwise rotation.

**Approach** — Transpose across the main diagonal, then reverse each row. O(n²) time.

**Sample input**

```text
3
1 2 3
4 5 6
7 8 9
```

**Sample output**

```text
7 4 1
8 5 2
9 6 3
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int r = sc.nextInt(), c = r;
        int[][] a = new int[r][c];
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++) a[i][j] = sc.nextInt();
        }
        for (int i = 0; i < r; i++) {
            for (int j = i + 1; j < c; j++) {
                int temp = a[i][j];
                a[i][j] = a[j][i];
                a[j][i] = temp;
            }
        }
        for (int[] row : a) {
            for (int l = 0, h = c - 1; l < h; l++, h--) {
                int temp = row[l];
                row[l] = row[h];
                row[h] = temp;
            }
        }
        StringBuilder out = new StringBuilder();
        for (int[] row : a) {
            for (int j = 0; j < row.length; j++) {
                if (j > 0) out.append(' ');
                out.append(row[j]);
            }
            out.append('\n');
        }
        System.out.println(out.toString().stripTrailing());
    }
}
```

[Top](#top) · [Topic list](#topic89) · [Next question →](#q091)

<a id="q091"></a>
### 91. Set matrix zeroes

**Q2 · Medium** · [Matrices and grids](#topic89)

**Input** — Read `r c`, then `r` rows of `c` integers.

**Output** — If an original cell is zero, set its entire row and column to zero. Print the resulting matrix.

**Approach** — Mark rows and columns first. A separate pass prevents new zeroes from triggering further changes. O(r × c) time.

**Sample input**

```text
3 3
1 1 1
1 0 1
1 1 1
```

**Sample output**

```text
1 0 1
0 0 0
1 0 1
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int r = sc.nextInt();
        int c = sc.nextInt();
        int[][] a = new int[r][c];
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++) a[i][j] = sc.nextInt();
        }
        boolean[] rows = new boolean[r], cols = new boolean[c];
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++) {
                if (a[i][j] == 0) {
                    rows[i] = true;
                    cols[j] = true;
                }
            }
        }
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++) {
                if (rows[i] || cols[j]) a[i][j] = 0;
            }
        }
        StringBuilder out = new StringBuilder();
        for (int[] row : a) {
            for (int j = 0; j < row.length; j++) {
                if (j > 0) out.append(' ');
                out.append(row[j]);
            }
            out.append('\n');
        }
        System.out.println(out.toString().stripTrailing());
    }
}
```

[Top](#top) · [Topic list](#topic89) · [Next question →](#q092)

<a id="q092"></a>
### 92. Search a row-wise and column-wise sorted matrix

**Q2 · Medium** · [Matrices and grids](#topic89)

**Input** — Read `r c`, then `r` rows of `c` integers. Each row and column is nondecreasing. Read the target after the matrix.

**Output** — Print `YES` if the target occurs, otherwise `NO`.

**Approach** — Start at the top right. Eliminate one column if too large or one row if too small. O(r + c) search time after input.

**Sample input**

```text
3 3
1 4 7
2 5 8
3 6 9
6
```

**Sample output**

```text
YES
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int r = sc.nextInt();
        int c = sc.nextInt();
        int[][] a = new int[r][c];
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++) a[i][j] = sc.nextInt();
        }
        int target = sc.nextInt();
        int i = 0, j = c - 1;
        while (i < r && j >= 0) {
            if (a[i][j] == target) {
                System.out.println("YES");
                return;
            }
            if (a[i][j] > target) j--;
            else i++;
        }
        System.out.println("NO");
    }
}
```

[Top](#top) · [Topic list](#topic89) · [Next question →](#q093)

<a id="q093"></a>
### 93. Minimum path sum in a grid

**Q2 · Medium** · [Matrices and grids](#topic89)

**Input** — Read `r c`, then `r` rows of `c` integers.

**Output** — Move only right or down from the top left to the bottom right. Print the minimum sum, including both endpoints.

**Approach** — Keep a row of minimum costs. Before overwriting a position it holds the cost from above. O(r × c) time and O(c) extra space.

**Sample input**

```text
3 3
1 3 1
1 5 1
4 2 1
```

**Sample output**

```text
7
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int r = sc.nextInt();
        int c = sc.nextInt();
        long[] dp = new long[c];
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++) {
                int x = sc.nextInt();
                if (i == 0 && j == 0) dp[j] = x;
                else if (i == 0) dp[j] = dp[j - 1] + x;
                else if (j == 0) dp[j] += x;
                else dp[j] = Math.min(dp[j - 1], dp[j]) + x;
            }
        }
        System.out.println(dp[c - 1]);
    }
}
```

[Top](#top) · [Topic list](#topic89) · [Next question →](#q094)

<a id="q094"></a>
### 94. Number of islands

**Q2 · Medium** · [Matrices and grids](#topic89)

**Input** — Read `r c`, then `r` rows of `c` integers. A 1 means land and a 0 means water.

**Output** — Print the number of land components using up, down, left and right connections. Diagonals do not connect.

**Approach** — Start a breadth-first search at each unvisited land cell and mark each cell as water when queued. O(r × c) time.

**Sample input**

```text
4 5
1 1 0 0 0
1 0 0 1 1
0 0 0 0 1
1 0 1 0 0
```

**Sample output**

```text
4
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int r = sc.nextInt();
        int c = sc.nextInt();
        int[][] a = new int[r][c];
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++) a[i][j] = sc.nextInt();
        }
        int islands = 0;
        for (int i = 0; i < r; i++) {
            for (int j = 0; j < c; j++) {
                if (a[i][j] == 1) {
                    islands++;
                    visit(a, i, j);
                }
            }
        }
        System.out.println(islands);
    }

    static void visit(int[][] a, int row, int col) {
        int r = a.length, c = a[0].length;
        int[] dir = {-1, 0, 1, 0, -1};
        ArrayDeque<Integer> queue = new ArrayDeque<>();
        a[row][col] = 0;
        queue.add(row * c + col);
        while (!queue.isEmpty()) {
            int cell = queue.remove();
            for (int k = 0; k < 4; k++) {
                int x = cell / c + dir[k], y = cell % c + dir[k + 1];
                if (x >= 0 && x < r && y >= 0 && y < c && a[x][y] == 1) {
                    a[x][y] = 0;
                    queue.add(x * c + y);
                }
            }
        }
    }
}
```

[Top](#top) · [Topic list](#topic89) · [Next question →](#q095)

---

<a id="topic95"></a>
## Stacks, hashing and strings

**Q2 · Medium** · Questions 95–100 · [All topics](#top)

- [95. Balanced parentheses and brackets](#q095) ★
- [96. Next greater element to the right](#q096)
- [97. Longest palindromic substring](#q097) ★
- [98. Group anagrams](#q098)
- [99. Minimum replacements to make two strings anagrams](#q099)
- [100. Longest consecutive sequence](#q100) ★

<a id="q095"></a>
### 95. Balanced parentheses and brackets

**Q2 · Medium** · ★ Priority · [Stacks, hashing and strings](#topic95)

**Input** — Read one line containing only `()[]{}`.

**Output** — Print `YES` if every bracket closes in the correct order, otherwise `NO`.

**Approach** — Push the expected closing character at each opening bracket, then compare each closer with the stack top. O(n) time.

**Sample input**

```text
{[()]}
```

**Sample output**

```text
YES
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        Deque<Character> expected = new ArrayDeque<>();
        for (char ch : s.toCharArray()) {
            if (ch == '(') expected.push(')');
            else if (ch == '[') expected.push(']');
            else if (ch == '{') expected.push('}');
            else if (expected.isEmpty() || expected.pop() != ch) {
                System.out.println("NO");
                return;
            }
        }
        System.out.println(expected.isEmpty() ? "YES" : "NO");
    }
}
```

[Top](#top) · [Topic list](#topic95) · [Next question →](#q096)

<a id="q096"></a>
### 96. Next greater element to the right

**Q2 · Medium** · [Stacks, hashing and strings](#topic95)

**Input** — Read `n`, then `n` integers.

**Output** — For each position, print the first strictly greater value to its right, or `-1` if absent.

**Approach** — Scan from the right. Pop smaller or equal values because the current value blocks them. Each value enters and leaves the stack at most once. O(n) time.

**Sample input**

```text
5
4 5 2 10 8
```

**Sample output**

```text
5 10 10 -1 -1
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int[] a = new int[n];
        for (int i = 0; i < n; i++) a[i] = sc.nextInt();
        Deque<Integer> stack = new ArrayDeque<>();
        for (int i = n - 1; i >= 0; i--) {
            int x = a[i];
            while (!stack.isEmpty() && stack.peek() <= x) stack.pop();
            a[i] = stack.isEmpty() ? -1 : stack.peek();
            stack.push(x);
        }
        StringJoiner out = new StringJoiner(" ");
        for (int x : a) out.add(Integer.toString(x));
        System.out.println(out);
    }
}
```

[Top](#top) · [Topic list](#topic95) · [Next question →](#q097)

<a id="q097"></a>
### 97. Longest palindromic substring

**Q2 · Medium** · ★ Priority · [Stacks, hashing and strings](#topic95)

**Input** — Read one full line.

**Output** — Print the longest contiguous palindrome. Break ties by earliest start. An empty input line gives an empty output line.

**Approach** — Expand around each character and each gap. Keep only a strictly longer palindrome. O(n²) time and O(1) extra working space.

**Sample input**

```text
babad
```

**Sample output**

```text
bab
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        int start = 0, best = 0;
        for (int i = 0; i < s.length(); i++) {
            int odd = length(s, i, i);
            int even = length(s, i, i + 1);
            int size = Math.max(odd, even);
            if (size > best) {
                best = size;
                start = i - (size - 1) / 2;
            }
        }
        System.out.println(s.substring(start, start + best));
    }

    static int length(String s, int left, int right) {
        while (left >= 0 && right < s.length() && s.charAt(left) == s.charAt(right)) {
            left--;
            right++;
        }
        return right - left - 1;
    }
}
```

[Top](#top) · [Topic list](#topic95) · [Next question →](#q098)

<a id="q098"></a>
### 98. Group anagrams

**Q2 · Medium** · [Stacks, hashing and strings](#topic95)

**Input** — Read `n` followed by `n` words separated by whitespace.

**Output** — Print each group on a separate line. Preserve the first appearance order of groups and the input order within each group.

**Approach** — Sort each word’s characters to get its key. A LinkedHashMap keeps the output stable. O(n × L log(L + 1)) time for maximum word length L.

**Sample input**

```text
6
eat tea tan ate nat bat
```

**Sample output**

```text
eat tea ate
tan nat
bat
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        Map<String, List<String>> groups = new LinkedHashMap<>();
        for (int i = 0; i < n; i++) {
            String word = sc.next();
            char[] chars = word.toCharArray();
            Arrays.sort(chars);
            String key = new String(chars);
            groups.computeIfAbsent(key, k -> new ArrayList<>()).add(word);
        }
        for (List<String> group : groups.values()) {
            System.out.println(String.join(" ", group));
        }
    }
}
```

[Top](#top) · [Topic list](#topic95) · [Next question →](#q099)

<a id="q099"></a>
### 99. Minimum replacements to make two strings anagrams

**Q2 · Medium** · [Stacks, hashing and strings](#topic95)

**Input** — Read two full lines.

**Output** — Print the fewest character replacements in the first line to make it an anagram of the second. If lengths differ, print `-1`.

**Approach** — Each surplus character in the first string can replace exactly one missing character. Sum only positive differences. O(n + m) time.

**Sample input**

```text
bab
aba
```

**Sample output**

```text
1
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        String s = sc.nextLine();
        String t = sc.nextLine();
        if (s.length() != t.length()) {
            System.out.println(-1);
            return;
        }
        int[] diff = new int[128];
        for (int i = 0; i < s.length(); i++) {
            diff[s.charAt(i)]++;
            diff[t.charAt(i)]--;
        }
        int changes = 0;
        for (int count : diff) changes += Math.max(0, count);
        System.out.println(changes);
    }
}
```

[Top](#top) · [Topic list](#topic95) · [Next question →](#q100)

<a id="q100"></a>
### 100. Longest consecutive sequence

**Q2 · Medium** · ★ Priority · [Stacks, hashing and strings](#topic95)

**Input** — Read `n`, then `n` integers.

**Output** — Print the largest number of consecutive distinct integers present in any order. Ignore duplicates.

**Approach** — Start counting only at values that lack a predecessor. Store int inputs as long to avoid wrapping at integer limits. O(n) expected time.

**Sample input**

```text
7
100 4 200 1 3 2 2
```

**Sample output**

```text
4
```

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt(), best = 0;
        Set<Long> values = new HashSet<>();
        for (int i = 0; i < n; i++) values.add((long) sc.nextInt());
        for (long x : values) {
            if (values.contains(x - 1)) continue;
            int length = 1;
            while (values.contains(x + length)) length++;
            best = Math.max(best, length);
        }
        System.out.println(best);
    }
}
```

[Top](#top) · [Topic list](#topic95)

---

<a id="sources"></a>
## Unofficial question recollections

These links identify the five reported problem themes. The examples, output conventions and Java implementations in this guide are for practice. The other 95 questions are related exercises.

- [January 2025 · Fencing rods and ABC permutations](https://github.com/Aditya-Mishra19/TCS-TAG-EXAM-2025)
- [2025 · Equal subarray sums](https://github.com/aryanbarde80/TCS-TAG-2026/blob/main/PYQ-2025-Learning-With-Ram/solution2.cpp)
- [January 2026 · Prime factors and chemical selection](https://github.com/aryanbarde80/TCS-TAG-2026/tree/main/PYQ-2026-Jan-12-Shift2)

[Back to the guide](#top)
