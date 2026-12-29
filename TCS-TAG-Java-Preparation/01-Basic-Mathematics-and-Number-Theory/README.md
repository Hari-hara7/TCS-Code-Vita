# Basic Mathematics and Number Theory

- **Questions:** 20 (Q1–Q20)
- **Difficulty:** 15 Easy, 5 Medium (practice classification)
- **Overview:** Divisibility, primes, Euclid's algorithm, digit processing, and elementary sequences.
- **Concepts:** Loops, conditionals, modular arithmetic, `long`, and boundary handling.

Each exercise below defines its own standard input and output. These are practice formulations, not official TCS statements. Unless stated otherwise, integers fit in signed 64-bit values and ranges are inclusive.

## Q1. Check whether a number is prime
**Difficulty:** Easy. **Statement:** Print `Prime` if n is prime, otherwise `Not Prime`. **Input:** One integer n. **Output:** One label. **Sample input:** `7` **Sample output:** `Prime`. **Constraints:** -10^9 ≤ n ≤ 10^9. **Assumption:** Values below 2 are not prime.

Trial division only needs to check divisors through √n. Check `i <= n / i` to avoid overflow.
```java
import java.util.*;
public class Main {
  public static void main(String[] args) {
    Scanner sc = new Scanner(System.in); long n = sc.nextLong(); boolean prime = n >= 2;
    for (long i = 2; prime && i <= n / i; i++) if (n % i == 0) prime = false;
    System.out.println(prime ? "Prime" : "Not Prime");
  }
}
```
**Dry run:** For 7, test 2; no divisor, so print Prime. **Complexity:** O(√n) time, O(1) space. **Edge cases:** n < 2, 2, a large prime, a perfect square.

## Q2. Print all prime numbers in a given range
**Difficulty:** Easy. **Statement:** Print primes from inclusive L to R, one space separated line; print an empty line if none. **Input:** L R. **Output:** Prime values. **Sample input:** `10 20` **Sample output:** `11 13 17 19`. **Constraints:** -10^6 ≤ L ≤ R ≤ 10^6.
Test each candidate by trial division.
```java
import java.util.*;
public class Main {
  static boolean prime(int n) { if (n < 2) return false; for (int d=2; d<=n/d; d++) if(n%d==0)return false; return true; }
  public static void main(String[] args) { Scanner s=new Scanner(System.in); int l=s.nextInt(),r=s.nextInt(); StringJoiner out=new StringJoiner(" "); for(int x=Math.max(2,l);x<=r;x++)if(prime(x))out.add(""+x); System.out.println(out); }
}
```
**Dry run:** Candidates 10 through 20 produce 11, 13, 17, 19. **Complexity:** O((R−L+1)√R), O(1) auxiliary space. **Edges:** Reversed range is excluded by constraints; no primes; L < 2.

## Q3. Find all prime factors of a number
**Difficulty:** Easy. **Statement:** Print prime factors with multiplicity in ascending order. **Input:** Positive n. **Output:** Space-separated factors. **Sample input:** `84` **Sample output:** `2 2 3 7`. **Constraints:** 1 ≤ n ≤ 10^12.
Repeatedly divide by each candidate factor.
```java
import java.util.*;
public class Main {
  public static void main(String[] args) { Scanner s=new Scanner(System.in); long n=s.nextLong(); StringJoiner o=new StringJoiner(" "); for(long p=2;p<=n/p;p++)while(n%p==0){o.add(""+p);n/=p;} if(n>1)o.add(""+n); System.out.println(o); }
}
```
**Dry run:** 84 divides by 2 twice, then 3, leaving 7. **Complexity:** O(√n) time, O(number of factors) output space. **Edges:** n=1 prints an empty line; prime n prints itself.

## Q4. Prime factorization in ascending order
**Difficulty:** Easy. **Statement:** Print each distinct prime factor and its exponent as `p^e`, ascending by p. **Input:** Positive n. **Output:** Space-separated terms. **Sample input:** `360` **Sample output:** `2^3 3^2 5^1`. **Constraints:** 1 ≤ n ≤ 10^12. **Assumption:** For n=1, print `1`.
Count each factor while dividing.
```java
import java.util.*;
public class Main {
  public static void main(String[] args) { Scanner s=new Scanner(System.in); long n=s.nextLong(); StringJoiner o=new StringJoiner(" "); for(long p=2;p<=n/p;p++){int e=0;while(n%p==0){n/=p;e++;}if(e>0)o.add(p+"^"+e);}if(n>1)o.add(n+"^1");System.out.println(n==1&&o.length()==0?"1":o); }
}
```
**Dry run:** 360 = 2³·3²·5. **Complexity:** O(√n), O(number of distinct factors). **Edges:** n=1, prime n, repeated powers.

