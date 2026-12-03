from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.metrics import dp
from kivy.properties import NumericProperty, BooleanProperty
from kivy.clock import Clock


class Runner(BoxLayout):
    value = NumericProperty(0)
    total = NumericProperty(30)
    done = BooleanProperty(False)

    def __init__(self, total=30, **kwargs):
        super().__init__(**kwargs)
        self.total = total
        self.orientation = 'vertical'
        self.spacing = dp(20)
        self.size_hint = (1, None)
        self.height = dp(150)
        self._clock_event = None

        self.label = Label(
            text=f'0 / {self.total}',
            font_size=dp(36), halign='center', valign='middle'
        )
        self.label.bind(size=lambda inst, val: setattr(inst, 'text_size', (val[0], None)))

        self.btn = Button(
            text='[b]Начать[/b]', markup=True,
            background_normal='', background_down='',
            background_color=(0.46, 0.26, 0.78, 1),
            size_hint=(None, None), size=(dp(150), dp(50)),
            pos_hint={'center_x': 0.5}
        )
        self.btn.bind(on_release=self.start)

        self.add_widget(self.label)
        self.add_widget(self.btn)

    def start(self, *args):
        self.value = 0
        self.done = False
        self.label.text = f'0 / {self.total}'
        self.btn.disabled = True
        
        if self._clock_event:
            self._clock_event.cancel()
            
        self._clock_event = Clock.schedule_interval(self.next, 45 / 30)

    def next(self, dt):
        self.value += 1
        self.label.text = f'{self.value} / {self.total}'
        
        if self.value >= self.total:
            self.btn.disabled = True
            self.done = True
            return False