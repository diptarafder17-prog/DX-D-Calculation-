from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout


class Calculator(App):
    def build(self):
        root = BoxLayout(orientation="vertical", padding=10, spacing=10)

        self.display = TextInput(
            text="",
            readonly=True,
            multiline=False,
            font_size=32,
            size_hint_y=0.2
        )
        root.add_widget(self.display)

        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["0", ".", "=", "+"],
            ["C"]
        ]

        grid = GridLayout(
            cols=4,
            spacing=5,
            size_hint_y=0.8
        )

        for row in buttons:
            for value in row:
                button = Button(
                    text=value,
                    font_size=24
                )
                button.bind(on_press=self.press)
                grid.add_widget(button)

        root.add_widget(grid)
        return root

    def press(self, button):
        value = button.text

        if value == "C":
            self.display.text = ""

        elif value == "=":
            try:
                self.display.text = str(
                    eval(self.display.text, {"__builtins__": None}, {})
                )
            except Exception:
                self.display.text = "Error"

        else:
            self.display.text += value


if __name__ == "__main__":
    Calculator().run()