## Q5. Find the GCD of two numbers
**Difficulty:** Easy. **Statement:** Print the nonnegative greatest common divisor. **Input:** Two signed integers. **Output:** GCD. **Sample input:** `48 18` **Sample output:** `6`. **Constraints:** |a|, |b| ≤ 10^18.
Apply Euclid's remainder algorithm to absolute values.
```java
import java.util.*;
public class Main {
  public static void main(String[] args) { Scanner s=new Scanner(System.in); long a=Math.abs(s.nextLong()),b=Math.abs(s.nextLong());while(b!=0){long t=a%b;a=b;b=t;}System.out.println(a); }
}
```
**Dry run:** (48,18)→(18,12)→(12,6)→(6,0). **Complexity:** O(log min(a,b)), O(1). **Edges:** one input zero; both zero gives 0.

## Q6. Find the LCM of two numbers
**Difficulty:** Easy. **Statement:** Print the nonnegative least common multiple; define LCM(0,x)=0. **Input:** Two integers. **Output:** LCM. **Sample input:** `12 18` **Sample output:** `36`. **Constraints:** absolute inputs ≤ 10^9.
Compute `abs(a / gcd(a,b) * b)` to reduce overflow risk.
```java
import java.util.*;
public class Main {
  static long gcd(long a,long b){while(b!=0){long t=a%b;a=b;b=t;}return a;}
  public static void main(String[] z){Scanner s=new Scanner(System.in);long a=s.nextLong(),b=s.nextLong();long g=gcd(Math.abs(a),Math.abs(b));System.out.println(g==0?0:Math.abs(a/g*b));}
}
```
**Dry run:** gcd(12,18)=6, then 12/6×18=36. **Complexity:** O(log min), O(1). **Edges:** zero inputs; negatives.

## Q7. Find the GCD and LCM of an array
**Difficulty:** Medium. **Statement:** Print array GCD and LCM on one line. **Input:** n followed by n integers. **Output:** `gcd lcm`. **Sample input:** `3 4 6 8` **Sample output:** `2 24`. **Constraints:** 1≤n≤100, values 0..10^6. **Assumption:** LCM is computed in `long`.
Fold gcd and lcm across the array.
```java
import java.util.*;
public class Main {
  static long g(long a,long b){while(b!=0){long t=a%b;a=b;b=t;}return a;}
  public static void main(String[] z){Scanner s=new Scanner(System.in);int n=s.nextInt();long gcd=0,lcm=1;for(int i=0;i<n;i++){long x=s.nextLong();gcd=g(gcd,x);lcm=(lcm==0||x==0)?0:lcm/g(lcm,x)*x;}System.out.println(gcd+" "+lcm);}
}
```
**Dry run:** gcd fold gives 2; lcm fold gives 24. **Complexity:** O(n log M), O(1). **Edges:** zeros; n=1; LCM overflow outside stated limits.

## Q8. Check whether a number is a perfect number
**Difficulty:** Easy. **Statement:** A positive n is perfect when its positive proper divisors sum to n. Print `Yes` or `No`. **Input:** n. **Output:** label. **Sample input:** `28` **Sample output:** `Yes`. **Constraints:** 1≤n≤10^9.
Sum divisor pairs up to √n, excluding n itself.
```java
import java.util.*;
public class Main {
  public static void main(String[] z){Scanner s=new Scanner(System.in);long n=s.nextLong(),sum=0;if(n>1)sum=1;for(long d=2;d<=n/d;d++)if(n%d==0){sum+=d;if(d!=n/d)sum+=n/d;}System.out.println(n>1&&sum==n?"Yes":"No");}
}
```
**Dry run:** Proper divisors of 28 sum 1+2+4+7+14=28. **Complexity:** O(√n), O(1). **Edges:** 1 is not perfect; prime values.

## Q9. Check whether a number is an Armstrong number
**Difficulty:** Easy. **Statement:** n is Armstrong if the sum of each decimal digit raised to the number of digits equals n. Print Yes/No. **Input:** Nonnegative n. **Output:** label. **Sample input:** `153` **Sample output:** `Yes`. **Constraints:** 0≤n≤10^9.
Extract digits and compute powers using integer multiplication.
```java
import java.util.*;
public class Main {
  static long pow(int a,int b){long r=1;while(b-->0)r*=a;return r;}
  public static void main(String[] z){Scanner s=new Scanner(System.in);long n=s.nextLong(),x=n,sum=0;int k=Long.toString(n).length();do{sum+=pow((int)(x%10),k);x/=10;}while(x>0);System.out.println(sum==n?"Yes":"No");}
}
```
**Dry run:** 1³+5³+3³=153. **Complexity:** O(d²) with simple exponent loop, O(1). **Edges:** 0 and single-digit numbers are Armstrong.

