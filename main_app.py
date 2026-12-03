from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.label import Label
from kivy.metrics import dp
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.uix.widget import Widget
from kivy.uix.floatlayout import FloatLayout
from kivy.core.window import Window
from kivy.animation import Animation

from seconds import Seconds
from runner import Runner
from ruffier import test as ruffier_test
from instructions import txt_instruction, txt_test1, txt_test3, txt_sits
from main import check_and_start, check_pulse, show_error

lavender = (0.62, 0.51, 0.73, 1)
dark_lavender = (0.46, 0.26, 0.78, 1)
light_yellow = (0.98, 0.93, 0.87, 1)
button_brown = (0.76, 0.53, 0.42, 1)

Window.clearcolor = lavender


def darker(color, factor=0.8):
    r, g, b, a = color
    return (r * factor, g * factor, b * factor, a)


class ScrButton(Button):
    def __init__(self, screen, direction='right', goal="main", **kwargs):
        super().__init__(**kwargs)
        self.screen = screen
        self.direction = direction
        self.goal = goal
        self.background_normal = ''
        self.background_down = ''
        self.background_color = dark_lavender

    def on_press(self):
        Animation(background_color=darker(dark_lavender), duration=0.1).start(self)

    def on_release(self):
        Animation(background_color=dark_lavender, duration=0.1).start(self)
        self.screen.manager.transition.direction = self.direction
        self.screen.manager.current = self.goal


class MainSrc(Screen):
    def __init__(self, name='main', **kwargs):
        super().__init__(name=name, **kwargs)
        main_layout = BoxLayout(orientation='vertical', padding=30, spacing=20, size_hint=(1, 1))

        label1 = Label(text=f'[color=473224]{txt_instruction}[/color]',
                       halign='left', valign='top', font_size=dp(14),
                       size_hint_y=None, markup=True)
        label1.bind(width=lambda i, v: setattr(i, 'text_size', (v, None)))
        label1.bind(texture_size=lambda i, v: setattr(i, 'height', v[1]))

        input_anchor = AnchorLayout(anchor_x='center', anchor_y='center',
                                    size_hint_y=None, height=dp(100))
        input_layout = GridLayout(cols=2, spacing=10, size_hint=(None, None), 
                                  size=(dp(400), dp(100)))
                
        self.name_input = TextInput(multiline=False, size_hint_x=0.6)
        self.age_input = TextInput(multiline=False, size_hint_x=0.6, input_filter='int')

        input_layout.add_widget(Label(text='[b][color=473224]Введите имя:[/color][/b]',
                                      halign='right', valign='middle', markup=True, size_hint_x=0.4))
        input_layout.add_widget(self.name_input)
        input_layout.add_widget(Label(text='[b][color=473224]Введите возраст:[/color][/b]',
                                      halign='right', valign='middle', markup=True, size_hint_x=0.4))
        input_layout.add_widget(self.age_input)
        
        for child in input_layout.children:
            if isinstance(child, Label):
                child.bind(size=lambda i, v: setattr(i, 'text_size', (v[0], None)))
                
        input_anchor.add_widget(input_layout)

        btn_anchor = AnchorLayout(anchor_x='center', anchor_y='center',
                                  size_hint_y=None, height=dp(60))
        self.btn1 = Button(text='[b][color=473224]Начать[/color][/b]',
                           background_normal='', background_down='',
                           size_hint=(None, None), size=(dp(240), dp(50)),
                           background_color=button_brown, markup=True)
        self.btn1.bind(on_press=lambda i: Animation(background_color=darker(button_brown), duration=0.1).start(i))
        self.btn1.bind(on_release=lambda i: Animation(background_color=button_brown, duration=0.1).start(i))
        self.btn1.bind(on_release=lambda i: check_and_start(self, i))
        btn_anchor.add_widget(self.btn1)

        main_layout.add_widget(Widget(size_hint_y=1))
        main_layout.add_widget(label1)
        main_layout.add_widget(Widget(size_hint_y=1))
        main_layout.add_widget(input_anchor)
        main_layout.add_widget(btn_anchor)
        self.add_widget(main_layout)

    def on_pre_enter(self):
        Window.clearcolor = light_yellow

    def on_leave(self):
        Window.clearcolor = lavender


