import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path


charts = Path("charts")
charts.mkdir(exist_ok=True)

#1
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

plt.plot(days, visitors, linestyle='-', marker='o', color='blue')
plt.title('Посещения библиотеки за неделю')
plt.grid(True)
plt.xlabel('День недели')
plt.ylabel('Посетители, чел')
plt.legend()
plt.show()

#2

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]


plt.bar_label(plt.bar(courses, students, color='blue'))
plt.title('Запись на факультативы')
plt.xlabel('Факультатив')
plt.ylabel('Студенты, чел')
plt.legend()
plt.show()

#3

travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

plt.hist(travel_minutes, bins=6, color='blue', edgecolor='white')
plt.title('Время на дорогу до университета')
plt.xlabel('Время, мин')
plt.ylabel('Число студентов')
plt.grid(True)
plt.show()

#4

study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

plt.scatter(study_hours, test_score, s=70, alpha=0.7)
plt.title('Подготовка и результат теста')
plt.xlabel('Подготовка, часы')
plt.ylabel('Баллы')
plt.show()



#5
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
plt.suptitle('Данные студенческого кампуса')
axes[0].plot(days, visitors, linestyle='-', marker='o', color='blue')
axes[0].set_title('Посещения библиотеки за неделю')
axes[1].bar(courses, students, color='blue')
axes[1].set_title('Запись на факультативы')
plt.tight_layout() # чтобы заголовки не налезали друг на друга
plt.show()




