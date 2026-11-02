# variant7_mod.py
def extract_errors(log_lines):
    """Фильтрует список строк, оставляя только записи со статусом 'ERROR'."""
    error_logs = []
    for line in log_lines:
        if 'ERROR' in line:
            error_logs.append(line)
    return error_logs
def get_error_codes(log_lines):
    """Извлекает множество (set) уникальных числовых кодов ошибок из логов."""
    codes = set()
    for line in log_lines:
        if 'ERROR' in line:
            # Разбиваем строку по пробелам. 
            # Например, '[ERROR', '404]', 'Sensor', 'missing'
            parts = line.split()
            # Берем вторую часть '404]' и очищаем от символов '[' и ']'
            code = parts[1].replace('[', '').replace(']', '')
            codes.add(code)
    return codes
def get_recent_logs(log_lines, count=5):
    """Возвращает свежие записи в обратном порядке с помощью срезов."""
    # Берем последние count записей: [-count:]
    # И разворачиваем их в обратном хронологическом порядке: [::-1]
    return log_lines[-count:][::-1]
if __name__ == '__main__':
    test_logs = ['[INFO] Start', '[ERROR 404] No sensor', '[ERROR 500] Fail']
    print("[Автотест] Ошибки:", extract_errors(test_logs))
    print("[Автотест] Коды:", get_error_codes(test_logs))
    print("[Автотест] Свежие:", get_recent_logs(test_logs, 2))
