import os

print("Текущая папка:")
print(os.getcwd())

FOLDER_PATH = "parsed_decisions"

print("\nСодержимое parsed_decisions:")

if os.path.exists(FOLDER_PATH):

    files = os.listdir(FOLDER_PATH)

    print(files)

else:
    print("Папка parsed_decisions НЕ найдена")