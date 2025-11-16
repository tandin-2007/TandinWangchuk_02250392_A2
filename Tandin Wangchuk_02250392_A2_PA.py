def linear_search(arr, target):
    comparisons = 0
    for i, val in enumerate(arr):
        comparisons += 1
        if val == target:
            return i + 1, comparisons  # 1-indexed position
    return None, comparisons


def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    comparisons = 0
    while left <= right:
        mid = (left + right) // 2
        comparisons += 1
        if arr[mid] == target:
            return mid + 1, comparisons  # 1-indexed
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return None, comparisons

def display_menu():
    print("=== Searching Algorithms Menu ===")
    print("Select a search operation (1-3):")
    print("1. Linear Search - Find Student ID")
    print("2. Binary Search - Find Score")
    print("3. Exit program")


def main():
    student_ids = [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1010, 1011, 1012,
                   1013, 1014, 1015, 1016, 1017, 1018, 1019, 1020, 1021, 1022]
    sorted_scores = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120,
                     130, 140, 150, 160, 170, 180, 190, 200]

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            print(f"Searching in the list: {student_ids}")
            try:
                target = int(input("Enter Student ID to search: "))
            except ValueError:
                print("Invalid input. Please enter a valid Student ID.\n")
                continue

            pos, comps = linear_search(student_ids, target)
            if pos is not None:
                print(f"Result: Student ID {target} found at position {pos} Comparisons made: {comps}\n")
            else:
                print(f"Result: Student ID {target} not found Comparisons made: {comps}\n")

            again = input("Would you like to perform another search? (y/n): ").lower()
            if again != 'y':
                print("Thank you for using the search program!")
                break

        elif choice == '2':
            print(f"Sorted scores: {sorted_scores}")
            try:
                target = int(input("Enter score to search: "))
            except ValueError:
                print("Invalid input. Please enter a valid score.\n")
                continue

            pos, comps = binary_search(sorted_scores, target)
            if pos is not None:
                print(f"Result: Score {target} found at position {pos} Comparisons made: {comps}\n")
            else:
                print(f"Result: Score {target} not found Comparisons made: {comps}\n")

            again = input("Would you like to perform another search? (y/n): ").lower()
            if again != 'y':
                print("Thank you for using the search program!")
                break

        elif choice == '3':
            print("Exiting program. Thank you for using the search program!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.\n")


if __name__ == '__main__':
    main()