class SecondSrc(Screen):
    def __init__(self, name='second', **kwargs):
        super().__init__(name=name, **kwargs)
        layout = FloatLayout()

        lbl = Label(text=f'[b]{txt_test1}[/b]', markup=True, font_size=dp(18),
                    halign='center', valign='middle', size_hint=(1, None), height=dp(100),
                    pos_hint={'center_x': 0.5, 'center_y': 0.8})
        lbl.bind(size=lambda i, v: setattr(i, 'text_size', (v[0], None)))

        self.timer = Seconds(total=15, halign='center', valign='middle',
                             size_hint=(None, None), size=(dp(100), dp(60)),
                             pos_hint={'center_x': 0.5, 'center_y': 0.55},
                             font_size=dp(28))

        self.label5_input = TextInput(multiline=False, input_filter='int', font_size=dp(18),
                                      size_hint=(None, None), size=(dp(150), dp(50)),
                                      pos_hint={'center_x': 0.5, 'center_y': 0.35})

        self.bt2 = Button(text="[b]Продолжить[/b]", markup=True, font_size=dp(18),
                          background_normal='', background_down='',
                          background_color=dark_lavender,
                          size_hint=(None, None), size=(dp(240), dp(55)),
                          pos_hint={'center_x': 0.5, 'y': 0.1})
        self.bt2.disabled = True
        self.bt2.bind(on_press=lambda i: Animation(background_color=darker(dark_lavender), duration=0.1).start(i))
        self.bt2.bind(on_release=lambda i: Animation(background_color=dark_lavender, duration=0.1).start(i))
        self.bt2.bind(on_release=self.check_pulse_and_go)

        layout.add_widget(lbl)
        layout.add_widget(self.timer)
        layout.add_widget(self.label5_input)
        layout.add_widget(self.bt2)
        self.add_widget(layout)

    def on_enter(self):
        self.bt2.disabled = True
        self.label5_input.disabled = True
        self.label5_input.text = ""
        self.timer.restart(15)
        self.timer.bind(done=self.enable_button)

    def enable_button(self, instance, value):
        if value:
            self.bt2.disabled = False
            self.label5_input.disabled = False

    def check_pulse_and_go(self, instance):
        if not check_pulse(self.label5_input.text):
            show_error("Пульс должен быть от 1 до 200!")
            return
        self.manager.transition.direction = 'right'
        self.manager.current = 'third'


class ThirdSrc(Screen):
    def __init__(self, name='third', **kwargs):
        super().__init__(name=name, **kwargs)
        layout = FloatLayout()

        lbl = Label(text=f'[b]{txt_sits}[/b]', markup=True, font_size=dp(20),
                    halign='center', valign='middle', size_hint=(1, None), height=dp(50),
                    pos_hint={'center_x': 0.5, 'center_y': 0.85})
        lbl.bind(size=lambda i, v: setattr(i, 'text_size', (v[0], None)))

        self.runner = Runner(total=30, size_hint=(None, None), size=(dp(300), dp(150)),
                             pos_hint={'center_x': 0.5, 'center_y': 0.5})

        self.bt3 = ScrButton(text="[b]Продолжить[/b]", markup=True, font_size=dp(18),
                             goal='fourth', direction='right', screen=self,
                             size_hint=(None, None), size=(dp(240), dp(55)),
                             pos_hint={'center_x': 0.5, 'y': 0.1})
        self.bt3.disabled = True

        self.runner.bind(done=self.on_runner_done)

        layout.add_widget(lbl)
        layout.add_widget(self.runner)
        layout.add_widget(self.bt3)
        self.add_widget(layout)

    def on_enter(self):
        self.bt3.disabled = True
        self.runner.value = 0
        self.runner.done = False
        self.runner.label.text = f'0 / {self.runner.total}'
        self.runner.btn.disabled = False

    def on_runner_done(self, instance, value):
        if value:
            self.bt3.disabled = False


