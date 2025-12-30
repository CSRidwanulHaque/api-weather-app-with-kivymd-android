import requests
from kivymd.app import MDApp
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.lang import Builder
from kivymd.uix.datatables import MDDataTable
from kivy.metrics import dp

from kivy.uix.anchorlayout import AnchorLayout


from kivymd.uix.datatables import MDDataTable

helper_string = '''
ScreenManager:
    Screen_one:
    Screen_two:
<Screen_one>:
    name: 'scr1'

    MDRectangleFlatButton:
        text: 'Get result'
        user_font_size: '20sp'
        pos_hint: {'center_x':0.5,'center_y':0.5}
        on_release:
            app.get_result()
            root.manager.current = 'scr2'
            root.manager.transition.direction = 'left'


<Screen_two>:
    name: 'scr2'
    MDLabel:
        id: scr2_txt_1
        text: ''
        halign: 'center'
    MDRectangleFlatButton:
        text: 'back'
        user_font_size: '20sp'
        pos_hint: {'center_x':0.9,'center_y':0.95}
        on_release:
            root.manager.current = 'scr1'
            root.manager.transition.direction = 'right'


'''
class Screen_one(Screen):
    pass


class Screen_two(Screen):
    pass


sm = ScreenManager()
sm.add_widget(Screen_one(name='scr1'))
sm.add_widget(Screen_one(name='scr2'))



helper_string = '''
ScreenManager:
    Screen_one:
    Screen_two:
<Screen_one>:
    name: 'scr1'

    MDRectangleFlatButton:
        text: 'Get result'
        user_font_size: '20sp'
        pos_hint: {'center_x':0.5,'center_y':0.5}
        on_release:
            app.get_result()
            root.manager.current = 'scr2'
            root.manager.transition.direction = 'left'


<Screen_two>:
    name: 'scr2'
    MDLabel:
        id: scr2_txt_1
        text: ''
        halign: 'center'
    MDRectangleFlatButton:
        text: 'back'
        user_font_size: '20sp'
        pos_hint: {'center_x':0.9,'center_y':0.95}
        on_release:
            root.manager.current = 'scr1'
            root.manager.transition.direction = 'right'


'''
class Screen_one(Screen):
    pass


class Screen_two(Screen):
    pass


sm = ScreenManager()
sm.add_widget(Screen_one(name='scr1'))
sm.add_widget(Screen_one(name='scr2'))


class demoapp(MDApp):

    def build(self):
        screen = Screen()
        self.help_str = Builder.load_string(helper_string)
        screen.add_widget(self.help_str)
        self.table = MDDataTable(
            pos_hint={'center_x':0.5,'top': 0.90},
            size_hint=(0.95,0.8),
            rows_num=5,
            column_data=[
                ('Tournament',dp(30)),
                ('Match_Id', dp(30)),
                ('Match_name', dp(30)),
                ('TeamA', dp(30)),
                ('TeamB', dp(30)),
                ('Score', dp(30))
            ],
            row_data=[]
        )

        return screen

    def get_result(self):
        url = f"https://mocki.io/v1/3b613eec-3061-44bb-844c-f58c217d5063"
        response = requests.get(url)
        x = response.json()
        print(x)

        print(len(x))
        self.table.rows_num = len(x)

        row_data = []
        for item in x:
            row = [
                str(item['Tournament']),
                str(item['Match_Id']),
                str(item['Match_name']),
                str(item['TeamA']),
                str(item['TeamB']),
                str(item['Score'])
            ]
            row_data.append(row)

        self.table.row_data = row_data

        self.help_str.get_screen('scr2').clear_widgets()
        self.help_str.get_screen('scr2').add_widget(self.table)



demoapp().run()