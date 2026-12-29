# Let's go bro! Now Q125–139: Greedy Algorithms in Java 21.

---

## Q125. Activity Selection Problem

**Approach:** Select the activity that finishes earliest, then choose the next activity that starts after it finishes.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] start = {1, 3, 0, 5, 8, 5};
        int[] end = {2, 4, 6, 7, 9, 9};

        int n = start.length;

        int[][] activities = new int[n][2];

        for (int i = 0; i < n; i++) {
            activities[i][0] = start[i];
            activities[i][1] = end[i];
        }

        Arrays.sort(activities,
            (a, b) -> Integer.compare(a[1], b[1]));

        int count = 1;
        int lastEnd = activities[0][1];

        for (int i = 1; i < n; i++) {
            if (activities[i][0] >= lastEnd) {
                count++;
                lastEnd = activities[i][1];
            }
        }

        System.out.println("Maximum activities: " + count);
    }
}
```

**Output:**

```text
Maximum activities: 4
```

**Time:** O(n log n)

**Space:** O(n)

## Q126. Fractional Knapsack

**Approach:** Select items with the highest value-to-weight ratio first. Fractions of items are allowed.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] weight = {10, 20, 30};
        int[] value = {60, 100, 120};

        int capacity = 50;

        double[][] items = new double[weight.length][2];

        for (int i = 0; i < weight.length; i++) {
            items[i][0] = value[i];
            items[i][1] = weight[i];
        }

        Arrays.sort(items,
            (a, b) -> Double.compare(
                b[0] / b[1], a[0] / a[1]
            ));

        double totalValue = 0;

        for (double[] item : items) {
            if (capacity == 0) {
                break;
            }

            if (item[1] <= capacity) {
                totalValue += item[0];
                capacity -= (int) item[1];
            } else {
                totalValue += item[0] *
                    capacity / item[1];

                capacity = 0;
            }
        }

        System.out.println("Maximum value: " + totalValue);
    }
}
```

**Output:**

```text
Maximum value: 240.0
```

**Time:** O(n log n)

**Space:** O(n)

## Q127. Minimum Number of Coins Required

**Approach:** Select the largest possible coin first.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] coins = {1, 2, 5, 10, 20, 50, 100};
        int amount = 93;

        Arrays.sort(coins);

        int count = 0;

        for (int i = coins.length - 1; i >= 0; i--) {
            while (amount >= coins[i]) {
                amount -= coins[i];
                count++;

                System.out.println("Coin: " + coins[i]);
            }
        }

        System.out.println("Minimum coins: " + count);
    }
}
```

**Output:**

```text
Coin: 50
Coin: 20
Coin: 20
Coin: 2
Coin: 1
Minimum coins: 5
```

**Time:** O(amount × number of coin types) in this implementation

**Space:** O(1)

**Important:** Greedy does not always give the minimum number of coins for arbitrary denominations. For example, coins {1, 3, 4} and amount 6 need two coins (3 + 3), whereas greedy chooses 4 + 1 + 1.

## Q128. Job Sequencing with Deadlines

**Approach:** Sort jobs by profit and schedule each job in the latest available slot before its deadline.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] deadline = {2, 1, 2, 1, 3};
        int[] profit = {100, 19, 27, 25, 15};

        int n = deadline.length;

        int[][] jobs = new int[n][2];

        int maxDeadline = 0;

        for (int i = 0; i < n; i++) {
            jobs[i][0] = deadline[i];
            jobs[i][1] = profit[i];

            maxDeadline = Math.max(maxDeadline, deadline[i]);
        }

        Arrays.sort(jobs,
            (a, b) -> Integer.compare(b[1], a[1]));

        boolean[] slots = new boolean[maxDeadline + 1];

        int totalProfit = 0;
        int count = 0;

        for (int[] job : jobs) {
            for (int j = Math.min(job[0], maxDeadline);
                 j >= 1; j--) {

                if (!slots[j]) {
                    slots[j] = true;
                    totalProfit += job[1];
                    count++;
                    break;
                }
            }
        }

        System.out.println("Jobs completed: " + count);
        System.out.println("Total profit: " + totalProfit);
    }
}
```

**Output:**

```text
Jobs completed: 3
Total profit: 142
```

**Time:** O(n log n + n × D), where D is maximum deadline

**Space:** O(n + D)

## Q129. Minimum Platforms Required for Trains

