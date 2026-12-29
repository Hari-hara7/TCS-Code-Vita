# TCS TAG: Arrays, 28 C++ Programs (21-48)

**Input:** `n`, then `n` integers, unless a question says otherwise.

## 21. Largest and smallest element
```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    int largest = a[0];
    int smallest = a[0];

    for (int i = 1; i < n; i++) {
        if (a[i] > largest) largest = a[i];
        if (a[i] < smallest) smallest = a[i];
    }

    cout << "Largest = " << largest << endl;
    cout << "Smallest = " << smallest;
    return 0;
}
```

## 22. Second-largest element
```cpp
#include <iostream>
#include <vector>
#include <climits>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    int largest = INT_MIN;
    int second = INT_MIN;

    for (int i = 0; i < n; i++) {
        if (a[i] > largest) {
            second = largest;
            largest = a[i];
        }
        else if (a[i] > second && a[i] != largest) {
            second = a[i];
        }
    }

    if (second == INT_MIN) cout << "No second largest element";
    else cout << second;
    return 0;
}
```

## 23. Second-smallest element
```cpp
#include <iostream>
#include <vector>
#include <climits>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    int smallest = INT_MAX;
    int second = INT_MAX;

    for (int i = 0; i < n; i++) {
        if (a[i] < smallest) {
            second = smallest;
            smallest = a[i];
        }
        else if (a[i] < second && a[i] != smallest) {
            second = a[i];
        }
    }

    if (second == INT_MAX) cout << "No second smallest element";
    else cout << second;
    return 0;
}
```

## 24. Sum and average
```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    int sum = 0;

    for (int i = 0; i < n; i++) {
        cin >> a[i];
        sum += a[i];
    }

    double avg = (double)sum / n;

    cout << "Sum = " << sum << endl;
    cout << "Average = " << avg;
    return 0;
}
```

## 25. Reverse an array
```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    int left = 0;
    int right = n - 1;

    while (left < right) {
        swap(a[left], a[right]);
        left++;
        right--;
    }

    for (int x : a) cout << x << " ";
    return 0;
}
```

## 26. Sort ascending and descending
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    sort(a.begin(), a.end());

    cout << "Ascending: ";
    for (int x : a) cout << x << " ";

    cout << "\nDescending: ";
    for (int i = n - 1; i >= 0; i--) cout << a[i] << " ";
    return 0;
}
```

## 27. Remove duplicates
Prints unique elements in sorted order.
```cpp
#include <iostream>
#include <vector>
#include <set>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    set<int> s;
    for (int i = 0; i < n; i++) s.insert(a[i]);

    for (int x : s) cout << x << " ";
    return 0;
}
```

## 28. Find duplicates
```cpp
#include <iostream>
#include <vector>
#include <map>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    map<int, int> freq;

    for (int i = 0; i < n; i++) {
        cin >> a[i];
        freq[a[i]]++;
    }

    for (auto x : freq) {
        if (x.second > 1) cout << x.first << " ";
    }
    return 0;
}
```

## 29. Frequency of each element
```cpp
#include <iostream>
#include <vector>
#include <map>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    map<int, int> freq;

    for (int i = 0; i < n; i++) {
        cin >> a[i];
        freq[a[i]]++;
    }

    for (auto x : freq) {
        cout << x.first << " occurs "
             << x.second << " times" << endl;
    }
    return 0;
}
```

## 30. Missing number
**Input:** `N`, then `N-1` integers from 1 to N.
```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n - 1);
    int sum = 0;

    for (int i = 0; i < n - 1; i++) {
        cin >> a[i];
        sum += a[i];
    }

    int total = n * (n + 1) / 2;
    cout << total - sum;
    return 0;
}
```

## 31. Element appearing once
Assumes every other element appears exactly twice.
```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    int ans = 0;
    for (int i = 0; i < n; i++) ans = ans ^ a[i];

    cout << ans;
    return 0;
}
```

## 32. Majority element
Appears more than N/2 times.
```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    int candidate = 0;
    int count = 0;

    for (int i = 0; i < n; i++) {
        if (count == 0) candidate = a[i];
        if (a[i] == candidate) count++;
        else count--;
    }

    count = 0;
    for (int x : a) {
        if (x == candidate) count++;
    }

    if (count > n / 2) cout << candidate;
    else cout << "No majority element";
    return 0;
}
```

## 33. Move zeros to the end
```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    int index = 0;
    for (int i = 0; i < n; i++) {
        if (a[i] != 0) {
            a[index] = a[i];
            index++;
        }
    }

    while (index < n) {
        a[index] = 0;
        index++;
    }

    for (int x : a) cout << x << " ";
    return 0;
}
```

## 34. Move negatives to one side
```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    int index = 0;
    for (int i = 0; i < n; i++) {
        if (a[i] < 0) {
            swap(a[i], a[index]);
            index++;
        }
    }

    for (int x : a) cout << x << " ";
    return 0;
}
```

## 35. Separate even and odd
```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    cout << "Even numbers: ";
    for (int i = 0; i < n; i++) {
        if (a[i] % 2 == 0) cout << a[i] << " ";
    }

    cout << "\nOdd numbers: ";
    for (int i = 0; i < n; i++) {
        if (a[i] % 2 != 0) cout << a[i] << " ";
    }
    return 0;
}
```

## 36. Merge two sorted arrays
**Input:** `n m`, then both arrays.
```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<int> a(n), b(m), c;
    for (int i = 0; i < n; i++) cin >> a[i];
    for (int i = 0; i < m; i++) cin >> b[i];

    int i = 0, j = 0;
    while (i < n && j < m) {
        if (a[i] < b[j]) c.push_back(a[i++]);
        else c.push_back(b[j++]);
    }
    while (i < n) c.push_back(a[i++]);
    while (j < m) c.push_back(b[j++]);

    for (int x : c) cout << x << " ";
    return 0;
}
```

## 37. Intersection of two arrays
**Input:** `n m`, then both arrays.
```cpp
#include <iostream>
#include <vector>
#include <set>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<int> a(n), b(m);
    set<int> s;
    for (int i = 0; i < n; i++) cin >> a[i];
    for (int i = 0; i < m; i++) cin >> b[i];

    for (int x : a) s.insert(x);

    set<int> ans;
    for (int x : b) {
        if (s.count(x)) ans.insert(x);
    }

    for (int x : ans) cout << x << " ";
    return 0;
}
```

## 38. Union of two arrays
**Input:** `n m`, then both arrays.
```cpp
#include <iostream>
#include <vector>
#include <set>
using namespace std;

