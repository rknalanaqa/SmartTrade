import yfinance as yf
import pandas as pd
import webbrowser
from kivy.app import App
from kivy.uix.tabbedpanel import TabbedPanel, TabbedPanelItem
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

# إعدادات ألوان الهوية البصرية (Dark & Professional)
PRIMARY_COLOR = get_color_from_hex('#007BFF')  # أزرق احترافي
BG_COLOR = get_color_from_hex('#121212')       # خلفية داكنة
ACCENT_COLOR = get_color_from_hex('#00E676')   # أخضر للنجاح
TEXT_COLOR = get_color_from_hex('#FFFFFF')     # نص أبيض

Window.clearcolor = BG_COLOR

class SmartTradeInterface(TabbedPanel):
    def __init__(self, **kwargs):
        super(SmartTradeInterface, self). __init__(**kwargs)
        self.do_default_tab = False
        self.tab_pos = 'bottom_mid' # شريط التنقل في الأسفل لسهولة الاستخدام بالجوال

        # --- 1. تبويب التحليل الذكي ---
        self.analysis_tab = TabbedPanelItem(text='التحليل')
        layout1 = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        layout1.add_widget(Label(text="SmartTrade AI", font_size=32, bold=True, color=PRIMARY_COLOR))
        
        self.input = TextInput(text='BTC-USD', hint_text="أدخل رمز العملة (مثلاً BTC-USD)", 
                               multiline=False, size_hint_y=None, height=50,
                               background_color=(0.2, 0.2, 0.2, 1), foreground_color=(1, 1, 1, 1))
        layout1.add_widget(self.input)

        self.btn = Button(text="بدء التحليل الذكي", background_color=PRIMARY_COLOR, 
                          color=(1, 1, 1, 1), bold=True, size_hint_y=None, height=60)
        self.btn.bind(on_press=self.run_analysis)
        layout1.add_widget(self.btn)

        self.result_label = Label(text="نتائج التحليل ستظهر هنا", font_size=18, halign="center")
        layout1.add_widget(self.result_label)
        
        self.analysis_tab.add_widget(layout1)
        self.add_widget(self.analysis_tab)

        # --- 2. تبويب عن التطبيق (الرؤية والرسالة) ---
        self.about_tab = TabbedPanelItem(text='من نحن')
        scroll = ScrollView()
        layout2 = BoxLayout(orientation='vertical', padding=20, spacing=20, size_hint_y=None)
        layout2.bind(minimum_height=layout2.setter('height'))

        about_text = (
            "[b][color=#007BFF]رؤيتنا:[/color][/b]\n"
            "أن نصبح المنصة الرائدة عالمياً في تمكين المتداولين الأفراد من أدوات التحليل الذكي.\n\n"
            "[b][color=#007BFF]رسالتنا:[/color][/b]\n"
            "تبسيط تعقيدات أسواق المال وتحويل البيانات الضخمة إلى إشارات واضحة وقابلة للتنفيذ.\n\n"
            "[b][color=#007BFF]لماذا نحن؟[/color][/b]\n"
            "نعتمد على أدق المؤشرات العالمية (RSI & SMA) لنقدم لك نصيحة مبنية على لغة الأرقام."
        )
        
        self.about_label = Label(text=about_text, markup=True, font_size=16, 
                                 halign="right", valign="top", text_size=(Window.width - 40, None))
        layout2.add_widget(self.about_label)
        
        # رابط سياسة الخصوصية
        privacy_btn = Button(text="سياسة الخصوصية", size_hint_y=None, height=50, 
                             background_flat=True, color=PRIMARY_COLOR)
        privacy_btn.bind(on_press=lambda x: webbrowser.open("https://your-privacy-policy-link.com"))
        layout2.add_widget(privacy_btn)

        scroll.add_widget(layout2)
        self.about_tab.add_widget(scroll)
        self.add_widget(self.about_tab)

    def run_analysis(self, instance):
        symbol = self.input.text.strip()
        try:
            df = yf.download(symbol, period="30d", interval="1d")
            # حساب المؤشرات
            df['SMA5'] = df['Close'].rolling(window=5).mean()
            delta = df['Close'].diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
            rs = gain / loss
            rsi = 100 - (100 / (1 + rs)).iloc[-1]
            price = df['Close'].iloc[-1]

            # منطق التوصية الاحترافية
            if rsi < 30:
                res = "فرصة شراء قوية (تشبع بيعي) ✅"
            elif rsi > 70:
                res = "خطر: تشبع شرائي (تجنب الشراء) ⚠️"
            else:
                res = "السوق مستقر - انتظر إشارة واضحة ⏳"

            self.result_label.text = f"السعر: {price:.2f}\nمؤشر RSI: {rsi:.2f}\n\nالنتيجة: {res}"
        except:
            self.result_label.text = "خطأ في جلب البيانات. تأكد من الرمز."

class SmartTradeApp(App):
    def build(self):
        self.title = "SmartTrade AI"
        return SmartTradeInterface()

if __name__ == "__main__":
    SmartTradeApp().run()
