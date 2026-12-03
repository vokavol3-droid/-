from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button


def check_pulse(pulse_str):
    try:
        pulse = int(pulse_str)
    except (ValueError, TypeError):
        return False
    return 1 <= pulse <= 200


def show_error(message):
    layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
    lbl = Label(text=f'[b]{message}[/b]', markup=True, halign='center', valign='middle')
    lbl.bind(size=lambda i, v: setattr(i, 'text_size', (v[0], None)))
    
    btn = Button(text='ОК', size_hint=(1, 0.3))
    popup = Popup(title='Ошибка', content=layout, size_hint=(None, None), size=(300, 200))
    btn.bind(on_release=popup.dismiss)
    
    layout.add_widget(lbl)
    layout.add_widget(btn)
    popup.open()


def check_and_start(screen, instance):
    name = screen.name_input.text.strip()
    age_str = screen.age_input.text.strip()

    if not name:
        show_error('Введите имя!')
        return
        
    if not name.isalpha():
        show_error('Имя должно состоять только из букв!')
        return
        
    try:
        age = int(age_str)
    except ValueError:
        show_error('Возраст должен быть числом!')
        return
        
    if age < 7:
        show_error('Возраст должен быть от 7 лет!')
        return

    screen.manager.transition.direction = 'left'
    screen.manager.current = 'second'