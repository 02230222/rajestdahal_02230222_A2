
# Practical Assignment 2 - Part B: Sorting Algorithms

def bubble_sort(names):
    
    arr = names[:]  # make a copy
    n = len(arr)
    for i in range(n):
        # After each pass, the largest element among the unsorted part will be at the end
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def insertion_sort(scores):
    
    arr = scores[:]  # copy
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # Move elements that are greater than key one position ahead
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


def quick_sort(arr, low, high, call_count):
    
    # Count this function call
    call_count[0] += 1

    if low < high:
        p = partition(arr, low, high)
        quick_sort(arr, low, p - 1, call_count)
        quick_sort(arr, p + 1, high, call_count)


def partition(arr, low, high):
    
    pivot = arr[high]
    i = low - 1  # index of smaller element
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    # place pivot in the correct position
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def show_menu():
    print("=== Sorting Algorithms Menu ===")
    print("Select a sorting operation (1-4):")
    print("1. Bubble Sort - Sort Student Names")
    print("2. Insertion Sort - Sort Test Scores")
    print("3. Quick Sort - Sort Book Prices")
    print("4. Exit program")


def main():
    # Hardcoded data based on assignment specification

    student_names = [
        "Kado", "Bobchu", "Zamu", "Nado", "Lemo",
        "Sonam", "Yangki", "Tashi", "Pema", "Karma",
        "Ugyen", "Dechen", "Tshering", "Phub", "Choki"
    ]

    test_scores = [78, 45, 92, 67, 88,
                   54, 73, 82, 91, 59,
                   76, 85, 48, 93, 71,
                   89, 57, 80, 69, 62]

    book_prices = [450, 230, 678, 125, 890,
                   560, 310, 275, 999, 420,
                   150, 380, 720, 605, 295]

    print("Welcome to the Sorting Algorithms Program!\n")

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print("\nOriginal student names:")
            print(student_names)
            print("\nPerforming Bubble Sort...")
            sorted_names = bubble_sort(student_names)
            print("Sorted student names (alphabetically):")
            print(sorted_names)
            print()

        elif choice == "2":
            print("\nOriginal scores:")
            print(test_scores)
            print("\nPerforming Insertion Sort...")
            sorted_scores = insertion_sort(test_scores)
            print("Sorted scores (ascending order):")
            print(sorted_scores)

            # Display top 5 scores (highest)
            print("\nTop 5 Scores:")
            # last 5 elements of sorted list (highest), reversed for descending view
            top_five = sorted_scores[-5:][::-1]
            for idx, score in enumerate(top_five, start=1):
                print(f"{idx}. {score}")
            print()

        elif choice == "3":
            print("\nOriginal book prices:")
            print(book_prices)
            print("\nPerforming Quick Sort...")
            prices_copy = book_prices[:]  # work on a copy
            call_count = [0]  # mutable counter for recursive calls
            quick_sort(prices_copy, 0, len(prices_copy) - 1, call_count)
            print("Sorted book prices (ascending order):")
            print(prices_copy)
            print(f"Recursive calls: {call_count[0]}\n")

        elif choice == "4":
            print("\nThank you for using the sorting program!")
            break

        else:
            print("\nInvalid choice. Please enter 1, 2, 3, or 4.\n")
            continue

        again = input("Would you like to perform another sort? (y/n): ").strip().lower()
        print()
        if again != 'y':
            print("Thank you for using the sorting program!")
            break


if __name__ == "__main__":
    main()

