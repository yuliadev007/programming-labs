def monitor_transformer_tok(i_list, i_max):
    for time, i in enumerate(i_list):
        if i > i_max:
            print(f"-> Аварийный сигнал! Ток: {i:.2f} А")
            return time, i
max_i = float(input("Введите максимальный ток (например, 20.0): ").replace(',', '.'))
user_input = input("Введите замеры тока через пробел (например, 10.0 11.0 12.0 31.0): ")
tok = [float(x.replace(',', '.')) for x in user_input.split()]
resultat = monitor_transformer_tok(tok, max_i)
print("Результат работы (время, аварийный ток):", resultat)
