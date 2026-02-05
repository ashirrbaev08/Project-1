import flet as ft
from datetime import datetime


def main(page:ft.Page):
    page.title = "Мое первое приложение!"
    page.theme_mode = ft.ThemeMode.DARK

    text_hello = ft.Text("Hello world!",text_align=ft.TextAlign.CENTER)



    def on_button_click(_):
        name = name_input.value

        if name:
            now = datetime.now()
            now2 = now.strftime("%Y:%m:%d - %H:%M:%S")
            text_hello.value = f"Hello {name} \nВремя ввода: {now2}"
            name_input.value = None
            text_hello.color = None

        else:
            text_hello.value = "Введите корректное имя!"
            text_hello.color = ft.Colors.RED


    elevated_button = ft.ElevatedButton("send",icon=ft.Icons.SEND,
                            color=ft.Colors.YELLOW,icon_color=ft.Colors.ORANGE,on_click=on_button_click)


    elevated_button.icon = ft.Icons.ADD

    name_input = ft.TextField(label="Введите что нибудь",on_submit=on_button_click)



    def theme_change(_):

        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT

        else:
            page.theme_mode = ft.ThemeMode.DARK


    theme_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_5_OUTLINED,on_click=theme_change)

    main_button = ft.Row([name_input,elevated_button,theme_button],alignment=ft.MainAxisAlignment.CENTER)

    



        

    page.add(text_hello,main_button)

    



ft.run(main)