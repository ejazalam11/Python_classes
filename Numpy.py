# # # # import numpy as np


# # # # marks = np.array([
# # # #     [85, 78, 92, 88],   # Student 1
# # # #     [70, 65, 80, 75],   # Student 2
# # # #     [90, 88, 85, 95],   # Student 3
# # # #     [60, 72, 68, 70],   # Student 4
# # # #     [88, 90, 92, 85]    # Student 5
# # # # ])

# # # # # 1. Average marks per student
# # # # avg_per_student = np.mean(marks, axis=1)
# # # # print("Average marks per student:", avg_per_student)

# # # # # 2. Highest marks in each subject
# # # # highest_per_subject = np.max(marks, axis=0)
# # # # print("Highest marks in each subject:", highest_per_subject)

# # # # # 3. Index of student with the lowest total score
# # # # total_scores = np.sum(marks, axis=1)
# # # # lowest_index = np.argmin(total_scores)
# # # # print("Index of student with lowest total score:", lowest_index)




# # # import numpy as np

# # # # Step 1: Create a 1D array of size 36 with values 0–35
# # # arr = np.arange(36)
# # # print("Original array:", arr)
# # # print("Shape:", arr.shape)

# # # # Step 2: Reshape into a 6x6 matrix
# # # matrix_6x6 = arr.reshape(6, 6)
# # # print("\n6x6 Matrix:\n", matrix_6x6)
# # # print("Shape:", matrix_6x6.shape)

# # # # Step 3: Reshape into a 3D array of shape (3, 3, 4)
# # # array_3d = arr.reshape(3, 3, 4)
# # # print("\n3D Array (3, 3, 4):\n", array_3d)
# # # print("Shape:", array_3d.shape)



# # import numpy as np

# # # Step 1: Generate a 3x4 array of random integers (1–100)
# # arr = np.random.randint(1, 101, size=(3, 4))
# # print("Original Array:\n", arr)

# # # Step 2: Sort each row individually
# # sorted_arr = np.sort(arr, axis=1)
# # print("\nSorted Array (row-wise):\n", sorted_arr)

# # # Step 3: Insert a new column with row sums
# # row_sums = np.sum(sorted_arr, axis=1).reshape(-1, 1)   # column vector
# # # print(row_sums)
# # final_arr = np.hstack((sorted_arr, row_sums))          # add as last column
# # print("\nFinal Array with Row Sums:\n", final_arr)





# import numpy as np

# # Step 1: Create a 1D array of numbers from 1 to 20
# arr = np.arange(1, 21)
# print("Original Array:\n", arr)

# # Step 2: Split it into 4 equal parts
# parts = np.split(arr, 4)   # gives a list of 4 arrays
# print("\nSplit Parts:")
# for i, part in enumerate(parts, start=1):
#     print(f"Part {i}:", part)

# # Step 3: Combine the 2nd and 4th parts into one array
# combined = np.concatenate((parts[1], parts[3]))
# print("\nCombined Array (Part 2 + Part 4):\n", combined)




import numpy as np

# Given array
arr = np.array([12, -5, 0, 23, -15, 45, 30, -2])
print("Original Array:\n", arr)

# Step 1: Remove all negative numbers
arr = arr[arr >= 0]
print("\nAfter removing negatives:\n", arr)

# Step 2: Insert the value 99 at index 2
arr = np.insert(arr, 2, 99)
print("\nAfter inserting 99 at index 2:\n", arr)

# Step 3: Sort the final array in ascending order
arr = np.sort(arr)
print("\nFinal Sorted Array:\n", arr)
