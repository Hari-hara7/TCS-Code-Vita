# TCS TAG – Sorting and Searching: 14 C++ Programs

---

## 68. Implement Bubble Sort

**Approach:** Compare adjacent elements and swap them if they are in the wrong order.

```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;

    vector<int> a(n);

    for (int i = 0; i < n; i++)
        cin >> a[i];

    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (a[j] > a[j + 1]) {
                swap(a[j], a[j + 1]);
            }
        }
    }

    for (int x : a)
        cout << x << " ";

    return 0;
}
```

**Time:** O(N²)

## 69. Implement Selection Sort

**Approach:** Find the smallest element and place it at the correct position.

```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;

    vector<int> a(n);

    for (int i = 0; i < n; i++)
        cin >> a[i];

    for (int i = 0; i < n - 1; i++) {
        int minIndex = i;

        for (int j = i + 1; j < n; j++) {
            if (a[j] < a[minIndex])
                minIndex = j;
        }

        swap(a[i], a[minIndex]);
    }

    for (int x : a)
        cout << x << " ";

    return 0;
}
```

**Time:** O(N²)

## 70. Implement Insertion Sort

**Approach:** Take one element and insert it into its correct position in the sorted portion.

```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;

    vector<int> a(n);

    for (int i = 0; i < n; i++)
        cin >> a[i];

    for (int i = 1; i < n; i++) {
        int key = a[i];
        int j = i - 1;

        while (j >= 0 && a[j] > key) {
            a[j + 1] = a[j];
            j--;
        }

        a[j + 1] = key;
    }

    for (int x : a)
        cout << x << " ";

    return 0;
}
```

**Time:** O(N²), best case O(N).

## 71. Implement Merge Sort

**Approach:** Divide the array into smaller parts, sort them and merge them.

```cpp
#include <iostream>
#include <vector>
using namespace std;

void merge(vector<int>& a, int left, int mid, int right) {
    vector<int> temp;

    int i = left;
    int j = mid + 1;

    while (i <= mid && j <= right) {
        if (a[i] < a[j])
            temp.push_back(a[i++]);
        else
            temp.push_back(a[j++]);
    }

    while (i <= mid)
        temp.push_back(a[i++]);

    while (j <= right)
        temp.push_back(a[j++]);

    for (int k = 0; k < temp.size(); k++)
        a[left + k] = temp[k];
}
```

**Time:** O(N log N)

## 72. Implement Quick Sort

**Approach:** Choose a pivot and place smaller elements on the left and larger elements on the right.

```cpp
#include <iostream>
#include <vector>
using namespace std;

int partition(vector<int>& a, int low, int high) {
    int pivot = a[high];

    int i = low - 1;

    for (int j = low; j < high; j++) {
        if (a[j] < pivot) {
            i++;
            swap(a[i], a[j]);
        }
    }

    swap(a[i + 1], a[high]);

    return i + 1;
}
```

**Time:** Average O(N log N), worst O(N²).

## 73. Implement Linear Search

**Approach:** Check each element one by one.

```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, target;
    cin >> n;

    vector<int> a(n);

    for (int i = 0; i < n; i++)
        cin >> a[i];

    cin >> target;

    for (int i = 0; i < n; i++) {
        if (a[i] == target) {
            cout << "Found at index " << i;
            return 0;
        }
    }

    cout << "Not Found";

    return 0;
}
```

**Time:** O(N)

## 74. Implement Binary Search

**Approach:** Binary Search works only on a sorted array.

```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, target;
    cin >> n;

    vector<int> a(n);

    for (int i = 0; i < n; i++)
        cin >> a[i];

    cin >> target;

    int left = 0;
    int right = n - 1;

    while (left <= right) {
        int mid = left + (right - left) / 2;

        if (a[mid] == target) {
            cout << "Found at index " << mid;
            return 0;
        }
        else if (a[mid] < target) {
            left = mid + 1;
        }
        else {
            right = mid - 1;
        }
    }

    cout << "Not Found";

    return 0;
}
```

**Time:** O(log N)

## 75. Find the first and last occurrence of an element

**Approach:** Example: 1 2 2 2 3 4, target 2 → first index 1, last index 3.

```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, target;
    cin >> n;

    vector<int> a(n);

    for (int i = 0; i < n; i++)
        cin >> a[i];

    cin >> target;

    int first = -1;
    int last = -1;

    for (int i = 0; i < n; i++) {
        if (a[i] == target) {
            if (first == -1)
                first = i;

            last = i;
        }
    }

    cout << "First = " << first << endl;
    cout << "Last = " << last;

    return 0;
}
```

**Time:** O(N)

