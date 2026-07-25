import flet as ft

class Producto(ft.Card):
    def __init__(self, nombre: str, imagen: str):
        super().__init__(
            ft.Container(
                ft.Column(
                    [
                        ft.Image(imagen, width=150, border_radius=ft.BorderRadius.all(10)),
                        ft.Text(nombre, size=15, weight=ft.FontWeight.W_600)
                    ]
                ),
                padding=10
            )
        )