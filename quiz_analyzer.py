scores = []
for i in range(1,6):
    scores.append(int(input(f"Enter Quiz {i} score: ")))
original_scores = scores.copy()
print("===== QUIZ SCORE REPORT =====")
print("Quiz Scores:", scores)
print(f"Number of Quizzes: {len(scores)}")
print(f"Total Score: {sum(scores)}")
print(f"Average Score: {sum(scores)/len(scores):.2f}")
print(f"Highest Score: {max(scores)}")
print(f"Lowest Score: {min(scores)}")
print(f"Ascending: {sorted(scores)}")
print(f"Descending: {sorted(scores, reverse=True)}")
print("Original Scores:", original_scores)