## 76. Find the lower bound and upper bound

**Approach:** - Lower bound: First position where element is greater than or equal to target.

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    int n, target;
    cin >> n;

    vector<int> a(n);

    for (int i = 0; i < n; i++)
        cin >> a[i];

    cin >> target;

    int lb = lower_bound(a.begin(), a.end(), target) - a.begin();

    int ub = upper_bound(a.begin(), a.end(), target) - a.begin();

    cout << "Lower Bound Index = " << lb << endl;
    cout << "Upper Bound Index = " << ub;

    return 0;
}
```

**Time:** O(log N)

## 77. Search in a rotated sorted array

**Approach:** Example: 4 5 6 7 0 1 2, target 0 → index 4.

```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n, target;
    cin >> n;

    vector<int> a(n);

    for (int i = 0; i < n; i++)
        cin >> a[i];

    cin >> target;

    int left = 0;
    int right = n - 1;

    while (left <= right) {
        int mid = left + (right - left) / 2;

        if (a[mid] == target) {
            cout << mid;
            return 0;
        }

        if (a[left] <= a[mid]) {
            if (target >= a[left] && target < a[mid])
                right = mid - 1;
            else
                left = mid + 1;
        }
        else {
            if (target > a[mid] && target <= a[right])
                left = mid + 1;
            else
                right = mid - 1;
        }
    }

    cout << -1;

    return 0;
}
```

**Time:** O(log N), assuming distinct elements.

## 78. Find the missing element in a sorted array

**Approach:** Assumption: Array contains numbers from 1 to N, with exactly one missing number.

```cpp
#include <iostream>
#include <vector>
using namespace std;

int main() {
    int n;
    cin >> n;

    vector<int> a(n - 1);

    for (int i = 0; i < n - 1; i++)
        cin >> a[i];

    int left = 0;
    int right = n - 2;

    while (left <= right) {
        int mid = left + (right - left) / 2;

        if (a[mid] == mid + 1)
            left = mid + 1;
        else
            right = mid - 1;
    }

    cout << left + 1;

    return 0;
}
```

**Time:** O(log N)

## 79. Find the Kth largest element

**Approach:** Example: 3 2 1 5 6 4, K = 2 → Answer = 5.

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    int n, k;
    cin >> n;

    vector<int> a(n);

    for (int i = 0; i < n; i++)
        cin >> a[i];

    cin >> k;

    if (k < 1 || k > n) {
        cout << "Invalid K";
        return 0;
    }

    sort(a.begin(), a.end(), greater<int>());

    cout << a[k - 1];

    return 0;
}
```

**Time:** O(N log N)

## 80. Find the Kth smallest element

**Approach:** Example: 7 10 4 3 20 15, K = 3 → Answer = 7.

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    int n, k;
    cin >> n;

    vector<int> a(n);

    for (int i = 0; i < n; i++)
        cin >> a[i];

    cin >> k;

    if (k < 1 || k > n) {
        cout << "Invalid K";
        return 0;
    }

    sort(a.begin(), a.end());

    cout << a[k - 1];

    return 0;
}
```

**Time:** O(N log N)

## 81. Find the minimum number of swaps to sort an array

**Approach:** Assumption: All array elements are distinct.

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

int main() {
    int n;
    cin >> n;

    vector<int> a(n);

    for (int i = 0; i < n; i++)
        cin >> a[i];

    vector<pair<int, int>> b;

    for (int i = 0; i < n; i++) {
        b.push_back({a[i], i});
    }

    sort(b.begin(), b.end());

    vector<bool> visited(n, false);

    int swaps = 0;

    for (int i = 0; i < n; i++) {

        if (visited[i] || b[i].second == i)
            continue;

        int count = 0;
        int j = i;

        while (!visited[j]) {
            visited[j] = true;

            j = b[j].second;

            count++;
        }

        swaps += count - 1;
    }

    cout << swaps;

    return 0;
}
```

**Time:** O(N log N)


Final revision – Sorting and Searching
Question	Priority	Concept
68. Bubble Sort	Medium	Adjacent swapping
69. Selection Sort	Medium	Minimum element
70. Insertion Sort	Medium	Shifting elements
71. Merge Sort	High	Divide and conquer
72. Quick Sort	High	Partitioning
73. Linear Search	High	Basic searching
74. Binary Search	Very High	Search in sorted array
75. First/Last occurrence	Very High	Binary search variations
76. Lower/Upper bound	High	STL and binary search
77. Rotated array search	Very High	Modified binary search
78. Missing element	High	Binary search
79. Kth largest	Very High	Sorting
80. Kth smallest	High	Sorting
81. Minimum swaps	High	Cycle detection
