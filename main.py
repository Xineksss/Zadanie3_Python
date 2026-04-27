from package.conteiner import ReservoirClass
from package.module_var5 import ReservoirTrianglePentagon
import matplotlib.pyplot as plt
import pandas as pd

def main_menu():
    print("\nМЕНЮ\n"
      "1. Объявление объектов\n"
      "2. Параметры объектов\n"
      "3. Оптимизация объектов\n"
      "4. Сортировка объектов\n"
      "5. Построение графиков\n"
      "0. Выход\n")

def print_materials():
    print("Материал | Плотность | Цена")
    for x in ReservoirClass.MATERIALS:
        print(x, ReservoirClass.MATERIALS[x][0], ReservoirClass.MATERIALS[x][1], sep = " | ")


def start_select_materials():
    select_materials = []
    for x in range(3):
        while True:
            print("Выберите и впишите материал для ", x+1, " объекта")
            material = input("Ваш выбор: ")

            if material not in ReservoirClass.MATERIALS:
                print("Введите корректное название материала")
            else:
                select_materials.append(material); break

    return select_materials

def sortobj():
    print("Выберите параметр по которому хотите отсортировать объекты:\n"
          "1. Объём (V)\n"
          "2. Коэффицент С\n"
          "3. Материал\n"
          "4. Площадь поверхности (F)\n")

    dict_sort_keys = {
        1: lambda x: x[1].emkost,
        2: lambda x: x[1].koeffC,
        3: lambda x: x[1].material,
        4: lambda x: x[1].FF
    }

    objects = [["obj1", obj1], ["obj2", obj2], ["obj3", obj3]]
    reverse_order = None

    select_sort = int(input("Ваш выбор: "))

    print("\nВыберите порядок сортировки:")
    print("1. По возрастанию")
    print("2. По убыванию")

    select_order = int(input("Ваш выбор: "))

    if select_order == 1:
        reverse_order = False
    elif select_order == 2:
        reverse_order = True

    sorted_objects = sorted(objects, key=dict_sort_keys[select_sort], reverse=reverse_order)

    print("\nРезультат сортировки:\n")
    for i in sorted_objects:
        print(i[0], "\n", i[1])

def graphics():
    c_values = [0.2, 0.3, 0.4, 0.43]
    material = "Сталь"
    V_const = 170
    objects = []

    for x in c_values:
        obj = ReservoirTrianglePentagon(material, V_const, x)
        objects.append(obj)

    #График R(H)
    plt.figure()
    txt_r = []
    df_r = []
    for obj in objects:
        dots = list(obj.tabulirovanie(50))
        h_values = [x[0] for x in dots]
        r_values = [obj.FiR(h) for h in h_values]

        plt.plot(h_values, r_values, label = f"c = {obj.koeffC}\n")
        r_append(obj, dots, df_r, txt_r, h_values, r_values)
    plt.xlabel("H")
    plt.ylabel("R")
    plt.savefig("Curves_R(H).jpg")
    plt.show()

    #график F(H)
    plt.figure()
    txt_f = []
    df_f = []
    for obj in objects:
        dots = list(obj.tabulirovanie(50))
        h_values = [x[0] for x in dots]
        f_values = [x[1] for x in dots]

        plt.plot(h_values, f_values, label = f"c = {obj.koeffC}\n")
        f_append(obj, dots, df_f, txt_f)

    plt.xlabel("H")
    plt.ylabel("F")
    plt.savefig("Curves_F(H).jpg")
    plt.show()

    with open("Tabulirovanie_R(H).txt", "w") as f:
        f.writelines(txt_r)
    with open("Tabulirovanie_F(h).txt", "w") as f:
        f.writelines(txt_f)

    df_f = pd.DataFrame(df_f, columns=["c", "H", "F(H)"])
    df_r = pd.DataFrame(df_r, columns=["c", "H", "R(H)"])

    df_f.to_csv("Tabulirovanie_F(h).csv", index=False)
    df_r.to_csv("Tabulirovanie_R(H).csv", index=False)

    with pd.ExcelWriter("Tabulirovanie_F(H)_R(H).xlsx") as writer:
        df_f.to_excel(writer, sheet_name="F(H)", index=False)
        df_r.to_excel(writer, sheet_name="R(H)", index=False)

def f_append(obj, dots, df_f, txt_f):
    txt_f.append(f"Значения для F(H), c = {obj.koeffC}\n")
    txt_f.append("H \t F(H)\n")
    for h, f in dots:
        txt_f.append(f"{h} \t {f}\n")
        df_f.append([obj.koeffC, h, f])


def r_append(obj, dots, df_r, txt_r, h_values, r_values):
    txt_r.append(f"Значения для R(H), c = {obj.koeffC}\n")
    txt_r.append("H \t R(H)\n")
    for h, r in zip(h_values, r_values):
        txt_r.append(f"{h} \t {r}\n")
        df_r.append([obj.koeffC, h, r])

select = None
while True:
    main_menu()
    select = int(input("Ваш выбор: "))

    if select == 1:
        print_materials()
        select_materials = start_select_materials()
        obj1 = ReservoirTrianglePentagon(select_materials[0], 100, 0.2)
        obj2 = ReservoirTrianglePentagon(select_materials[1], 150, 0.3)
        obj3 = ReservoirTrianglePentagon(select_materials[2], 200, 0.43)

    if select == 2:
        for x in range(3):
            print("Параметры объекта", x + 1)
            print(ReservoirClass.items[x])

    if select == 3:
        obj1.optimizaciya()
        obj2.optimizaciya()
        obj3.optimizaciya()
        print("Оптимизация выполнено успешно!")

    if select == 4:
        print("Сортировка объектов:")
        sortobj()

    if select == 5:
        graphics()

    if select == 0:
        break