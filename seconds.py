from kivy.uix.label import Label
from kivy.clock import Clock
from kivy.properties import BooleanProperty

class Seconds(Label):
    done = BooleanProperty(False)

    def __init__(self, total, **kwargs):
        super().__init__(**kwargs)
        self.total=total
        self.current=0
        self.text = 'Прошло 0 секунд'

    def restart(self, total, **kwargs):
        self.total=total
        self.current=0
        self.text = 'Прошло 0 секунд'
        self.done = False
        self.start()

    def start(self):
        Clock.schedule_interval(self.change, 1)

    def change(self, dt):
        self.current +=1
        self.text = "прошло секунд:"+str(self.current)
        if self.current >=self.total:
            self.done = True
            return False