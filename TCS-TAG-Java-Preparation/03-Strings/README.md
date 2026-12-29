# TCS TAG: Strings (Java 21), 49-67

**Question range:** Q49–Q67  
**Priority:** High  
**Language:** Java 21

## Questions

- [49. Reverse a String](#49-reverse-a-string)
- [50. Palindrome Check](#50-palindrome-check)
- [51. Count Vowels and Consonants](#51-count-vowels-and-consonants)
- [52. Frequency of Each Character](#52-frequency-of-each-character)
- [53. Duplicate Characters](#53-duplicate-characters)
- [54. First Non-Repeating Character](#54-first-non-repeating-character)
- [55. Remove Duplicate Characters](#55-remove-duplicate-characters)
- [56. Anagram Check](#56-anagram-check)
- [57. Reverse Words in a Sentence](#57-reverse-words-in-a-sentence)
- [58. Longest Word in a Sentence](#58-longest-word-in-a-sentence)
- [59. Most Frequent Character](#59-most-frequent-character)
- [60. Only Digits Check](#60-only-digits-check)
- [61. All Permutations](#61-all-permutations)
- [62. All Substrings](#62-all-substrings)
- [63. Longest Common Prefix](#63-longest-common-prefix)
- [64. Longest Substring Without Repeating Characters](#64-longest-substring-without-repeating-characters)
- [65. String Rotation Check](#65-string-rotation-check)
- [66. String Compression](#66-string-compression)
- [67. Minimum Replacements to Make All Characters Identical](#67-minimum-replacements-to-make-all-characters-identical)


Only `main` is `static`. `nextLine()` reads the whole line, so spaces are kept.

## 49. Reverse a String

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        System.out.println(new StringBuilder(s).reverse());
    }
}
```
**Input**
```
hello
```
**Output**
```
olleh
```

## 50. Palindrome Check

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        String rev = new StringBuilder(s).reverse().toString();
        System.out.println(s.equals(rev) ? "Palindrome" : "Not Palindrome");
    }
}
```
**Input**
```
madam
```
**Output**
```
Palindrome
```

## 51. Count Vowels and Consonants

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        int vowels = 0, consonants = 0;
        for (char ch : s.toLowerCase().toCharArray()) {
            if (ch >= 'a' && ch <= 'z') {
                if ("aeiou".indexOf(ch) >= 0) vowels++;
                else consonants++;
            }
        }
        System.out.println("Vowels = " + vowels);
        System.out.println("Consonants = " + consonants);
    }
}
```
**Input**
```
Hello World
```
**Output**
```
Vowels = 3
Consonants = 7
```

## 52. Frequency of Each Character

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        Map<Character, Integer> freq = new TreeMap<>();
        for (char ch : s.toCharArray()) freq.put(ch, freq.getOrDefault(ch, 0) + 1);
        for (char ch : freq.keySet()) System.out.println(ch + " = " + freq.get(ch));
    }
}
```
**Input**
```
banana
```
**Output**
```
a = 3
b = 1
n = 2
```

## 53. Duplicate Characters

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        Map<Character, Integer> freq = new TreeMap<>();
        for (char ch : s.toCharArray()) freq.put(ch, freq.getOrDefault(ch, 0) + 1);
        StringBuilder sb = new StringBuilder();
        for (char ch : freq.keySet()) {
            if (freq.get(ch) > 1) sb.append(ch).append(" ");
        }
        System.out.println(sb.toString().trim());
    }
}
```
**Input**
```
banana
```
**Output**
```
a n
```

## 54. First Non-Repeating Character

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        Map<Character, Integer> freq = new TreeMap<>();
        for (char ch : s.toCharArray()) freq.put(ch, freq.getOrDefault(ch, 0) + 1);
        for (char ch : s.toCharArray()) {
            if (freq.get(ch) == 1) {
                System.out.println(ch);
                return;
            }
        }
        System.out.println("No unique character");
    }
}
```
**Input**
```
swiss
```
**Output**
```
w
```

## 55. Remove Duplicate Characters

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        Set<Character> seen = new HashSet<>();
        StringBuilder sb = new StringBuilder();
        for (char ch : s.toCharArray()) {
            if (seen.add(ch)) sb.append(ch);
        }
        System.out.println(sb);
    }
}
```
**Input**
```
programming
```
**Output**
```
progamin
```

## 56. Anagram Check

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s1 = sc.next();
        String s2 = sc.next();
        char[] a = s1.toCharArray();
        char[] b = s2.toCharArray();
        Arrays.sort(a);
        Arrays.sort(b);
        System.out.println(Arrays.equals(a, b) ? "Anagram" : "Not Anagram");
    }
}
```
**Input**
```
listen silent
```
**Output**
```
Anagram
```

## 57. Reverse Words in a Sentence

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        String[] words = s.trim().split("\\s+");
        StringBuilder sb = new StringBuilder();
        for (int i = words.length - 1; i >= 0; i--) sb.append(words[i]).append(" ");
        System.out.println(sb.toString().trim());
    }
}
```
**Input**
```
I love coding
```
**Output**
```
coding love I
```

## 58. Longest Word in a Sentence

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        String longest = "";
        for (String word : s.trim().split("\\s+")) {
            if (word.length() > longest.length()) longest = word;
        }
        System.out.println(longest);
    }
}
```
**Input**
```
I love programming
```
**Output**
```
programming
```

## 59. Most Frequent Character

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        Map<Character, Integer> freq = new TreeMap<>();
        for (char ch : s.toCharArray()) freq.put(ch, freq.getOrDefault(ch, 0) + 1);
        char ans = ' ';
        int max = 0;
        for (char ch : freq.keySet()) {
            if (freq.get(ch) > max) {
                max = freq.get(ch);
                ans = ch;
            }
        }
        System.out.println(ans);
    }
}
```
**Input**
```
banana
```
**Output**
```
a
```

## 60. Only Digits Check

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        boolean valid = !s.isEmpty();
        for (char ch : s.toCharArray()) {
            if (ch < '0' || ch > '9') {
                valid = false;
                break;
            }
        }
        System.out.println(valid ? "Only digits" : "Contains other characters");
    }
}
```
**Input**
```
12345
```
**Output**
```
Only digits
```

## 61. All Permutations
Java has no `next_permutation`, so this uses backtracking.
```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        char[] c = s.toCharArray();
        Arrays.sort(c);
        permute(c, new boolean[c.length], new StringBuilder());
    }

    void permute(char[] c, boolean[] used, StringBuilder cur) {
        if (cur.length() == c.length) {
            System.out.println(cur);
            return;
        }
        for (int i = 0; i < c.length; i++) {
            if (used[i] || (i > 0 && c[i] == c[i - 1] && !used[i - 1])) continue;
            used[i] = true;
            cur.append(c[i]);
            permute(c, used, cur);
            cur.deleteCharAt(cur.length() - 1);
            used[i] = false;
        }
    }
}
```
**Input**
```
ABC
```
**Output**
```
ABC
ACB
BAC
BCA
CAB
CBA
```

## 62. All Substrings

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        for (int i = 0; i < s.length(); i++) {
            for (int j = i + 1; j <= s.length(); j++) {
                System.out.println(s.substring(i, j));
            }
        }
    }
}
```
**Input**
```
abc
```
**Output**
```
a
ab
abc
b
bc
c
```

## 63. Longest Common Prefix

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        String prefix = sc.next();
        for (int i = 1; i < n; i++) {
            String word = sc.next();
            while (!word.startsWith(prefix)) {
                prefix = prefix.substring(0, prefix.length() - 1);
            }
        }
        System.out.println(prefix);
    }
}
```
**Input**
```
3
flower flow flight
```
**Output**
```
fl
```

## 64. Longest Substring Without Repeating Characters

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        Map<Character, Integer> last = new HashMap<>();
        int left = 0, max = 0;
        for (int right = 0; right < s.length(); right++) {
            char ch = s.charAt(right);
            if (last.containsKey(ch)) left = Math.max(left, last.get(ch) + 1);
            last.put(ch, right);
            max = Math.max(max, right - left + 1);
        }
        System.out.println(max);
    }
}
```
**Input**
```
abcabcbb
```
**Output**
```
3
```

## 65. String Rotation Check

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s1 = sc.next();
        String s2 = sc.next();
        boolean rotation = s1.length() == s2.length() && (s1 + s1).contains(s2);
        System.out.println(rotation ? "Rotation" : "Not Rotation");
    }
}
```
**Input**
```
abcd cdab
```
**Output**
```
Rotation
```

## 66. String Compression

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        StringBuilder sb = new StringBuilder();
        int count = 1;
        for (int i = 1; i <= s.length(); i++) {
            if (i < s.length() && s.charAt(i) == s.charAt(i - 1)) {
                count++;
            } else {
                sb.append(s.charAt(i - 1)).append(count);
                count = 1;
            }
        }
        System.out.println(sb);
    }
}
```
**Input**
```
aaabbc
```
**Output**
```
a3b2c1
```

## 67. Minimum Replacements to Make All Characters Identical

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        new Main().solve();
    }

    void solve() {
        Scanner sc = new Scanner(System.in);
        String s = sc.hasNextLine() ? sc.nextLine() : "";
        Map<Character, Integer> freq = new TreeMap<>();
        for (char ch : s.toCharArray()) freq.put(ch, freq.getOrDefault(ch, 0) + 1);
        int max = 0;
        for (int x : freq.values()) max = Math.max(max, x);
        System.out.println(s.length() - max);
    }
}
```
**Input**
```
aabbb
```
**Output**
```
2
```

---

[Back to the preparation guide](../README.md)

