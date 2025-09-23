# # # # import random
# # # # # import matplotlib.pyplot as plt

# # # # # # Number of tosses
# # # # # num_tosses = 1000

# # # # # # Simulate coin tosses
# # # # # results = [random.choice(["Heads", "Tails"]) for _ in range(num_tosses)]

# # # # # # Count outcomes
# # # # # heads_count = results.count("Heads")
# # # # # tails_count = results.count("Tails")

# # # # # # Estimate probability of heads
# # # # # prob_heads = heads_count / num_tosses

# # # # # print(f"Total Tosses: {num_tosses}")
# # # # # print(f"Heads Count: {heads_count}")
# # # # # print(f"Tails Count: {tails_count}")
# # # # # print(f"Estimated Probability of Heads: {prob_heads:.3f}")

# # # # # # Plot the results
# # # # # plt.bar(["Heads", "Tails"], [heads_count, tails_count], color=["skyblue", "lightcoral"])
# # # # # plt.title("Coin Toss Simulation (1000 Tosses)")
# # # # # plt.ylabel("Count")
# # # # # plt.show()
# # # # import numpy as np
# # # # import pandas as pd
# # # # from sklearn.preprocessing import OneHotEncoder

# # # # # -------------------------------
# # # # # 1. Simulate rolling a die
# # # # # -------------------------------
# # # # np.random.seed(42)
# # # # n_rolls = 20
# # # # rolls = np.random.randint(1, 7, size=n_rolls)  # values 1..6

# # # # df = pd.DataFrame({"die_face": rolls})
# # # # print("Sample of dice rolls:\n", df.head(), "\n")

# # # # # -------------------------------
# # # # # 2. One-hot encoding
# # # # # -------------------------------
# # # # ohe = OneHotEncoder(sparse=False)
# # # # one_hot = ohe.fit_transform(df[["die_face"]])
# # # # df_one_hot = pd.DataFrame(one_hot, columns=ohe.get_feature_names_out(["die_face"]))
# # # # print("One-hot encoding:\n", df_one_hot.head(), "\n")

# # # # # -------------------------------
# # # # # 3. Frequency encoding
# # # # # -------------------------------
# # # # freqs = df["die_face"].value_counts(normalize=True)  # relative frequency per face
# # # # df["freq_encoded"] = df["die_face"].map(freqs)
# # # # print("Frequency encoding:\n", df.head(), "\n")

# # # # # -------------------------------
# # # # # 4. Compare
# # # # # -------------------------------
# # # # print("Category frequencies:\n", freqs)
# # # import numpy as np
# # # import pandas as pd
# # # from sklearn.linear_model import LogisticRegression

# # # # -----------------------------
# # # # 1. Generate synthetic dataset
# # # # -----------------------------
# # # np.random.seed(42)
# # # n = 5000

# # # # Define probabilities
# # # p_purchase = 0.40
# # # p_student = 0.20
# # # p_purchase_given_student = 0.50  # from calculation

# # # # Generate student labels
# # # students = np.random.binomial(1, p_student, size=n)

# # # # Generate purchases:
# # # # If student → 50% chance, else adjust to keep global ~40%
# # # p_purchase_given_non_student = (p_purchase - (p_student * p_purchase_given_student)) / (1 - p_student)
# # # purchases = [
# # #     np.random.binomial(1, p_purchase_given_student if s==1 else p_purchase_given_non_student)
# # #     for s in students
# # # ]

# # # df = pd.DataFrame({"Student": students, "Purchase": purchases})
# # # print(df.head())

# # # # -----------------------------
# # # # 2. Train logistic regression
# # # # -----------------------------
# # # model = LogisticRegression()
# # # model.fit(df[["Student"]], df["Purchase"])

# # # # Predict probabilities
# # # probs = model.predict_proba([[0], [1]])  # [non-student, student]
# # # print("\nEstimated P(Purchase | Non-student):", probs[0,1])
# # # print("Estimated P(Purchase | Student):", probs[1,1])

# # # # -----------------------------
# # # # 3. Compare with true values
# # # # -----------------------------
# # # print("\nTrue overall P(Purchase):", df["Purchase"].mean())
# # # print("True P(Purchase | Student=1):", df[df.Student==1]["Purchase"].mean())
# # # print("True P(Purchase | Student=0):", df[df.Student==0]["Purchase"].mean())
# # import numpy as np
# # import matplotlib.pyplot as plt
# # import seaborn as sns

# # # -----------------------------
# # # 1. Generate random errors
# # # -----------------------------
# # np.random.seed(42)
# # n = 5000
# # errors = np.random.normal(loc=0, scale=1, size=n)  # mean=0, std=1

# # # -----------------------------
# # # 2. Plot histogram + KDE
# # # -----------------------------
# # plt.figure(figsize=(7,4))
# # sns.histplot(errors, bins=40, kde=True, color="skyblue", edgecolor="black")
# # plt.title("Simulated Model Errors (Normal Distribution: mean=0, std=1)")
# # plt.xlabel("Error value")
# # plt.ylabel("Frequency")
# # plt.grid(axis='y', linestyle=':')
# # plt.show()

# # # -----------------------------
# # # 3. Print summary statistics
# # # -----------------------------
# # print("Mean of errors:", np.mean(errors))
# # print("Std of errors:", np.std(errors))
# import numpy as np
# import matplotlib.pyplot as plt
# import seaborn as sns

# # -----------------------------
# # 1. Simulate weight initialization
# # -----------------------------
# np.random.seed(42)

# # Example: 1000 weights initialized uniformly between -0.1 and 0.1
# weights = np.random.uniform(low=-0.1, high=0.1, size=1000)

# # -----------------------------
# # 2. Plot the distribution
# # -----------------------------
# plt.figure(figsize=(7,4))
# sns.histplot(weights, bins=30, kde=False, color="orange", edgecolor="black")
# plt.title("Uniform Distribution for Weight Initialization [-0.1, 0.1]")
# plt.xlabel("Weight Value")
# plt.ylabel("Frequency")
# plt.grid(axis='y', linestyle=':')
# plt.show()

# # -----------------------------
# # 3. Print summary statistics
# # -----------------------------
# print("Mean of weights:", np.mean(weights))
# print("Min weight:", np.min(weights))
# print("Max weight:", np.max(weights))

import matplotlib.pyplot as plt

# If you downloaded Titanic dataset from Kaggle:
# titanic = pd.read_csv("train.csv")

# Or, if you have internet:
# titanic = sns.load_dataset("titanic")

# For now, let’s assume titanic is loaded correctly
# ages = titanic['Age'].dropna()   # Kaggle CSV uses 'Age', seaborn dataset uses 'age'

# # Plot distribution
# plt.figure(figsize=(8,5))
# sns.histplot(ages, bins=30, kde=True, color="teal", edgecolor="black")
# plt.title("Distribution of Passenger Ages (Titanic Dataset)")
# plt.xlabel("Age")
# plt.ylabel("Frequency")
# plt.grid(axis='y', linestyle=':')
# plt.show()

# # Summary statistics + skewness
# print("Summary:\n", ages.describe())
# print("Skewness:", ages.skew())
# print("Its Working")

import numpy as np
my_list = [1,2,3,4,5]
my_list = np.array(my_list)
print(my_list)



