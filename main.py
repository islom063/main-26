import random


# 1. Juft sonlarni chiqarish (1 dan 30 gacha)
def juft_sonlar():
    print("\n--- 1. 1 dan 30 gacha juft sonlar ---")
    i = 2
    while i <= 30:
        print(i, end=" ")
        i += 2
    print()


# 2. Sonlar yig'indisi (0 kiritilguncha)
def sonlar_yigindisi():
    print("\n--- 2. Sonlar yig'indisini hisoblash ---")
    yigindi = 0
    while True:
        son = int(input("Son kiriting (to'xtatish uchun 0): "))
        if son == 0:
            break
        yigindi += son
    print(f"Kiritilgan sonlar yig'indisi: {yigindi}")


# 3. Parolni tekshirish
def parolni_tekshirish():
    print("\n--- 3. Parolni tekshirish ---")
    togri_parol = "python123"
    parol = ""
    while parol != togri_parol:
        parol = input("Parolni kiriting: ")
        if parol != togri_parol:
            print("Parol noto'g'ri, qaytadan urinib ko'ring!")
    print("Xush kelibsiz! Parol to'g'ri.")


# 4. Faktorial hisoblash (N!)
def faktorial_hisoblash():
    print("\n--- 4. Faktorial hisoblash ---")
    n = int(input("N musbat sonini kiriting: "))
    faktorial = 1
    i = 1
    while i <= n:
        faktorial *= i
        i += 1
    print(f"{n}! = {faktorial}")


# 5. Raqamlar yig'indisi
def raqamlar_yigindisi():
    print("\n--- 5. Raqamlar yig'indisi ---")
    son = int(input("Ko'p xonali son kiriting: "))
    temp_son = abs(son)
    yigindi = 0
    while temp_son > 0:
        yigindi += temp_son % 10
        temp_son //= 10
    print(f"{son} sonining raqamlari yig'indisi: {yigindi}")


# 6. Teskari son
def teskari_son():
    print("\n--- 6. Teskari son ---")
    son = int(input("Son kiriting: "))
    temp_son = abs(son)
    teskari = 0
    while temp_son > 0:
        oxirgi_raqam = temp_son % 10
        teskari = teskari * 10 + oxirgi_raqam
        temp_son //= 10
    if son < 0:
        teskari = -teskari
    print(f"Teskari tartibdagi son: {teskari}")


# 7. Karra jadvali
def karra_jadvali():
    print("\n--- 7. Karra jadvali ---")
    n = int(input("N sonini kiriting: "))
    i = 1
    while i <= 10:
        print(f"{n} x {i} = {n * i}")
        i += 1


# 8. Sonni topish o'yini
def sonni_topish_oyini():
    print("\n--- 8. Sonni topish o'yini (1 dan 50 gacha) ---")
    tasodifiy_son = random.randint(1, 50)
    taxmin = None
    while taxmin != tasodifiy_son:
        taxmin = int(input("Taxmingizni kiriting: "))
        if taxmin < tasodifiy_son:
            print("Kattaroq son kiriting!")
        elif taxmin > tasodifiy_son:
            print("Kichikroq son kiriting!")
    print(f"Tabriklaymiz! To'g'ri topdingiz: {tasodifiy_son}")


# 9. Fibonachchi ketma-ketligi
def fibonachchi():
    print("\n--- 9. Fibonachchi ketma-ketligi ---")
    n = int(input("N sonini kiriting: "))
    a, b = 0, 1
    print(f"{n} dan kichik Fibonachchi sonlari:", end=" ")
    while a < n:
        print(a, end=" ")
        a, b = b, a + b
    print()


# 10. Tub sonni aniqlash
def tub_sonni_aniqlash():
    print("\n--- 10. Tub yoki murakkab sonni aniqlash ---")
    n = int(input("N sonini kiriting: "))
    if n <= 1:
        print(f"{n} tub ham, murakkab ham emas.")
        return

    i = 2
    is_prime = True
    while i * i <= n:
        if n % i == 0:
            is_prime = False
            break
        i += 1

    if is_prime:
        print(f"{n} — tub son.")
    else:
        print(f"{n} — murakkab son.")


# Barcha dasturlarni tartib bilan ishga tushirish uchun asosiy menyu
def main():
    while True:
        print("\n================ MENYU ================")
        print("1. Juft sonlarni chiqarish (1-30)")
        print("2. Sonlar yig'indisi (0 bo'lguncha)")
        print("3. Parolni tekshirish")
        print("4. Faktorial hisoblash")
        print("5. Raqamlar yig'indisi")
        print("6. Teskari son")
        print("7. Karra jadvali")
        print("8. Sonni topish o'yini")
        print("9. Fibonachchi ketma-ketligi")
        print("10. Tub sonni aniqlash")
        print("0. Chiqish")
        print("=======================================")

        tanlov = input("Bajarmoqchi bo'lgan topshiriq raqamini kiriting (0-10): ")

        if tanlov == "1":
            juft_sonlar()
        elif tanlov == "2":
            sonlar_yigindisi()
        elif tanlov == "3":
            parolni_tekshirish()
        elif tanlov == "4":
            faktorial_hisoblash()
        elif tanlov == "5":
            raqamlar_yigindisi()
        elif tanlov == "6":
            teskari_son()
        elif tanlov == "7":
            karra_jadvali()
        elif tanlov == "8":
            sonni_topish_oyini()
        elif tanlov == "9":
            fibonachchi()
        elif tanlov == "10":
            tub_sonni_aniqlash()
        elif tanlov == "0":
            print("Dastur yakunlandi. O'qishlaringizda omad!")
            break
        else:
            print("Noto'g mezon kiritdingiz, qaytadan urinib ko'ring.")


if __name__ == "__main__":
    main()