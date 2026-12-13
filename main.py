from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.uix.textinput import TextInput

class InceApp(App):
    def build(self):
        self.nama = "Bos"
        self.panggilan = "Kak"
        self.volume = 80
        
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        
        # LOGO - FOTO BOS PAKE HEADSET
        layout.add_widget(Image(source='logo-ince.png', size_hint=(1, 0.4)))
        
        self.teks = Label(text="Halo! Kenalin aku INCE VOICE!\nKamu mau dipanggil apa?", font_size=18)
        layout.add_widget(self.teks)
        
        self.input_nama = TextInput(hint_text="Ketik nama kamu di sini...", multiline=False, size_hint=(1, 0.15))
        layout.add_widget(self.input_nama)
        
        btn_kenal = Button(text="KENALAN SAMA INCE", background_color=(0, 0.7, 0, 1), size_hint=(1, 0.15))
        btn_kenal.bind(on_press=self.kenalan)
        layout.add_widget(btn_kenal)
        
        btn_baca = Button(text="📩 BACAIN WA (TEST)", background_color=(0, 0.5, 1, 1), size_hint=(1, 0.15))
        btn_baca.bind(on_press=self.bacain)
        layout.add_widget(btn_baca)
        
        btn_gede = Button(text="🔊 GEDEIN VOLUME", background_color=(1, 0.6, 0, 1), size_hint=(1, 0.15))
        btn_gede.bind(on_press=self.gedein)
        layout.add_widget(btn_gede)
        
        btn_kecil = Button(text="🔉 KECILIN VOLUME", background_color=(0.6, 0, 0.8, 1), size_hint=(1, 0.15))
        btn_kecil.bind(on_press=self.kecilin)
        layout.add_widget(btn_kecil)
        
        return layout
    
    def kenalan(self, instance):
        nama = self.input_nama.text
        if nama:
            self.nama = nama
            self.teks.text = f"Siap {nama}! Mulai sekarang aku manggil kamu {nama}!\nAda WA masuk, langsung aku bacain ya!"
        else:
            self.teks.text = "Isi dulu nama kamu, Bos!"
    
    def bacain(self, instance):
        self.teks.text = f"{self.nama}, ada WA dari Bu Lilis:\nBesok rapat jam 9, datang ya!"
    
    def gedein(self, instance):
        self.volume += 20
        if self.volume > 100: self.volume = 100
        self.teks.text = f"Siap {self.nama}, udah aku gedein!\nSekarang volume {self.volume}%!"
    
    def kecilin(self, instance):
        self.volume -= 20
        if self.volume < 0: self.volume = 0
        self.teks.text = f"Siap {self.nama}, udah aku kecilin!\nSekarang volume {self.volume}%!"

if __name__ == '__main__':
    InceApp().run()