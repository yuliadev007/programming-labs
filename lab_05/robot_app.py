import abc
import tkinter as tk
from tkinter import ttk, messagebox
class State(abc.ABC):
    """Базовый абстрактный класс для состояний конечного автомата робота."""
    def __init__(self, name: str):
        if not name:
            raise ValueError("Имя состояния не может быть пустым")
        self._name = name
    @property
    def name(self) -> str:
        """Свойство (инкапсуляция) для безопасного чтения имени состояния."""
        return self._name
    @abc.abstractmethod
    def on_event(self, event: str) -> "State":
        """
        Абстрактный метод обработки события (полиморфизм).
        Должен возвращать новый объект состояния или вызывать ValueError.
        """
        pass
    def __str__(self) -> str:
        """Строковое представление объекта для вывода в интерфейс."""
        return self._name
class IdleState(State):
    """Состояние 'Ожидание' (Робот стоит и готов к запуску)."""
    def __init__(self):
        # Вызов конструктора базового класса
        super().__init__("Ожидание (Idle)")
    def on_event(self, event: str) -> State:
        if event == "Старт":
            return MovingState()
        elif event == "Авария":
            return ErrorState()
        else:
            raise ValueError(f"Переход из [Ожидание] по событию '{event}' невозможен!")
class MovingState(State):
    """Состояние 'Движение' (Робот выполняет перемещение)."""
    def __init__(self):
        super().__init__("Движение (Moving)")
    def on_event(self, event: str) -> State:
        if event == "Стоп":
            return IdleState()
        elif event == "Авария":
            return ErrorState()
        else:
            raise ValueError(f"Переход из [Движение] по событию '{event}' невозможен!")
class ErrorState(State):
    """Состояние 'Ошибка' (Аварийная блокировка)."""
    def __init__(self):
        super().__init__("Ошибка (Error)")
    def on_event(self, event: str) -> State:
        # логика переходов для состояния Error
        if event == "Сброс":
            return IdleState()
        else:
            raise ValueError("Робот заблокирован в состоянии Ошибки! Сначала нажмите 'Сброс'.")
class RobotStateMachine:
    """Класс управления контекстом конечного автомата (FSM)."""
    def __init__(self):
        self._current_state = IdleState()
    @property
    def current_state(self) -> State:
        """Свойство для контролируемого доступа к текущему состоянию."""
        return self._current_state
    @current_state.setter
    def current_state(self, state: State):
        """Сеттер с проверкой типа данных (Инкапсуляция)."""
        if not isinstance(state, State):
            raise TypeError("Переданный объект не является валидным состоянием типа State")
        self._current_state = state
    def process_event(self, event: str) -> str:
        """
        Передаёт событие текущему состоянию (Полиморфизм).
        Возвращает строку с описанием успешного перехода.
        """
        old_state = self._current_state 
        new_state = self._current_state.on_event(event)
        self.current_state = new_state 
        return f"УСПЕХ: [{old_state}] ➔ ({event}) ➔ [{new_state}]"
class RobotApp(tk.Tk):
    """Главное окно приложения графического интерфейса автомата робота."""
    def __init__(self, fsm: RobotStateMachine):
        super().__init__()
        self.title("Конечный автомат мобильного робота")
        self.geometry("550x400")
        self.resizable(False, False)
        # Ссылка на объект бизнес-логики
        self.fsm = fsm
        # Переменная Tkinter для автоматического обновления текста метки
        self.status_var = tk.StringVar()
        self.update_status_label()
        # Построение интерфейса
        self._build_widgets()
        self.log_message("Система инициализирована. Робот готов к работе.")
    def _build_widgets(self):
        """Создание и размещение виджетов (использовано 4 типа виджетов)."""
        # 1. виджет Рамка-группировка
        status_frame = ttk.LabelFrame(self, text=" Текущий статус робота ")
        status_frame.pack(fill="x", padx=10, pady=5)
        # 2. виджет Текстовая метка состояния
        lbl_status = ttk.Label(
            status_frame, 
            textvariable=self.status_var, 
            font=("Helvetica", 12, "bold"),
            foreground="#0056b3"
        )
        lbl_status.pack(pady=10)
        # Рамка для кнопок управления
        control_frame = ttk.LabelFrame(self, text=" Команды / События ")
        control_frame.pack(fill="x", padx=10, pady=5)
        # 3. виджеты Кнопки генерации событий
        events = [("Старт", "#28a745"), ("Стоп", "#ffc107"), ("Авария", "#dc3545"), ("Сброс", "#17a2b8")]
        # Сетка для размещения кнопок в ряд
        for i, (event_name, _) in enumerate(events):
            btn = ttk.Button(
                control_frame, 
                text=event_name, 
                command=lambda ev=event_name: self.handle_button_click(ev)
            )
            btn.grid(row=0, column=i, padx=5, pady=8, sticky="ew")
            control_frame.columnconfigure(i, weight=1)
        # Рамка для журнала переходов
        log_frame = ttk.LabelFrame(self, text=" Журнал переходов и ошибок ")
        log_frame.pack(fill="both", expand=True, padx=10, pady=5)
        # 4. виджет Многострочный журнал событий
        self.txt_log = tk.Text(log_frame, wrap="word", font=("Consolas", 10), state="disabled")
        self.txt_log.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        scrollbar = ttk.Scrollbar(log_frame, command=self.txt_log.yview)
        scrollbar.pack(side="right", fill="y")
        self.txt_log.config(yscrollcommand=scrollbar.set)
    def update_status_label(self):
        """Обновляет значение текстовой переменной на экране."""
        self.status_var.set(f"Текущее состояние: {self.fsm.current_state}")
    def log_message(self, message: str):
        """Безопасно добавляет запись в заблокированный виджет Text."""
        self.txt_log.config(state="normal")
        self.txt_log.insert(tk.END, message + "\n")
        self.txt_log.see(tk.END)  # Автоматическая прокрутка вниз
        self.txt_log.config(state="disabled")
    def handle_button_click(self, event: str):
        """Обработчик событий нажатия кнопок с перехватом исключений."""
        try:
            # Попытка совершить переход в модели
            result_msg = self.fsm.process_event(event)
            self.log_message(result_msg)
            self.update_status_label()
        except ValueError as err:
            # Фиксация недопустимого перехода в журнале без падения программы
            error_msg = f"ОТКЛОНЕНО: {err}"
            self.log_message(error_msg)
            # Выводим предупреждение пользователю
            messagebox.showwarning("Недопустимый переход", str(err))
def main():
    """Главная функция для инициализации модели и запуска GUI."""
    # Создаем объект конечного автомата (Модель)
    fsm_model = RobotStateMachine()
    # Создаем графическое окно и передаем туда модель
    app = RobotApp(fsm_model)
    # Запуск главного цикла обработки сообщений ОС
    app.mainloop()
if __name__ == "__main__":
    main()


        
    