## Q10. Check whether a number is a palindrome
**Difficulty:** Easy. **Statement:** Print Yes if decimal representation reads the same backward; negative values are not palindromes. **Input:** Integer n. **Output:** label. **Sample input:** `12321` **Sample output:** `Yes`. **Constraints:** -10^18≤n≤10^18.
Reverse digits and compare.
```java
import java.util.*;
public class Main {
  public static void main(String[] z){Scanner s=new Scanner(System.in);long n=s.nextLong(),x=n,r=0;if(n>=0)while(x>0){r=r*10+x%10;x/=10;}System.out.println(n>=0&&r==n?"Yes":"No");}
}
```
**Dry run:** 12321 reverses to 12321. **Complexity:** O(d), O(1). **Edges:** zero is palindrome; negatives are not.

## Q11. Check whether a number is a strong number
**Difficulty:** Easy. **Statement:** Print Yes if n equals the sum of factorials of its decimal digits. **Input:** Nonnegative n. **Output:** label. **Sample input:** `145` **Sample output:** `Yes`. **Constraints:** 0≤n≤10^9.
Precompute digit factorials and sum them.
```java
import java.util.*;
public class Main {
  public static void main(String[] z){Scanner s=new Scanner(System.in);long n=s.nextLong(),x=n,sum=0;int[] f={1,1,2,6,24,120,720,5040,40320,362880};do{sum+=f[(int)(x%10)];x/=10;}while(x>0);System.out.println(sum==n?"Yes":"No");}
}
```
**Dry run:** 1!+4!+5!=145. **Complexity:** O(d), O(1). **Edges:** 1 and 2 are strong; zero digit contributes 1.

## Q12. Find the sum of digits of a number
**Difficulty:** Easy. **Statement:** Print the sum of decimal digits, ignoring a negative sign. **Input:** Signed integer n. **Output:** Nonnegative digit sum. **Sample input:** `-508` **Sample output:** `13`. **Constraints:** |n|≤10^18.
Repeatedly take the last digit.
```java
import java.util.*;
public class Main {
  public static void main(String[] z){Scanner s=new Scanner(System.in);long n=Math.abs(s.nextLong()),sum=0;while(n>0){sum+=n%10;n/=10;}System.out.println(sum);}
}
```
**Dry run:** 8+0+5=13. **Complexity:** O(d), O(1). **Edges:** 0 gives 0.

## Q13. Reverse a number
**Difficulty:** Easy. **Statement:** Reverse decimal digits, preserving the sign; leading zeros in the reversed result disappear. **Input:** Signed integer. **Output:** Reversed value. **Sample input:** `-120` **Sample output:** `-21`. **Constraints:** absolute input≤10^9.
Accumulate last digits into a result.
```java
import java.util.*;
public class Main {
  public static void main(String[] z){Scanner s=new Scanner(System.in);long n=s.nextLong(),x=Math.abs(n),r=0;while(x>0){r=r*10+x%10;x/=10;}System.out.println(n<0?-r:r);}
}
```
**Dry run:** 120 becomes 21; sign is restored. **Complexity:** O(d), O(1). **Edges:** 0; trailing zeros; stated bound avoids overflow.

## Q14. Count the number of digits
**Difficulty:** Easy. **Statement:** Print the number of digits in the absolute decimal representation; zero has one digit. **Input:** Signed n. **Output:** Count. **Sample input:** `-902` **Sample output:** `3`. **Constraints:** |n|≤10^18.
Divide by ten until no digits remain.
```java
import java.util.*;
public class Main {
  public static void main(String[] z){Scanner s=new Scanner(System.in);long n=Math.abs(s.nextLong());int c=0;do{c++;n/=10;}while(n>0);System.out.println(c);}
}
```
**Dry run:** 902 is divided three times. **Complexity:** O(d), O(1). **Edges:** zero counts as one.

## Q15. Find factorial of a number
**Difficulty:** Easy. **Statement:** Print n! for nonnegative n. **Input:** n. **Output:** Exact factorial. **Sample input:** `5` **Sample output:** `120`. **Constraints:** 0≤n≤100.
Use BigInteger so the full stated range is exact.
```java
import java.util.*;import java.math.*;
public class Main {
  public static void main(String[] z){Scanner s=new Scanner(System.in);int n=s.nextInt();BigInteger f=BigInteger.ONE;for(int i=2;i<=n;i++)f=f.multiply(BigInteger.valueOf(i));System.out.println(f);}
}
```
**Dry run:** Start at 1, multiply by 2,3,4,5 to get 120. **Complexity:** O(n) multiplications, O(n log n) result bits. **Edges:** 0! = 1.

