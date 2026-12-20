__version__ = "1.0.0"

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.core.window import Window
from kivy.metrics import dp

Window.clearcolor = (0.97, 0.96, 0.99, 1)

KV = '''
#:import dp kivy.metrics.dp

<MainScreen>:
    BoxLayout:
        orientation: 'vertical'
        spacing: dp(10)
        padding: dp(16)

        BoxLayout:
            size_hint_y: None
            height: dp(65)
            Label:
                text: '[b]YORIDE[/b]'
                markup: True
                font_size: '27sp'
                color: .48,.20,.75,1
                halign: 'left'
            Label:
                text: '● Online'
                color: 0,.6,.2,1
                size_hint_x: .5

        BoxLayout:
            orientation: 'vertical'
            size_hint_y: None
            height: dp(160)
            padding: dp(15)
            canvas.before:
                Color:
                    rgba: .40,.18,.68,1
                RoundedRectangle:
                    pos: self.pos
                    size: self.size
                    radius: [20]

            Label:
                text: '[b]YORIDE[/b]'
                markup: True
                font_size: '30sp'
                color: 1,1,1,1
            Label:
                text: 'Teman perjalananmu setiap hari'
                color: 1,1,1,1
            Label:
                text: '🏍️   PERJALANAN MUDAH DAN NYAMAN'
                color: 1,1,1,1

        Label:
            text: '[b]Mau pergi ke mana?[/b]'
            markup: True
            font_size: '20sp'
            color: .15,.12,.2,1
            size_hint_y: None
            height: dp(35)
            halign: 'left'

        TextInput:
            id: pickup
            hint_text: 'Lokasi penjemputan'
            multiline: False
            size_hint_y: None
            height: dp(48)
            padding: dp(12)

        TextInput:
            id: destination
            hint_text: 'Masukkan tujuan perjalanan'
            multiline: False
            size_hint_y: None
            height: dp(48)
            padding: dp(12)

        Label:
            text: '[b]Pilih layanan[/b]'
            markup: True
            color: .15,.12,.2,1
            size_hint_y: None
            height: dp(35)
            halign: 'left'

        GridLayout:
            cols: 2
            spacing: dp(10)
            size_hint_y: None
            height: dp(100)

            Button:
                text: '🏍️\\nYoride Motor'
                background_normal: ''
                background_color: .48,.20,.75,1
                on_release: app.choose('Yoride Motor')

            Button:
                text: '📦\\nYoride Delivery'
                background_normal: ''
                background_color: .48,.20,.75,1
                on_release: app.choose('Yoride Delivery')

        Button:
            text: 'PESAN SEKARANG'
            size_hint_y: None
            height: dp(52)
            background_normal: ''
            background_color: .35,.12,.60,1
            on_release: app.order()

        Label:
            id: result
            text: 'Selamat datang di YORIDE!'
            color: .25,.15,.35,1

        Widget:

        BoxLayout:
            size_hint_y: None
            height: dp(45)
            Label:
                text: 'Beranda'
                color: .48,.20,.75,1
            Label:
                text: 'Pesanan'
                color: .48,.20,.75,1
            Label:
                text: 'Profil'
                color: .48,.20,.75,1


'''

class MainScreen(Screen):
    pass

class YorideApp(App):

    service = "Yoride Motor"

    def build(self):
        self.title = "Yoride"
        return Builder.load_string(KV)

    def choose(self, service):
        self.service = service
        self.root.ids.result.text = "Layanan dipilih: " + service

    def order(self):
        pickup = self.root.ids.pickup.text.strip()
        destination = self.root.ids.destination.text.strip()

        if not pickup or not destination:
            self.root.ids.result.text = "Isi lokasi jemput dan tujuan dahulu."
            return

        self.root.ids.result.text = (
            "PESANAN SIMULASI BERHASIL\\n"
            + self.service + "\\n"
            + pickup + " → " + destination
            + "\\nTarif belum dihitung."
        )

YorideApp().run()