class ForthSrc(Screen):
    def __init__(self, name='fourth', **kwargs):
        super().__init__(name=name, **kwargs)
        layout = FloatLayout()

        lbl = Label(text=f'[b]{txt_test3}[/b]', markup=True, font_size=dp(18),
                    halign='center', valign='middle', size_hint=(1, None), height=dp(140),
                    pos_hint={'center_x': 0.5, 'center_y': 0.75})
        lbl.bind(size=lambda i, v: setattr(i, 'text_size', (v[0], None)))

        input_anchor = AnchorLayout(anchor_x='center', anchor_y='center',
                                    size_hint=(None, None), size=(dp(480), dp(110)),
                                    pos_hint={'center_x': 0.5, 'center_y': 0.4})

        input_layout = GridLayout(cols=2, spacing=10, size_hint=(1, 1))

        lbl_r1 = Label(text="[b]Результат:[/b]", markup=True, halign='right', valign='middle', size_hint_x=0.4)
        lbl_r1.bind(size=lambda i, v: setattr(i, 'text_size', (v[0], None)))
        self.res1_input = TextInput(multiline=False, input_filter='int',
                                    font_size=dp(18), size_hint_x=0.6, text="")

        lbl_r2 = Label(text="[b]Результат после отдыха:[/b]", markup=True, halign='right', valign='middle', size_hint_x=0.4)
        lbl_r2.bind(size=lambda i, v: setattr(i, 'text_size', (v[0], None)))
        self.res2_input = TextInput(multiline=False, input_filter='int',
                                    font_size=dp(18), size_hint_x=0.6, text="")

        input_layout.add_widget(lbl_r1)
        input_layout.add_widget(self.res1_input)
        input_layout.add_widget(lbl_r2)
        input_layout.add_widget(self.res2_input)
        input_anchor.add_widget(input_layout)

        self.bt4 = Button(text="[b]Завершить[/b]", markup=True, font_size=dp(18),
                          background_normal='', background_down='',
                          background_color=dark_lavender,
                          size_hint=(None, None), size=(dp(240), dp(55)),
                          pos_hint={'center_x': 0.5, 'y': 0.1})
        self.bt4.bind(on_press=lambda i: Animation(background_color=darker(dark_lavender), duration=0.1).start(i))
        self.bt4.bind(on_release=lambda i: Animation(background_color=dark_lavender, duration=0.1).start(i))
        self.bt4.bind(on_release=self.check_pulse_and_go)

        layout.add_widget(lbl)
        layout.add_widget(input_anchor)
        layout.add_widget(self.bt4)
        self.add_widget(layout)

    def check_pulse_and_go(self, instance):
        if not check_pulse(self.res1_input.text):
            show_error("Первый пульс должен быть от 1 до 200!")
            return
        if not check_pulse(self.res2_input.text):
            show_error("Второй пульс должен быть от 1 до 200!")
            return
        self.manager.transition.direction = 'right'
        self.manager.current = 'fifth'


class FivthSrc(Screen):
    def __init__(self, name='fifth', **kwargs):
        super().__init__(name=name, **kwargs)
        layout = FloatLayout()

        self.label9 = Label(text="Ваш [b]индекс Руфье[/b]:", markup=True, font_size=dp(28),
                            halign='center', valign='middle', size_hint=(1, None),
                            height=dp(70), pos_hint={'center_x': 0.5, 'center_y': 0.7})
        self.label9.bind(size=lambda i, v: setattr(i, 'text_size', (v[0], None)))

        self.result_label = Label(text="", font_size=dp(24), halign='center', valign='middle',
                                  size_hint=(1, None), height=dp(120),
                                  pos_hint={'center_x': 0.5, 'center_y': 0.5})
        self.result_label.bind(size=lambda i, v: setattr(i, 'text_size', (v[0], None)))

        bt_back = ScrButton(text="[b]В начало[/b]", markup=True, font_size=dp(18),
                            goal='main', direction='left', screen=self,
                            size_hint=(None, None), size=(dp(240), dp(55)),
                            pos_hint={'center_x': 0.5, 'y': 0.2}) 

        bt_exit = Button(text="[b]Выход[/b]", markup=True, font_size=dp(18),
                         background_normal='', background_down='',
                         background_color=dark_lavender,
                         size_hint=(None, None), size=(dp(240), dp(55)),
                         pos_hint={'center_x': 0.5, 'y': 0.05}) 
        bt_exit.bind(on_release=lambda i: App.get_running_app().stop()) 
        bt_exit.bind(on_press=lambda i: Animation(background_color=darker(dark_lavender), duration=0.1).start(i))
        bt_exit.bind(on_release=lambda i: Animation(background_color=dark_lavender, duration=0.1).start(i))

        layout.add_widget(self.label9)
        layout.add_widget(self.result_label)
        layout.add_widget(bt_back)
        layout.add_widget(bt_exit)
        self.add_widget(layout)

    def on_enter(self):
        main_scr = self.manager.get_screen('main')
        second_scr = self.manager.get_screen('second')
        forth_scr = self.manager.get_screen('fourth')

        try:
            P1 = int(second_scr.label5_input.text)
            P2 = int(forth_scr.res1_input.text)
            P3 = int(forth_scr.res2_input.text)
            age = int(main_scr.age_input.text)
        except ValueError:
            self.label9.text = "[b]Проверьте введённые данные[/b]"
            self.result_label.text = ""
            return

        index_text, heart_text = ruffier_test(P1, P2, P3, age)
        self.label9.text = f"[b]{index_text}[/b]"
        self.result_label.text = heart_text


class MyApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(MainSrc())
        sm.add_widget(SecondSrc())
        sm.add_widget(ThirdSrc())
        sm.add_widget(ForthSrc())
        sm.add_widget(FivthSrc())
        return sm


if __name__ == '__main__':
    MyApp().run()