int main() {
    int n, m;
    cin >> n >> m;
    vector<int> a(n), b(m);
    set<int> s;
    for (int i = 0; i < n; i++) cin >> a[i];
    for (int i = 0; i < m; i++) cin >> b[i];

    for (int x : a) s.insert(x);
    for (int x : b) s.insert(x);

    for (int x : s) cout << x << " ";
    return 0;
}
```

## 39. Pairs with target sum
**Input:** `n`, array, target.
```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, target;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    cin >> target;

    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            if (a[i] + a[j] == target) {
                cout << a[i] << " " << a[j] << endl;
            }
        }
    }
    return 0;
}
```

## 40. Triplets with target sum
**Input:** `n`, array, target.
```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, target;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    cin >> target;

    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            for (int k = j + 1; k < n; k++) {
                if (a[i] + a[j] + a[k] == target) {
                    cout << a[i] << " "
                         << a[j] << " "
                         << a[k] << endl;
                }
            }
        }
    }
    return 0;
}
```

## 41. Maximum subarray sum (Kadane)
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    int current = a[0];
    int maximum = a[0];

    for (int i = 1; i < n; i++) {
        current = max(a[i], current + a[i]);
        maximum = max(maximum, current);
    }

    cout << maximum;
    return 0;
}
```

## 42. Equilibrium index
Left sum equals right sum. 0-based index.
```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    int total = 0;

    for (int i = 0; i < n; i++) {
        cin >> a[i];
        total += a[i];
    }

    int leftSum = 0;
    for (int i = 0; i < n; i++) {
        total -= a[i];
        if (leftSum == total) {
            cout << i;
            return 0;
        }
        leftSum += a[i];
    }

    cout << -1;
    return 0;
}
```

## 43. Leaders in an array
A leader is greater than or equal to every element on its right.
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    int maximum = a[n - 1];
    vector<int> leaders;
    leaders.push_back(maximum);

    for (int i = n - 2; i >= 0; i--) {
        if (a[i] >= maximum) {
            maximum = a[i];
            leaders.push_back(a[i]);
        }
    }

    reverse(leaders.begin(), leaders.end());

    for (int x : leaders) cout << x << " ";
    return 0;
}
```

## 44. Product except self
```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n), ans(n, 1);
    for (int i = 0; i < n; i++) cin >> a[i];

    int left = 1;
    for (int i = 0; i < n; i++) {
        ans[i] = left;
        left *= a[i];
    }

    int right = 1;
    for (int i = n - 1; i >= 0; i--) {
        ans[i] *= right;
        right *= a[i];
    }

    for (int x : ans) cout << x << " ";
    return 0;
}
```

## 45. Maximum difference
Maximum `a[j] - a[i]` where `j > i`.
```cpp
#include <iostream>
#include <vector>
#include <climits>
#include <algorithm>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];

    int minimum = a[0];
    int maximumDiff = INT_MIN;

    for (int i = 1; i < n; i++) {
        maximumDiff = max(maximumDiff, a[i] - minimum);
        minimum = min(minimum, a[i]);
    }

    cout << maximumDiff;
    return 0;
}
```

## 46. Rotate right by K
**Input:** `n`, array, `k`.
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    int n, k;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    cin >> k;

    k = k % n;

    reverse(a.begin(), a.end());
    reverse(a.begin(), a.begin() + k);
    reverse(a.begin() + k, a.end());

    for (int x : a) cout << x << " ";
    return 0;
}
```

## 47. Longest consecutive sequence
Example: `100 4 200 1 3 2` gives length 4.
```cpp
#include <iostream>
#include <vector>
#include <set>
#include <algorithm>
using namespace std;

int main() {
    int n;
    cin >> n;
    vector<int> a(n);
    set<int> s;

    for (int i = 0; i < n; i++) {
        cin >> a[i];
        s.insert(a[i]);
    }

    int longest = 0;
    for (int x : s) {
        if (s.find(x - 1) == s.end()) {
            int current = x;
            int count = 1;
            while (s.find(current + 1) != s.end()) {
                current++;
                count++;
            }
            longest = max(longest, count);
        }
    }

    cout << longest;
    return 0;
}
```

## 48. Maximum sum subarray of size K
**Input:** `n`, array, `k`.
```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    int n, k;
    cin >> n;
    vector<int> a(n);
    for (int i = 0; i < n; i++) cin >> a[i];
    cin >> k;

    if (k <= 0 || k > n) {
        cout << "Invalid K";
        return 0;
    }

    int sum = 0;
    for (int i = 0; i < k; i++) sum += a[i];

    int maximum = sum;
    for (int i = k; i < n; i++) {
        sum += a[i] - a[i - k];
        maximum = max(maximum, sum);
    }

    cout << maximum;
    return 0;
}
```
