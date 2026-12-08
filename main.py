from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
import random

Window.clearcolor = get_color_from_hex("#120b1c")

class DungeonApp(App):
    def build(self):
        self.room = 0
        self.player_name = ""
        self.attempts = 3
        self.target = 0
        self.state = ""

        layout = BoxLayout(orientation='vertical', padding=15, spacing=10)

        # Текстовое поле
        self.scroll = ScrollView(size_hint=(1, 0.7))
        self.text_label = Label(text="", size_hint_y=None, markup=True, font_name="Roboto")
        self.text_label.bind(texture_size=self.text_label.setter('size'))
        self.scroll.add_widget(self.text_label)
        layout.add_widget(self.scroll)

        # Поле ввода
        self.entry = TextInput(multiline=False, size_hint=(1, 0.15), 
                               background_color=get_color_from_hex("#2a1b42"),
                               foreground_color=get_color_from_hex("#00ffff"))
        layout.add_widget(self.entry)

        # Кнопка
        self.btn = Button(text="Отправить", size_hint=(1, 0.15), 
                          background_color=get_color_from_hex("#ff007f"),
                          background_normal='')
        self.btn.bind(on_press=self.process_input)
        layout.add_widget(self.btn)

        self.start_intro()
        return layout

    def add_text(self, text, color="#e0e0ff"):
        # Простая имитация печати (добавляем с задержкой)
        self.text_label.text += f"[color={color}]{text}[/color]\n"

    def start_intro(self):
        self.add_text("=================================", "#ff007f")
        self.add_text("  ПОДЗЕМЕЛЬЕ ЗАБЫТЫХ КОДОВ", "#ff007f")
        self.add_text("=================================", "#ff007f")
        self.add_text("Много веков назад здесь жили Великие Программисты...")
        self.add_text("Подземелье закрылось. А все двери запечатали замками.")
        self.add_text("\nКак тебя зовут, странник?", "#ffcc00")
        self.state = "name"

    def process_input(self, instance):
        val = self.entry.text.strip()
        self.entry.text = ""
        if not val: return

        if self.state == "name":
            self.player_name = val if val != "admin" else "Создатель"
            self.add_text(f"\nЧто ж, {self.player_name}... Слушай внимательно.", "#00ff88")
            if val == "admin":
                self.show_ending()
            else:
                Clock.schedule_once(lambda dt: self.start_room_1(), 1.5)
                
        elif self.state == "guess":
            self.check_guess(val)
        elif self.state == "echo":
            self.check_echo(val)

    def start_room_1(self):
        self.room = 1
        self.attempts = 3
        self.target = random.choice([12, 15, 18])
        self.text_label.text = "" 
        self.add_text("--- КОМНАТА 1 ---", "#ffcc00")
        self.add_text("«Мой код — двузначное число от 1 до 20. Делится на 3. Больше 10».", "#e0e0ff")
        self.state = "guess"

    def check_guess(self, val):
        if val.lower() == "help":
            self.add_text("Подсказка: код " + ("больше" if self.target > 50 else "меньше") + " 50.", "#ffcc00")
            return
        try:
            guess = int(val)
        except ValueError:
            self.add_text("Это не число!", "#ff4444")
            return

        if guess == self.target:
            self.add_text("ЩЕЛЧОК! Замок открыт.", "#00ff88")
            self.next_room()
        else:
            self.attempts -= 1
            hint = "меньше" if guess > self.target else "больше"
            self.add_text(f"Нет! Загаданное число {hint}. Осталось: {self.attempts}", "#ff4444")
            if self.attempts <= 0:
                self.start_echo()

    def start_echo(self):
        self.add_text("\nПопытки кончились...", "#ff4444")
        self.add_text("«Это твой голос из прошлого. Я знаю ответ.»", "#e0e0ff")
        self.add_text("Последний шанс. Введи код:", "#ffcc00")
        self.state = "echo"

    def check_echo(self, val):
        if val.isdigit() and int(val) == self.target:
            self.add_text("ЭХО ПОМОГЛО! Замок открыт.", "#00ff88")
            self.next_room()
        else:
            self.add_text(f"Голос замолчал. Код был: {self.target}", "#ff4444")
            self.add_text("Ты остался навсегда...", "#ff4444")

    def next_room(self):
        self.room += 1
        if self.room > 7:
            self.show_ending()
            return
        
        self.text_label.text = ""
        self.add_text(f"--- КОМНАТА {self.room} ---", "#ffcc00")
        
        if self.room == 2:
            self.target = 30; self.add_text("«Четное от 10 до 30. Сумма цифр 3. Больше 20».", "#e0e0ff")
        elif self.room == 3:
            self.target = 30; self.add_text("«Минут в 3.5 часах / 7».", "#e0e0ff")
        elif self.room == 4:
            self.target = 15; self.add_text("«Умножить на 4, вычесть 10 = 50».", "#e0e0ff")
        elif self.room == 5:
            self.target = 45; self.add_text("«Нечетное от 30 до 50. Делится на 5. Сумма 9».", "#e0e0ff")
        elif self.room == 6:
            self.target = 1969; self.add_text("«Год высадки на Луну».", "#e0e0ff")
        elif self.room == 7:
            self.target = 83; self.attempts = 4; self.add_text("«1-100. Нечетное, не :3 и 5. Сумма 11. Простое. >50».", "#e0e0ff")
        
        self.state = "guess"

    def show_ending(self):
        self.text_label.text = ""
        self.add_text("=================================", "#00ff88")
        self.add_text(f"Победа! {self.player_name}, ты вышел на свет.", "#e0e0ff")
        self.add_text("Ты прошел подземелье. Теперь ты легенда.", "#00ff88")
        self.add_text("=================================", "#00ff88")
        self.state = "end"

if __name__ == "__main__":
    DungeonApp().run()
