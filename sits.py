from kivy.uix.label import Label
from kivy.properties import NumericProperty

class Sits(Label):
    total = NumericProperty(30)
    value = NumericProperty(0)

    def __init__(self, total=30, **kwargs):
        super().__init__(**kwargs)
        self.total = total
        self.value = 0
        self.text = f'0 / {self.total}'

    def next(self, *args):
        if self.value < self.total:
            self.value += 1
            self.text = f'{self.value} / {self.total}'
        return self.value