import flet as ft

class Producto(ft.Card):
    def __init__(self, nombre: str, imagen: str):
        super().__init__(
            ft.Column(
                [
                    ft.Image(imagen),
                    ft.Text(nombre)
                ]
            )
        )