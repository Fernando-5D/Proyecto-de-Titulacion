import flet as ft

class Producto(ft.Card):
    def __init__(self, nombre: str, imagen: str):
        super().__init__(
            ft.Container(
                ft.Column(
                    [
                        ft.Image(imagen, width=150, border_radius=ft.BorderRadius.all(10)),
                        ft.Row(
                            [
                                ft.Text(nombre, size=15, weight=ft.FontWeight.W_600),
                                ft.IconButton(ft.Icons.ADD_SHOPPING_CART, ft.Colors.WHITE, bgcolor="#a7201f")
                            ]
                        )
                    ]
                ),
                padding=10
            ),
            width=150
        )