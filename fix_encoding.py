def convert_names():
    with open("data/final/names_cp1251.txt", "r", encoding="cp1251") as f:
        text = f.read()
    with open("output/names_fixed.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("✅ Кодировка исправлена: output/names_fixed.txt")

if __name__ == "__main__":
    convert_names()  
