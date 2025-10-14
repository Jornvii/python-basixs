scores = {'Bob': 11, 'Alice': 90, 'Charlie': 77, 'David': 145, 'Eve': 90, 'Frank': 11}
 
sorted_scores = dict(sorted(scores.items(), key=lambda item: (item[1], item[0])))

print(f,sorted_scores)


# for i rank
# student = {'Bob': 11, 'Frank': 11, 'Charlie': 77, 'Alice': 90, 'Eve': 90, 'David': 145}

# for name, score in student.items():
#     print(f"{name}: {score}")




student_scores = {'Bob': 11, 'Frank': 11, 'Charlie': 77, 'Alice': 90, 'Eve': 90, 'David': 145}
sorted_list = sorted(student_scores.items(), key=lambda item: -item[1])

rank = 0
previous_score = -1
rank_num = 0
for i, (name, score) in enumerate(sorted_list):
    rank = i + 1

    if score != previous_score:
        rank_num = rank 

    print(f"{rank_num}. {name}: {score}")
    previous_score = score