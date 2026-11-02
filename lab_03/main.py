# main.py
import sys
# Импортируем функции из созданного модуля
from variant7_mod import extract_errors, get_error_codes, get_recent_logs
def main():
    # Читаем количество запрашиваемых записей из аргументов командной строки.
    # Если аргумент не передали (длина sys.argv меньше 2), берем дефолтное значение 3.
    if len(sys.argv) > 1:
        count = int(sys.argv[1])
    else:
        count = 3
    #  Исходный массив логов промышленного контроллера (как в задании)
    logs = [
        '[INFO] System start', 
        '[ERROR 404] Sensor missing', 
        '[WARN] Low battery', 
        '[ERROR 500] PLC disconnect', 
        '[ERROR 404] Sensor missing'
    ]
    #  Вызываем функции из модуля
    all_errors = extract_errors(logs)
    unique_codes = get_error_codes(logs)
    recent = get_recent_logs(logs, count)
    #  Выводим отчет на экран
    print(" АНАЛИЗАТОР ЛОГОВ АСУ ТП ")
    print(f"Аварийные события: {len(all_errors)}")
    print(f"Уникальные коды ошибок (set): {unique_codes}")
    print(f"Свежие логи (запрошено: {count}, срез [-{count}:][::-1]): {recent}")
if __name__ == '__main__':
    main()
