# TCS TAG Preparation: Basic Maths and Number Theory (Java)

**Question range:** Q1–Q20  
**Priority:** High  
**Language:** Java 21

## Questions

- [1. Check Prime](#1-check-prime)
- [2. Primes in a Range](#2-primes-in-a-range)
- [3. Distinct Prime Factors](#3-distinct-prime-factors)
- [4. Prime Factorization (Ascending)](#4-prime-factorization-ascending)
- [5. GCD of Two Numbers](#5-gcd-of-two-numbers)
- [6. LCM of Two Numbers](#6-lcm-of-two-numbers)
- [7. GCD and LCM of an Array](#7-gcd-and-lcm-of-an-array)
- [8. Perfect Number](#8-perfect-number)
- [9. Armstrong Number](#9-armstrong-number)
- [10. Palindrome Number](#10-palindrome-number)
- [11. Strong Number](#11-strong-number)
- [12. Sum of Digits](#12-sum-of-digits)
- [13. Reverse a Number](#13-reverse-a-number)
- [14. Count Digits](#14-count-digits)
- [15. Factorial](#15-factorial)
- [16. Nth Fibonacci](#16-nth-fibonacci)
- [17. Power of 2](#17-power-of-2)
- [18. All Divisors](#18-all-divisors)
- [19. Coprime Check](#19-coprime-check)
- [20. Numbers Satisfying Multiple Conditions](#20-numbers-satisfying-multiple-conditions)


**Format used:** class `Main`, `Scanner` input, no prompt messages, output only the answer. Check the class name and output text shown in your test, and match them exactly.

## 1. Check Prime

**Input:** One integer N  
**Logic:** Numbers below 2 are not prime. Try divisors up to √N.

```java
import java.util.*;

public class Main {
    static boolean isPrime(long x) {
        if (x < 2) return false;
        for (long i = 2; i <= x / i; i++) {
            if (x % i == 0) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        System.out.println(isPrime(n) ? "Prime" : "Not Prime");
    }
}
```

**Sample input**
```
29
```
**Output**
```
Prime
```

## 2. Primes in a Range

**Input:** Two integers L R  
**Logic:** Test every number from L to R.

```java
import java.util.*;

public class Main {
    static boolean isPrime(long x) {
        if (x < 2) return false;
        for (long i = 2; i <= x / i; i++) {
            if (x % i == 0) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long m = sc.nextLong();
        long low = Math.min(n, m), high = Math.max(n, m);
        StringBuilder sb = new StringBuilder();
        for (long i = low; i <= high; i++) {
            if (isPrime(i)) sb.append(i).append(" ");
        }
        System.out.println(sb.length() == 0 ? "None" : sb.toString().trim());
    }
}
```

**Sample input**
```
10 30
```
**Output**
```
11 13 17 19 23 29
```

## 3. Distinct Prime Factors

**Input:** One integer N (N > 1)  
**Logic:** When i divides N, print it once, then remove every copy of it.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        if (n < 2) {
            System.out.println("None");
            return;
        }
        StringBuilder sb = new StringBuilder();
        for (long i = 2; i <= n / i; i++) {
            if (n % i == 0) {
                sb.append(i).append(" ");
                while (n % i == 0) n /= i;
            }
        }
        if (n > 1) sb.append(n);
        System.out.println(sb.toString().trim());
    }
}
```

**Sample input**
```
360
```
**Output**
```
2 3 5
```

## 4. Prime Factorization (Ascending)

**Input:** One integer N (N > 1)  
**Logic:** Divide by the smallest i again and again. Repeated factors are printed.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        if (n < 2) {
            System.out.println("None");
            return;
        }
        StringBuilder sb = new StringBuilder();
        for (long i = 2; i <= n / i; i++) {
            while (n % i == 0) {
                sb.append(i).append(" ");
                n /= i;
            }
        }
        if (n > 1) sb.append(n);
        System.out.println(sb.toString().trim());
    }
}
```

**Sample input**
```
360
```
**Output**
```
2 2 2 3 3 5
```

## 5. GCD of Two Numbers

**Input:** Two integers A B  
**Logic:** Euclid: replace (a, b) with (b, a % b) until b is 0.

```java
import java.util.*;

public class Main {
    static long gcd(long a, long b) {
        a = Math.abs(a);
        b = Math.abs(b);
        while (b != 0) {
            long r = a % b;
            a = b;
            b = r;
        }
        return a;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long m = sc.nextLong();
        System.out.println(gcd(n, m));
    }
}
```

**Sample input**
```
24 36
```
**Output**
```
12
```

## 6. LCM of Two Numbers

**Input:** Two integers A B  
**Logic:** LCM = a / GCD × b. Divide first to avoid overflow.

```java
import java.util.*;

public class Main {
    static long gcd(long a, long b) {
        a = Math.abs(a);
        b = Math.abs(b);
        while (b != 0) {
            long r = a % b;
            a = b;
            b = r;
        }
        return a;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long m = sc.nextLong();
        if (n == 0 || m == 0) System.out.println(0);
        else System.out.println(Math.abs(n / gcd(n, m) * m));
    }
}
```

**Sample input**
```
24 36
```
**Output**
```
72
```

## 7. GCD and LCM of an Array

**Input:** N, then N integers  
**Logic:** Combine the elements one by one. Very large LCMs can overflow long.

```java
import java.util.*;

public class Main {
    static long gcd(long a, long b) {
        a = Math.abs(a);
        b = Math.abs(b);
        while (b != 0) {
            long r = a % b;
            a = b;
            b = r;
        }
        return a;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        if (n <= 0) {
            System.out.println("Invalid Input");
            return;
        }
        long g = 0, l = 1;
        for (int i = 0; i < n; i++) {
            if (!sc.hasNextLong()) {
                System.out.println("Invalid Input");
                return;
            }
            long x = Math.abs(sc.nextLong());
            g = gcd(g, x);
            if (x == 0 || l == 0) l = 0;
            else l = l / gcd(l, x) * x;
        }
        System.out.println(g + " " + l);
    }
}
```

**Sample input**
```
3
12 18 24
```
**Output**
```
6 72
```

## 8. Perfect Number

**Input:** One integer N  
**Logic:** Sum of divisors excluding N equals N (6 = 1+2+3).

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        long sum = (n > 1) ? 1 : 0;
        for (long i = 2; i <= n / i; i++) {
            if (n % i == 0) {
                sum += i;
                if (i != n / i) sum += n / i;
            }
        }
        System.out.println(n > 1 && sum == n ? "Perfect" : "Not Perfect");
    }
}
```

**Sample input**
```
28
```
**Output**
```
Perfect
```

## 9. Armstrong Number

**Input:** One integer N (N ≥ 0)  
**Logic:** Sum of each digit raised to the number of digits equals N.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        if (n < 0) {
            System.out.println("Not Armstrong");
            return;
        }
        int digits = String.valueOf(n).length();
        long sum = 0;
        for (long t = n; t > 0; t /= 10) {
            long d = t % 10, p = 1;
            for (int i = 0; i < digits; i++) p *= d;
            sum += p;
        }
        System.out.println(sum == n ? "Armstrong" : "Not Armstrong");
    }
}
```

**Sample input**
```
153
```
**Output**
```
Armstrong
```

## 10. Palindrome Number

**Input:** One integer N  
**Logic:** Reverse the digits and compare. Negative numbers are not palindromes.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        long rev = 0;
        for (long t = n; t > 0; t /= 10) {
            rev = rev * 10 + t % 10;
        }
        System.out.println(n >= 0 && rev == n ? "Palindrome" : "Not Palindrome");
    }
}
```

**Sample input**
```
1221
```
**Output**
```
Palindrome
```

## 11. Strong Number

**Input:** One integer N  
**Logic:** Sum of the factorials of the digits equals N (145 = 1!+4!+5!).

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        long sum = 0;
        for (long t = n; t > 0; t /= 10) {
            long fact = 1;
            for (int i = 2; i <= t % 10; i++) fact *= i;
            sum += fact;
        }
        System.out.println(n > 0 && sum == n ? "Strong" : "Not Strong");
    }
}
```

**Sample input**
```
145
```
**Output**
```
Strong
```

## 12. Sum of Digits

**Input:** One integer N  
**Logic:** Take the last digit with % 10, then remove it with / 10.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        long sum = 0;
        for (long t = Math.abs(n); t > 0; t /= 10) sum += t % 10;
        System.out.println(sum);
    }
}
```

**Sample input**
```
9875
```
**Output**
```
29
```

## 13. Reverse a Number

**Input:** One integer N  
**Logic:** Build the result digit by digit. Sign is kept; leading zeros drop (1200 → 21).

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        long rev = 0;
        for (long t = n; t != 0; t /= 10) rev = rev * 10 + t % 10;
        System.out.println(rev);
    }
}
```

**Sample input**
```
1200
```
**Output**
```
21
```

## 14. Count Digits

**Input:** One integer N  
**Logic:** do-while makes 0 count as 1 digit.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        int count = 0;
        do {
            count++;
            n /= 10;
        } while (n != 0);
        System.out.println(count);
    }
}
```

**Sample input**
```
100200
```
**Output**
```
6
```

## 15. Factorial

**Input:** One integer N (N ≥ 0)  
**Logic:** BigInteger, because long overflows after 20!.

```java
import java.util.*;
import java.math.BigInteger;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        if (n < 0) {
            System.out.println("Invalid Input");
            return;
        }
        BigInteger f = BigInteger.ONE;
        for (long i = 2; i <= n; i++) f = f.multiply(BigInteger.valueOf(i));
        System.out.println(f);
    }
}
```

**Sample input**
```
25
```
**Output**
```
15511210043330985984000000
```

## 16. Nth Fibonacci

**Input:** One integer N (starting F(0)=0, F(1)=1)  
**Logic:** Keep only the last two terms.

```java
import java.util.*;
import java.math.BigInteger;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        if (n < 0) {
            System.out.println("Invalid Input");
            return;
        }
        BigInteger a = BigInteger.ZERO, b = BigInteger.ONE;
        for (long i = 0; i < n; i++) {
            BigInteger c = a.add(b);
            a = b;
            b = c;
        }
        System.out.println(a);
    }
}
```

**Sample input**
```
10
```
**Output**
```
55
```

## 17. Power of 2

**Input:** One integer N  
**Logic:** A power of 2 has one set bit, so N & (N-1) is 0.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        System.out.println(n > 0 && (n & (n - 1)) == 0 ? "Yes" : "No");
    }
}
```

**Sample input**
```
64
```
**Output**
```
Yes
```

## 18. All Divisors

**Input:** One integer N (N > 0)  
**Logic:** Divisors come in pairs (i, N/i), so loop only to √N.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        if (n <= 0) {
            System.out.println("Invalid Input");
            return;
        }
        List<Long> small = new ArrayList<>();
        List<Long> big = new ArrayList<>();
        for (long i = 1; i <= n / i; i++) {
            if (n % i == 0) {
                small.add(i);
                if (i != n / i) big.add(n / i);
            }
        }
        Collections.reverse(big);
        small.addAll(big);
        StringBuilder sb = new StringBuilder();
        for (long d : small) sb.append(d).append(" ");
        System.out.println(sb.toString().trim());
    }
}
```

**Sample input**
```
36
```
**Output**
```
1 2 3 4 6 9 12 18 36
```

## 19. Coprime Check

**Input:** Two integers A B  
**Logic:** Coprime means GCD is 1.

```java
import java.util.*;

public class Main {
    static long gcd(long a, long b) {
        a = Math.abs(a);
        b = Math.abs(b);
        while (b != 0) {
            long r = a % b;
            a = b;
            b = r;
        }
        return a;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long m = sc.nextLong();
        System.out.println(gcd(n, m) == 1 ? "Coprime" : "Not Coprime");
    }
}
```

**Sample input**
```
8 15
```
**Output**
```
Coprime
```

## 20. Numbers Satisfying Multiple Conditions

**Input:** Two integers L R  
**Logic:** Example conditions: prime AND palindrome. Change only the `if` line for other conditions.

```java
import java.util.*;

public class Main {
    static boolean isPrime(long x) {
        if (x < 2) return false;
        for (long i = 2; i <= x / i; i++) {
            if (x % i == 0) return false;
        }
        return true;
    }

    static boolean isPalindrome(long x) {
        long rev = 0;
        for (long t = x; t > 0; t /= 10) rev = rev * 10 + t % 10;
        return x >= 0 && rev == x;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long n = sc.nextLong();
        if (!sc.hasNextLong()) {
            System.out.println("Invalid Input");
            return;
        }
        long m = sc.nextLong();
        long low = Math.min(n, m), high = Math.max(n, m);
        StringBuilder sb = new StringBuilder();
        for (long i = low; i <= high; i++) {
            if (isPrime(i) && isPalindrome(i)) sb.append(i).append(" ");
        }
        System.out.println(sb.length() == 0 ? "None" : sb.toString().trim());
    }
}
```

**Sample input**
```
1 200
```
**Output**
```
2 3 5 7 11 101 131 151 181 191
```

## Quick revision

- Digits: `n % 10` gets the last digit, `n / 10` removes it.
- Factors: loop `i <= n / i`.
- GCD: Euclid. LCM: `a / gcd * b`.
- Use `long` by default and `BigInteger` for factorials and large Fibonacci terms.

---

[Back to the preparation guide](../README.md)

