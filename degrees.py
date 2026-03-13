# Імпортуємо модуль для вимірювання часу виконання
import time
import csv

# Імпортуємо deque — оптимальну структуру черги для BFS
# popleft() працює за O(1), на відміну від list.pop(0)
from collections import deque


# ----------------------------
# СТРУКТУРИ ДАНИХ
# ----------------------------

# people:
# {
#     person_id: {
#         "name": ім'я актора,
#         "birth": рік народження,
#         "movie": set(movie_id)  # множина фільмів актора
#     }
# }
people = {}

# movies:
# {
#     movie_id: {
#         "title": назва фільму,
#         "year": рік,
#         "stars": set(person_id)  # множина акторів у фільмі
#     }
# }
movies = {}

# names:
# {
#     "ім'я актора": person_id
# }
# використовується для швидкого пошуку ID по імені
names = {}


# ----------------------------
# ЗЧИТУВАННЯ PEOPLE.CSV
# ----------------------------

with open(r"C:\Users\rabch\OneDrive\Робочий стіл\Python\CS50 AI\degrees\large\people.csv", encoding="utf-8") as actors:

    reader=csv.DictReader(actors)
    for line in reader:
        
        id = line["id"]                    # ID актора
        name = line["name"].lower() # ім'я у нижньому регістрі
        birth = line["birth"]                 # рік народження

        # створюємо запис у словнику people
        people[id] = {
            'name': name,
            'birth': birth,
            'movie': set()  # поки що фільмів немає
        }

        # додаємо у словник names для пошуку по імені
        names[name] = id


# ----------------------------
# ЗЧИТУВАННЯ MOVIES.CSV
# ----------------------------

with open(r"C:\Users\rabch\OneDrive\Робочий стіл\Python\CS50 AI\degrees\large\movies.csv", encoding="utf-8") as films:

    reader=csv.DictReader(films)

    for line in reader:

        id = line["id"]          # ID фільму
        title = line["title"].lower()
        year = line["year"]

        # створюємо запис у словнику movies
        movies[id] = {
            "title": title,
            "year": year,
            "stars": set()  # актори додадуться пізніше
        }


# ----------------------------
# ЗЧИТУВАННЯ STARS.CSV
# ----------------------------

with open(r"C:\Users\rabch\OneDrive\Робочий стіл\Python\CS50 AI\degrees\large\stars.csv", encoding="utf-8") as zirki:
    reader=csv.DictReader(zirki)

    for line in reader:

        person_id = line["person_id"]
        movie_id = line["movie_id"]

        # якщо актора немає в people — пропускаємо
        if person_id not in people:
            continue

        # додаємо фільм до списку фільмів актора
        people[person_id]["movie"].add(movie_id)

        # якщо фільму немає в movies — пропускаємо
        if movie_id not in movies:
            continue

        # додаємо актора до списку акторів фільму
        movies[movie_id]["stars"].add(person_id)


# ----------------------------
# ВВІД КОРИСТУВАЧА
# ----------------------------

source = input("Введіть ім'я зірки з якої почнемо: ").lower()

# перевіряємо чи існує таке ім'я
while source not in names:
    print("Некоректно введено ім'я або його немає у списку.")
    source = input("Введіть коректне ім'я: ").lower()

target = input("Введіть ім'я зірки до якої шукаємо шлях: ").lower()

while target not in names:
    print("Некоректно введено ім'я або його немає у списку.")
    target = input("Введіть коректне ім'я: ").lower()


# отримуємо ID акторів
source_id = names[source]
print(f"Кількість фільмів у {people[source_id]['name']}:", len(people[source_id]["movie"]))
target_id = names[target]
print(f"Кількість фільмів у {people[target_id]['name']}:", len(people[target_id]["movie"]))

# ----------------------------
# BFS (ПОШУК У ШИРИНУ)
# ----------------------------

# черга зберігає:
# (поточний_actor_id, шлях_до_нього)
queue = deque([(source_id, [])])

# множина відвіданих акторів
visited = set()

# запускаємо таймер
start_time = time.time()

count=0
while len(queue) > 0:
    
    count=count+1
    print(f"Черга складає {len(queue)} ітерація № {count} ")
    # беремо перший елемент черги
    
    current_actor, path = queue.popleft()
    #print(f"Перевіряємо {people[current_actor]["name"].title()}")
    # якщо знайшли цільового актора
    if current_actor == target_id:

        previous_actor = source_id

        # path має вигляд:
        # [(movie_id, actor_id), (movie_id, actor_id), ...]
        for movie_id, actor_id in path:

            print(
                f"{people[previous_actor]['name'].title()} "
                f"знімався у фільмі {movies[movie_id]['title'].title()} "
                f"разом з {people[actor_id]['name'].title()}"
            )

            # оновлюємо попереднього актора
            previous_actor = actor_id

        print(f"Шлях зайняв {len(path)} фільмів")
        break


    # якщо ще не відвідували — додаємо у visited
    if current_actor not in visited:
        visited.add(current_actor)
        #print(f"{people[current_actor]['name'].title()} додано у Перевірений")

    # перебираємо всі фільми поточного актора
    for each_movie in people[current_actor]["movie"]:
        #print(f"Фільм в якому знімався {people[current_actor]['name'].title()} це кінокартина {movies[each_movie]['title'].title()} ")

        # перебираємо всіх акторів у цьому фільмі
        for each_actor in movies[each_movie]["stars"]:
            #print(f"Ще один актор {people[each_actor]['name'].title()} у фільмі {movies[each_movie]['title'].title()} ")

            # якщо вже відвідували — пропускаємо
            if each_actor in visited:
                continue

            # додаємо в чергу нового актора
            # і формуємо новий шлях
            queue.append(
                (each_actor, path + [(each_movie, each_actor)])
            )
            #print(f"{people[each_actor]["name"].title()} додано в чергу для дослідження")


# ----------------------------
# ЗАВЕРШЕННЯ ТАЙМЕРА
# ----------------------------

end_time = time.time()
elapsed = end_time - start_time

print(f"Пошук зайняв {elapsed:.2f} секунд")


# якщо черга порожня і break не спрацював —
# значить зв'язку немає
if len(queue) == 0:
    print("Зв'язку між акторами немає.")