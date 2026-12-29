TCS TAG â€“ Sorting and Searching: 14 C++ Programs
68. Implement Bubble Sort
Compare adjacent elements and swap them if they are in the wrong order.
Compare 5 and 2 â†’ swap
Scan â†’ left to right: positions 1â€“7Fixed suffix grows â† from the right edge
Pass 1Comparison 1 of 61 swap



2

5

7

1

6

3

4


1
2
3
4
5
6
7










Swap
Result: 2, 5; 5 moves one place right

Sorting step




ShufflePlayStepFinish pass






Give feedback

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


Time: O(NÂ²)
69. Implement Selection Sort
Find the smallest element and place it at the correct position.
Pass 1: scan the unsorted suffix
Comparison 1 of 7 comparisons0 sortedMinimum 6Comparing 3


6

3

8

2

7

1

5

4


1
2
3
4
5
6
7
8









Compare 3 with 6; the bars stay fixed while this pass scans

Drag to inspect



Shuffle + restartPlay throughStep onceFinish this pass






Give feedback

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


Time: O(NÂ²)
70. Implement Insertion Sort
Take one element and insert it into its correct position in the sorted portion.
Start with one sorted value
Pass 1 of 61 sorted
Sorted prefix



7

3

8

2

6

4

5


1
2
3
4
5
6
7










Insertion step




ShufflePlayStepFinish pass





Give feedback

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


Time: O(NÂ²), best case O(N).
71. Implement Merge Sort
Divide the array into smaller parts, sort them and merge them.
381227439311825







Divide Â· 0 comparisons
The values begin in their original order.

Merge step



8 Â· even7 Â· uneven





Shuffle and restart





Give feedback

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

void mergeSort(vector<int>& a, int left, int right) {
    if (left >= right)
        return;

    int mid = left + (right - left) / 2;

    mergeSort(a, left, mid);
    mergeSort(a, mid + 1, right);

    merge(a, left, mid, right);
}

int main() {
    int n;
    cin >> n;

    vector<int> a(n);

    for (int i = 0; i < n; i++)
        cin >> a[i];

    mergeSort(a, 0, n - 1);

    for (int x : a)
        cout << x << " ";

    return 0;
}


Time: O(N log N)
72. Implement Quick Sort
Choose a pivot and place smaller elements on the left and larger elements on the right.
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

void quickSort(vector<int>& a, int low, int high) {
    if (low < high) {
        int p = partition(a, low, high);

        quickSort(a, low, p - 1);
        quickSort(a, p + 1, high);
    }
}

int main() {
    int n;
    cin >> n;

    vector<int> a(n);

    for (int i = 0; i < n; i++)
        cin >> a[i];

    quickSort(a, 0, n - 1);

    for (int x : a)
        cout << x << " ";

    return 0;
}


Time: Average O(N log N), worst O(NÂ²).
73. Implement Linear Search
Check each element one by one.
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


Time: O(N)
74. Implement Binary Search
Binary Search works only on a sorted array.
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


Time: O(log N)
75. Find the first and last occurrence of an element
Example: 1 2 2 2 3 4, target 2 â†’ first index 1, last index 3.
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


Time: O(N)
76. Find the lower bound and upper bound
- Lower bound: First position where element is greater than or equal to target.
- Upper bound: First position where element is greater than target.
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


Time: O(log N)
77. Search in a rotated sorted array
Example: 4 5 6 7 0 1 2, target 0 â†’ index 4.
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


Time: O(log N), assuming distinct elements.
78. Find the missing element in a sorted array
Assumption: Array contains numbers from 1 to N, with exactly one missing number.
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


Time: O(log N)
79. Find the Kth largest element
Example: 3 2 1 5 6 4, K = 2 â†’ Answer = 5.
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


Time: O(N log N)
80. Find the Kth smallest element
Example: 7 10 4 3 20 15, K = 3 â†’ Answer = 7.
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


Time: O(N log N)
81. Find the minimum number of swaps to sort an array
Assumption: All array elements are distinct.

Example: 4 3 2 1 â†’ Minimum swaps = 2.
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


Time: O(N log N)
Final revision â€“ Sorting and Searching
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
