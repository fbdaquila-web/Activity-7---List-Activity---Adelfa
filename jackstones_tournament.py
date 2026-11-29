scores = []
for i in range(1,6):
    append_value = int(input(f"Enter Score {i}: "))
    while append_value < 0 or append_value > 10:
        append_value = int(input(f"Invalid score!\nEnter a score from 0 to 10.\nEnter Score {i}: "))
    scores.append(append_value)
print(f"Original Scores: {scores}")
original_scores = scores.copy()
print("Backup successfully created.")

choice = 1
while choice > 0 and choice <= 12:
    print("[ ========= MENU CHOICES ========= ]")
    print("1. Display Scores — Display the current list.")
    print("2. Add Score — Add a valid score using append().")
    print("3. Insert Score — Insert a valid score at a valid index using insert().")
    print("4. Remove Score — Remove the first occurrence using remove().")
    print("5. Remove Last Score — Remove and display the last score using pop().")
    print("6. Search Score — Search using count() and index().")
    print("7. Generate Statistics — Display count, total, average, highest and lowest scores.")
    print("8. Sort Scores — Ask for ascending or descending order; use sort().")
    print("9. Reverse Scores — Reverse current order using reverse().")
    print("10. Clear Scores — Remove all scores using clear().")
    print("11. Restore Original Scores — Restore original scores using copy().")
    print("12. Exit Program")
    choice = int(input("\nEnter your choice: "))
    while choice < 1 or choice > 12:
        choice = int(input("Invalid choice! Choices must be from 1 to 12.\nEnter your choice: "))
    if choice == 1:
        print(f"Current Scores: {scores}")
    elif choice == 2:
        append_value = int(input("Enter score to add: "))
        while append_value < 0 or append_value > 10:
            append_value = int(input(f"Invalid score!\nEnter a score from 0 to 10.\nEnter Score to append: "))
        scores.append(append_value)
        print(f"Updated Scores: {scores}")
    elif choice == 3:
        insert_element = int(input("Enter score to insert: "))
        while insert_element < 0 or insert_element > 10:
            insert_element = int(input(f"Invalid score!\nEnter a score from 0 to 10.\nEnter Score to insert: "))
        insert_index = int(input("Enter index in which to insert the score: "))
        while not 0 <= insert_index <= len(scores):
            insert_index = int(input(f"Invalid index! Index must be from 0 the length of the list {len(scores)} to Enter index in which to insert the score: "))
        scores.insert(insert_index, insert_element)
        print(f"Updated Scores: {scores}")
    elif choice == 4:
        remove_score = int(input("Enter score to remove: "))
        if remove_score not in scores:
            print("Score not found...")
        else:
            scores.remove(remove_score)
        print(f"Updated Scores: {scores}")
    elif choice == 5:
        print("This will remove the array's last score.")
        if scores == [ ]:
            print(f"Updated Scores: {scores}")
        else:
            print(f"Last score: {scores[len(scores) - 1]}")
            scores.pop()
            print(f"Updated Scores: {scores}")
    elif choice == 6:
        search_score = int(input("Enter score to search: "))
        if search_score not in scores:
            print(f"Number of Occurrences: NONE")
            print(f"First Index: N/A")
        else:
            first_index = scores.index(search_score)
            count_no = scores.count(search_score)
            print(f"Number of Occurrences: {count_no}")
            print(f"First Index: {first_index}")

    elif choice == 7:
        if scores != []:
            print(f"===== SCORE STATISTICS =====\nScores: {scores}\nNumber of Scores: {len(scores)}\nTotal Score: {sum(scores)}\nAverage Score: {sum(scores) / len(scores):.2f}\nHighest Score: {max(scores)}\nLowest Score: {min(scores)}\n")
        else:
            print(f"===== SCORE STATISTICS =====\nScores: {scores}\nNumber of Scores: NONE\nTotal Score: NONE \nAverage Score: NONE\nHighest Score: NONE\nLowest Score: NONE")
    elif choice == 8:
        sorting_choice_options = ["a", "d"]
        sorting_choice = input("[A] Ascending\n[D] Descending\nEnter your sorting order: ").lower()
        while sorting_choice not in sorting_choice_options:
            sorting_choice = input(
                "Invalid sorting order! Choose between A or D.\n[A] Ascending\n[D] Descending\nEnter your sorting order: ").lower()
        if sorting_choice == "a":
            scores.sort()
            print(f"Sorted Scores: {scores}")
        if sorting_choice == "d":
            scores.sort(reverse=True)
            print(f"Sorted Scores: {scores}")
    elif choice == 9:
        print("This will reverse the array's current order.")
        scores.reverse()
        print(f"Reversed Scores: {scores}")
    elif choice == 10:
        print("This will clear the array.")
        scores.clear()
        print(f"Updated Scores: {scores}")
    elif choice == 11:
        print("This will restore the original scores.")
        scores = original_scores.copy()
        print(f"Updated Scores: {scores}")
    elif choice == 12:
        print("Thank you for using the system!")
        break