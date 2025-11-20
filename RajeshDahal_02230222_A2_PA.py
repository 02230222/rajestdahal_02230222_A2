# File: YourName_YourStudentNumber_A2_PA.py
# Practical Assignment 2 - Part A: Searching Algorithms
# Command-line program implementing Linear Search and Binary Search.

def linear_search(student_ids, target):
    """
    Perform a linear search on the student_ids list.
    Returns (position_1_based, comparisons) or (None, comparisons) if not found.
    """
    comparisons = 0
    for index, sid in enumerate(student_ids):
        comparisons += 1
        if sid == target:
            # 1-indexed position for user friendliness
            return index + 1, comparisons
    return None, comparisons


def binary_search(scores, target):
    """
    Perform binary search on a sorted list of scores.
    Returns (position_1_based, comparisons) or (None, comparisons) if not found.
    """
    low = 0
    high = len(scores) - 1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1  # comparison with scores[mid]
        if scores[mid] == target:
            return mid + 1, comparisons  # 1-indexed
        elif scores[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return None, comparisons


def show_menu():
    print("=== Searching Algorithms Menu ===")
    print("Select a search operation (1-3):")
    print("1. Linear Search - Find Student ID")
    print("2. Binary Search - Find Score")
    print("3. Exit program")


def main():
    # Hardcoded data based on assignment specification
    student_ids = [1001, 1005, 1002, 1008, 1003,
                   1010, 1004, 1009, 1007, 1012,
                   1015, 1006, 1011, 1013, 1014,
                   1016, 1017, 1018, 1019, 1020]

    sorted_scores = [45, 52, 58, 63, 67,
                     72, 75, 78, 82, 85,
                     88, 90, 92, 95, 98,
                     100, 102, 105, 108, 110]

    print("Welcome to the Searching Algorithms Program!")

    while True:
        show_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            print(f"\nSearching in the list: {student_ids}")
            try:
                target_id = int(input("Enter Student ID to search: ").strip())
            except ValueError:
                print("Invalid input. Please enter a numeric Student ID.\n")
                continue

            position, comparisons = linear_search(student_ids, target_id)
            print("Result:", end=" ")
            if position is not None:
                print(f"Student ID {target_id} found at position {position}")
            else:
                print(f"Student ID {target_id} not found")
            print(f"Comparisons made: {comparisons}\n")

        elif choice == "2":
            print(f"\nSorted scores: {sorted_scores}")
            try:
                target_score = int(input("Enter score to search: ").strip())
            except ValueError:
                print("Invalid input. Please enter a numeric score.\n")
                continue

            position, comparisons = binary_search(sorted_scores, target_score)
            print("Result:", end=" ")
            if position is not None:
                print(f"Score {target_score} found at position {position}")
            else:
                print(f"Score {target_score} not found")
            print(f"Comparisons made: {comparisons}\n")

        elif choice == "3":
            print("\nThank you for using the search program!")
            break

        else:
            print("\nInvalid choice. Please enter 1, 2, or 3.\n")
            continue

        again = input("Would you like to perform another search? (y/n): ").strip().lower()
        print()
        if again != 'y':
            print("Thank you for using the search program!")
            break


if __name__ == "__main__":
    main()
