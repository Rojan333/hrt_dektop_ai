import flet as ft

def main(page: ft.Page):
    page.title="heeert"
    page.add(ft.FloatingActionButton(icon=ft.Icons.ADD))


ft.app(target=main)