## Q16. Find the Nth Fibonacci number
**Difficulty:** Easy. **Statement:** Use F0=0, F1=1 and print Fn. **Input:** n. **Output:** Fn. **Sample input:** `7` **Sample output:** `13`. **Constraints:** 0≤n≤92.
Iteratively keep the previous two terms.
```java
import java.util.*;
public class Main {
  public static void main(String[] z){Scanner s=new Scanner(System.in);int n=s.nextInt();long a=0,b=1;for(int i=0;i<n;i++){long t=a+b;a=b;b=t;}System.out.println(a);}
}
```
**Dry run:** F0..F7 = 0,1,1,2,3,5,8,13. **Complexity:** O(n), O(1). **Edges:** n=0 or 1; n≤92 fits long.

## Q17. Check whether a number is a power of 2
**Difficulty:** Easy. **Statement:** Print Yes if positive n is a power of two. **Input:** Signed integer n. **Output:** label. **Sample input:** `64` **Sample output:** `Yes`. **Constraints:** signed 64-bit.
A positive power of two has exactly one set bit.
```java
import java.util.*;
public class Main {
  public static void main(String[] z){Scanner s=new Scanner(System.in);long n=s.nextLong();System.out.println(n>0&&(n&(n-1))==0?"Yes":"No");}
}
```
**Dry run:** 64 is binary 1000000; 64 & 63 is zero. **Complexity:** O(1), O(1). **Edges:** zero and negatives are not powers.

## Q18. Find all divisors of a number
**Difficulty:** Easy. **Statement:** Print all positive divisors in ascending order. **Input:** Positive n. **Output:** Space-separated divisors. **Sample input:** `12` **Sample output:** `1 2 3 4 6 12`. **Constraints:** 1≤n≤10^12.
Collect small divisors ascending and paired divisors descending, then join.
```java
import java.util.*;
public class Main {
  public static void main(String[] z){Scanner s=new Scanner(System.in);long n=s.nextLong();ArrayList<Long>a=new ArrayList<>(),b=new ArrayList<>();for(long d=1;d<=n/d;d++)if(n%d==0){a.add(d);if(d!=n/d)b.add(n/d);}Collections.reverse(b);a.addAll(b);StringJoiner o=new StringJoiner(" ");for(long x:a)o.add(""+x);System.out.println(o);}
}
```
**Dry run:** Small divisors 1,2,3; paired values 12,6,4 are reversed and appended. **Complexity:** O(√n), O(number of divisors). **Edges:** n=1.

## Q19. Check whether two numbers are coprime
**Difficulty:** Easy. **Statement:** Print Yes if the absolute values have GCD 1. **Input:** Two integers. **Output:** label. **Sample input:** `14 25` **Sample output:** `Yes`. **Constraints:** absolute values≤10^18.
Use Euclid's algorithm; coprime means gcd equals one.
```java
import java.util.*;
public class Main {
  public static void main(String[] z){Scanner s=new Scanner(System.in);long a=Math.abs(s.nextLong()),b=Math.abs(s.nextLong());while(b!=0){long t=a%b;a=b;b=t;}System.out.println(a==1?"Yes":"No");}
}
```
**Dry run:** gcd(14,25)=1. **Complexity:** O(log min), O(1). **Edges:** zero with ±1 is coprime; (0,0) is not.

## Q20. Generate numbers satisfying multiple conditions in a range
**Difficulty:** Medium. **Statement:** Print numbers in [L,R] divisible by A or B, but not both. **Input:** L R A B, with positive A,B. **Output:** Matching numbers ascending, or an empty line. **Sample input:** `1 20 3 5` **Sample output:** `3 6 9 12 18`. **Constraints:** -10^6≤L≤R≤10^6; 1≤A,B≤10^6. **Assumption:** “Multiple conditions” is interpreted as exclusive divisibility by either divisor.
Check both divisibility predicates for each number.
```java
import java.util.*;
public class Main {
  public static void main(String[] z){Scanner s=new Scanner(System.in);int l=s.nextInt(),r=s.nextInt(),a=s.nextInt(),b=s.nextInt();StringJoiner o=new StringJoiner(" ");for(int x=l;x<=r;x++){boolean da=x%a==0,db=x%b==0;if(da^db)o.add(""+x);}System.out.println(o);}
}
```
**Dry run:** In 1..20, multiples of 3 excluding multiples of 5 are emitted. **Complexity:** O(R−L+1), O(output). **Edges:** no matches; negative range values; A=B yields no matches.