**Approach:** Sort arrival and departure times separately and track how many trains are at the station simultaneously.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] arrival = {900, 940, 950, 1100, 1500, 1800};
        int[] departure = {910, 1200, 1120, 1130, 1900, 2000};

        Arrays.sort(arrival);
        Arrays.sort(departure);

        int i = 0;
        int j = 0;

        int platforms = 0;
        int maxPlatforms = 0;

        while (i < arrival.length) {
            if (arrival[i] <= departure[j]) {
                platforms++;

                maxPlatforms = Math.max(
                    maxPlatforms, platforms
                );

                i++;
            } else {
                platforms--;
                j++;
            }
        }

        System.out.println("Minimum platforms: " + maxPlatforms);
    }
}
```

**Output:**

```text
Minimum platforms: 3
```

**Time:** O(n log n)

**Space:** O(1) auxiliary, excluding sorting

## Q130. Assign Cookies to Children

**Approach:** Sort children’s greed factors and cookie sizes. Give the smallest suitable cookie to each child.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] children = {1, 2, 3};
        int[] cookies = {1, 1};

        Arrays.sort(children);
        Arrays.sort(cookies);

        int i = 0;
        int j = 0;

        while (i < children.length && j < cookies.length) {
            if (cookies[j] >= children[i]) {
                i++;
            }

            j++;
        }

        System.out.println("Happy children: " + i);
    }
}
```

**Output:**

```text
Happy children: 1
```

**Time:** O(n log n + m log m)

**Space:** O(1) auxiliary, excluding sorting

## Q131. Maximum Meetings in One Room

**Approach:** Sort meetings by ending time and select meetings that do not overlap.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] start = {1, 3, 0, 5, 8, 5};
        int[] end = {2, 4, 6, 7, 9, 9};

        int n = start.length;

        int[][] meetings = new int[n][2];

        for (int i = 0; i < n; i++) {
            meetings[i][0] = start[i];
            meetings[i][1] = end[i];
        }

        Arrays.sort(meetings,
            (a, b) -> Integer.compare(a[1], b[1]));

        int count = 1;
        int lastEnd = meetings[0][1];

        for (int i = 1; i < n; i++) {
            if (meetings[i][0] > lastEnd) {
                count++;
                lastEnd = meetings[i][1];
            }
        }

        System.out.println("Maximum meetings: " + count);
    }
}
```

**Output:**

```text
Maximum meetings: 4
```

**Time:** O(n log n)

**Space:** O(n)

**Note:** This version uses the convention that a meeting starting exactly when another ends is considered overlapping.

## Q132. Minimum Number of Jumps to Reach the End

**Approach:** Track the farthest reachable index and the number of jumps available within the current range.

```java
public class Main {
    public static void main(String[] args) {
        int[] arr = {2, 3, 1, 1, 4};

        int jumps = 0;
        int currentEnd = 0;
        int farthest = 0;

        for (int i = 0; i < arr.length - 1; i++) {
            farthest = Math.max(farthest, i + arr[i]);

            if (i == currentEnd) {
                if (farthest == currentEnd) {
                    System.out.println(-1);
                    return;
                }

                jumps++;
                currentEnd = farthest;
            }
        }

        System.out.println("Minimum jumps: " + jumps);
    }
}
```

**Output:**

```text
Minimum jumps: 2
```

**Time:** O(n)

**Space:** O(1)

## Q133. Jump Game

**Approach:** Maintain the farthest index that can be reached.

```java
public class Main {
    public static void main(String[] args) {
        int[] arr = {3, 2, 1, 0, 4};

        int farthest = 0;

        for (int i = 0; i < arr.length; i++) {
            if (i > farthest) {
                System.out.println("Cannot reach end");
                return;
            }

            farthest = Math.max(farthest, i + arr[i]);

            if (farthest >= arr.length - 1) {
                System.out.println("Can reach end");
                return;
            }
        }

        System.out.println("Cannot reach end");
    }
}
```

**Output:**

```text
Cannot reach end
```

**Time:** O(n)

**Space:** O(1)

## Q134. Maximum Profit from Buying and Selling Stocks

**Approach:** Find the minimum buying price so far and calculate the profit at each day.

```java
public class Main {
    public static void main(String[] args) {
        int[] prices = {7, 1, 5, 3, 6, 4};

        int minPrice = prices[0];
        int maxProfit = 0;

        for (int i = 1; i < prices.length; i++) {
            int profit = prices[i] - minPrice;

            maxProfit = Math.max(maxProfit, profit);

            minPrice = Math.min(minPrice, prices[i]);
        }

        System.out.println("Maximum profit: " + maxProfit);
    }
}
```

**Output:**

```text
Maximum profit: 5
```

**Time:** O(n)

**Space:** O(1)

**Assumption:** Only one buy and one sell transaction are allowed.

## Q135. Find the Minimum Number of Operations to Equalize an Array

**Approach:** For an array where one operation increases or decreases one element by 1, make every element equal to the median.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] arr = {1, 2, 3, 4, 5};

        Arrays.sort(arr);

        int median = arr[arr.length / 2];

        int operations = 0;

        for (int num : arr) {
            operations += Math.abs(num - median);
        }

        System.out.println("Minimum operations: " + operations);
    }
}
```

