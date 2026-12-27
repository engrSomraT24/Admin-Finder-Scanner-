from kivy.app import App
from kivy.uix.label import Label
from kivy.core.window import Window

Window.clearcolor = (0.04, 0.055, 0.08, 1)

class TestApp(App):
    def build(self):
        return Label(text="X2.0 HacKbar Finder", font_size=22,
                     color=(0.22, 0.83, 0.33, 1))

if __name__ == "__main__":
    TestApp().run()
