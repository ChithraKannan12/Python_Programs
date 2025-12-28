import time
import sys

# ------------------------------------------------------------
# Input Functions
# ------------------------------------------------------------
def get_number_of_elements():
    while True:
        try:
            n = int(input("Enter number of elements (1 to 50): "))
            if 1 <= n <= 50:
                return n
            else:
                print("Enter between 1 and 50")
        except ValueError:
            print("Enter valid integer")

def get_elements(n):
    arr = []
    print("Enter elements:")
    for i in range(n):
        arr.append(int(input(f"Element {i+1}: ")))
    return arr

# ------------------------------------------------------------
# Sorting Algorithms with Count
# ------------------------------------------------------------
class SortingAlgorithms:

    @staticmethod
    def bubble_sort(arr):
        a = arr.copy()
        comparisons = swaps = 0
        start = time.time()

        for i in range(len(a)):
            for j in range(0, len(a) - i - 1):
                comparisons += 1
                if a[j] > a[j + 1]:
                    a[j], a[j + 1] = a[j + 1], a[j]
                    swaps += 1

        end = time.time()
        return a, comparisons, swaps, end - start

    @staticmethod
    def insertion_sort(arr):
        a = arr.copy()
        comparisons = shifts = 0
        start = time.time()

        for i in range(1, len(a)):
            key = a[i]
            j = i - 1
            while j >= 0:
                comparisons += 1
                if a[j] > key:
                    a[j + 1] = a[j]
                    shifts += 1
                    j -= 1
                else:
                    break
            a[j + 1] = key

        end = time.time()
        return a, comparisons, shifts, end - start

    @staticmethod
    def quick_sort(arr):
        a = arr.copy()
        counts = {"comp": 0, "swap": 0}
        start = time.time()

        def partition(low, high):
            pivot = a[high]
            i = low - 1
            for j in range(low, high):
                counts["comp"] += 1
                if a[j] <= pivot:
                    i += 1
                    a[i], a[j] = a[j], a[i]
                    counts["swap"] += 1
            a[i + 1], a[high] = a[high], a[i + 1]
            counts["swap"] += 1
            return i + 1

        def quick(low, high):
            if low < high:
                pi = partition(low, high)
                quick(low, pi - 1)
                quick(pi + 1, high)

        quick(0, len(a) - 1)
        end = time.time()
        return a, counts["comp"], counts["swap"], end - start

# ------------------------------------------------------------
# Menu
# ------------------------------------------------------------
def menu():
    print("\n------ SORTING MENU ------")
    print("1. Bubble Sort")
    print("2. Insertion Sort")
    print("3. Quick Sort")
    print("4. All Sorting Algorithms")
    print("5. Exit")

# ------------------------------------------------------------
# Best Sorting Logic
# ------------------------------------------------------------
def best_sort(comp_dict):
    return min(comp_dict, key=comp_dict.get)

# ------------------------------------------------------------
# Main Program
# ------------------------------------------------------------
def main():
    print("\nSORTING ALGORITHMS WITH USER CHOICE")

    n = get_number_of_elements()
    arr = get_elements(n)

    print("\nOriginal Array:", arr)

    while True:
        menu()
        choice = int(input("Enter your choice: "))

        if choice == 1:
            r = SortingAlgorithms.bubble_sort(arr)
            print("\nBubble Sort Result:", r[0])
            print("Comparisons:", r[1], "Swaps:", r[2], "Time:", r[3])

        elif choice == 2:
            r = SortingAlgorithms.insertion_sort(arr)
            print("\nInsertion Sort Result:", r[0])
            print("Comparisons:", r[1], "Shifts:", r[2], "Time:", r[3])

        elif choice == 3:
            r = SortingAlgorithms.quick_sort(arr)
            print("\nQuick Sort Result:", r[0])
            print("Comparisons:", r[1], "Swaps:", r[2], "Time:", r[3])

        elif choice == 4:
            b = SortingAlgorithms.bubble_sort(arr)
            i = SortingAlgorithms.insertion_sort(arr)
            q = SortingAlgorithms.quick_sort(arr)

            print("\nBubble Sort:", b[0], "Comp:", b[1])
            print("Insertion Sort:", i[0], "Comp:", i[1])
            print("Quick Sort:", q[0], "Comp:", q[1])

            best = best_sort({
                "Bubble Sort": b[1],
                "Insertion Sort": i[1],
                "Quick Sort": q[1]
            })

            print("\nBEST SORTING ALGORITHM:", best)

        elif choice == 5:
            print("Program Ended")
            sys.exit()

        else:
            print("Invalid choice")

# ------------------------------------------------------------
if __name__ == "__main__":
    main()