**Output:**

```text
Minimum operations: 6
```

**Time:** O(n log n)

**Space:** O(1) auxiliary, excluding sorting

## Q136. Minimum Cost to Connect Ropes

**Approach:** Always connect the two shortest ropes first using a PriorityQueue.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] ropes = {4, 3, 2, 6};

        PriorityQueue<Integer> pq = new PriorityQueue<>();

        for (int rope : ropes) {
            pq.add(rope);
        }

        int totalCost = 0;

        while (pq.size() > 1) {
            int first = pq.poll();
            int second = pq.poll();

            int cost = first + second;

            totalCost += cost;

            pq.add(cost);
        }

        System.out.println("Minimum cost: " + totalCost);
    }
}
```

**Output:**

```text
Minimum cost: 29
```

**Time:** O(n log n)

**Space:** O(n)

## Q137. Select Items to Achieve a Target with Minimum Cost

**Approach:** For this example, each item has a cost and a contribution. Select the cheapest items first. Contributions can be used fractionally.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] contribution = {10, 20, 30};
        int[] cost = {60, 100, 120};

        int target = 40;

        double[][] items = new double[contribution.length][2];

        for (int i = 0; i < contribution.length; i++) {
            items[i][0] = cost[i];
            items[i][1] = contribution[i];
        }

        Arrays.sort(items,
            (a, b) -> Double.compare(
                a[0] / a[1], b[0] / b[1]
            ));

        double totalCost = 0;

        for (double[] item : items) {
            if (target == 0) {
                break;
            }

            double take = Math.min(target, item[1]);

            totalCost += take * item[0] / item[1];

            target -= (int) take;
        }

        if (target > 0) {
            System.out.println("Target not possible");
        } else {
            System.out.println("Minimum cost: " + totalCost);
        }
    }
}
```

**Output:**

```text
Minimum cost: 180.0
```

**Time:** O(n log n)

**Space:** O(n)

**Important:** This solution assumes fractional selection is allowed. If items must be selected completely, it becomes a different problem and greedy may not work.

## Q138. Schedule Tasks to Minimize Total Penalty

**Approach:** Schedule jobs with higher penalty first when all jobs take one unit of time and have deadlines.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] deadline = {2, 1, 2, 1};
        int[] penalty = {100, 19, 27, 25};

        int n = deadline.length;

        int[][] jobs = new int[n][2];

        int totalPenalty = 0;
        int maxDeadline = 0;

        for (int i = 0; i < n; i++) {
            jobs[i][0] = deadline[i];
            jobs[i][1] = penalty[i];

            totalPenalty += penalty[i];

            maxDeadline = Math.max(maxDeadline, deadline[i]);
        }

        Arrays.sort(jobs,
            (a, b) -> Integer.compare(b[1], a[1]));

        boolean[] slots = new boolean[maxDeadline + 1];

        int savedPenalty = 0;

        for (int[] job : jobs) {
            for (int j = Math.min(job[0], maxDeadline);
                 j >= 1; j--) {

                if (!slots[j]) {
                    slots[j] = true;
                    savedPenalty += job[1];
                    break;
                }
            }
        }

        System.out.println(
            "Minimum total penalty: " +
            (totalPenalty - savedPenalty)
        );
    }
}
```

**Output:**

```text
Minimum total penalty: 44
```

**Time:** O(n log n + n × D)

**Space:** O(n + D)

**Assumption:** Every task takes one unit of time. Penalty is incurred if a task misses its deadline.

## Q139. Maximum Number of Activities Within a Time Limit

**Approach:** Sort activities by duration and select the shortest activities that fit within the available time.

```java
import java.util.*;

public class Main {
    public static void main(String[] args) {
        int[] duration = {4, 2, 3, 1, 5};

        int timeLimit = 7;

        Arrays.sort(duration);

        int totalTime = 0;
        int count = 0;

        for (int time : duration) {
            if (totalTime + time <= timeLimit) {
                totalTime += time;
                count++;
            } else {
                break;
            }
        }

        System.out.println("Maximum activities: " + count);
    }
}
```

**Output:**

```text
Maximum activities: 3
```

**Time:** O(n log n)

**Space:** O(1) auxiliary, excluding sorting
