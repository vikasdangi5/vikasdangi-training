#DAY 5 (NUMPY)
import numpy as np



# numbers = np.array([1,2,3,4,5])
# print(numbers*2)
# print(type(numbers))



# for 2D array
# arr = np.array([
#     [1,2,3],
#     [4,5,6]
# ])
# print(arr[0][1])
# print(arr.shape)





# marks = np.array([80,95,22,88,44,55])
# print("Total",np.sum(marks))
# print("Average",np.mean(marks))
# print("Highest",np.max(marks))
# print("Lowest",np.min(marks))





# # 1
# num = np.array([10, 20, 30, 40, 50])
# print(num)




# # 2
# arr = np.array([5, 10, 15, 20, 25])
# print(arr[0])
# print(arr[4])
# print(arr[2])




# # 3
# arr2 = np.array([1, 2, 3, 4, 5])
# arr2[2] = 100
# print(arr2)




# # 4
# arr = np.array([11, 22, 33, 44, 55])
# print(len(arr2))




# # 5
# arr = np.array([1, 2, 3, 4, 5])
# print(arr+10)




# # 6
# arr = np.array([2, 4, 6, 8])
# print(arr*5)




# # 7
# arr =np.array([1, 2, 3, 4, 5])
# print(arr*arr)




# # 8
# marks = np.array([80, 70, 90, 60, 85])
# print("Total",np.sum(marks))




# # 9
# marks = np.array([80, 70, 90, 60, 85])
# print("Average",np.average(marks))





# # 10
# marks2 = np.array([45, 90, 23, 67, 88])
# print("maximum",np.max(marks2))
# print("minimum",np.min(marks2))













# # (PANDAS)
# import pandas as pd
# players = {
#     "Player": ["Messi", "Mbappe" ,"Haaland"],
#     "Goals":[5,7,6]
# }

# df = pd.DataFrame(players)
# print(df)
# print(df["Player"])
# # print(df["Goals"].sum)
# # print(df["Goals"].mean)
# print(df[df["Goals"]>5])








# ( MATPLOTLIB )
# import matplotlib.pyplot as plt
# players = ["Ronaldo","Messi","Mbappe","Haaland","Neymar.jr"]
# goals = [5,7,6,4,5]
# plt.bar(players,goals)
# plt.title("Fifs Goals")
# plt.xlabel("players")
# plt.ylabel("Goals")
# plt.show()


# matches = [1,2,3,4,5,6]
# goals = [2,1,3,0,4]

# plt.plot(matches,goals)
# plt.show()

# plt.pie([40,62,25], labels=["messi", "mane", "neil"])
# plt.show()