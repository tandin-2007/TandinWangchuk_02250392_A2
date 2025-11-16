def bubble_sort(arr):
    n = len(arr)
    a = arr[:]
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a


def insertion_sort(arr):
    a = arr[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def quick_sort(arr, counter):
    if len(arr) <= 1:
        return arr[:], counter
    counter += 1
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    sorted_left, counter = quick_sort(left, counter)
    sorted_right, counter = quick_sort(right, counter)
    return sorted_left + middle + sorted_right, counter


def display_menu():
    print("=== Sorting Algorithms Menu ===")
    print("Select a sorting operation (1-4):")
    print("1. Bubble Sort - Sort Student Names")
    print("2. Insertion Sort - Sort Test Scores")
    print("3. Quick Sort - Sort Book Prices")
    print("4. Exit program")


def main():
    student_names = ["tandy", "pukchi", "wangchu", "ritesh", "samten", "choden", "yeewong",
                     "karma", "dorji", "tserin", "polden", "melong", "dewa", "yoedbar", "Jets"]
    unsorted_scores = [10, 15, 35, 46, 28, 14, 93, 72, 33, 99,
                       76, 85, 48, 93, 71, 89, 47, 90, 19, 76]
    book_prices = [100, 200, 300, 400, 800, 500, 600, 700,
                   900, 209, 609, 459, 349, 350, 565]

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            print(f"Original: {student_names}")
            sorted_names = bubble_sort(student_names)
            print("Performing Bubble Sort...")
            print(f"Sorted: {sorted_names}\n")
            again = input("Would you like to perform another sort? (y/n): ").lower()
            if again != 'y':
                print("Thank you for using the sorting program!")
                break

        elif choice == '2':
            print(f"Original scores: {unsorted_scores}")
            print("Performing Insertion Sort...")
            sorted_scores = insertion_sort(unsorted_scores)
            print(f"Sorted scores: {sorted_scores}")
            top5 = sorted_scores[-5:][::-1]  # top 5 in descending order
            print("Top 5 Scores:")
            for i, s in enumerate(top5, 1):
                print(f"{i}. {s}")
            print()
            again = input("Would you like to perform another sort? (y/n): ").lower()
            if again != 'y':
                print("Thank you for using the sorting program!")
                break

        elif choice == '3':
            print(f"Original prices: {book_prices}")
            print("Performing Quick Sort...")
            sorted_prices, rec_calls = quick_sort(book_prices, 0)
            print(f"Sorted prices: {sorted_prices}")
            print(f"Recursive calls: {rec_calls}\n")
            again = input("Would you like to perform another sort? (y/n): ").lower()
            if again != 'y':
                print("Thank you for using the sorting program!")
                break

        elif choice == '4':
            print("Exiting program. Thank you for using the sorting program!")
            break
        else:
            print("Invalid choice. Please select 1, 2, 3, or 4.\n")


if __name__ == '__main__':
    main()
