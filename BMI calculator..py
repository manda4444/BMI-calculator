#BmI calculator


def main():
    weight = float(input("how much do you weight ?"))
    height = float(input("how tall are you ?"))

    BMI = weight/(height)**2

    if BMI < 18.5:
        print("YOU are uderweight, you need to eat 8 kurt enjera during luch time(I am not kidding!!")
    elif BMI <= 24.9 and BMI >= 18.5:
        print("you are normal weight!!")
    elif 25<=BMI<=24.9:
        print("overweight")
    elif BMI >= 30:
        print("Obese")

main()
