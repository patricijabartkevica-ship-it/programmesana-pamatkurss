
import json

# 1. uzdevums: Ierakstīt un nolasīt TXT failu

with open("61_dati.txt", "w", encoding="utf-8") as f:
    f.write("Pirmā rinda\n")

with open("61_dati.txt", "r", encoding="utf-8") as f:
    print(f.read())


# 2. uzdevums: Salīdzināt w un a režīmus

with open("61_dati.txt", "a", encoding="utf-8") as f:
    f.write("Pirmā rinda\n")


# 3. uzdevums: Saglabāt JSON datus

dati = {
    "vards": "Anna",
    "punkti": 100,
    "materiali": ["marķieris", "papīrs"]
}

with open("61_save.json", "w", encoding="utf-8") as f:
    json.dump(dati, f, indent=4, ensure_ascii=False)

with open("61_save.json", "r", encoding="utf-8") as f:
    ielade = json.load(f)

print(ielade["punkti"])


# Papildu uzdevums: Nolasīt TXT failu pa rindām

with open("61_dati.txt", "r", encoding="utf-8") as f:
    for rinda in f:
        print(rinda.strip())
