import flet as ft
from decimal import Decimal
class Producto(ft.Card):
    def __init__(self, id: int, nombre: str, imagen: str, precio: Decimal, onClick: ft.ControlEventHandler[ft.IconButton]):
        super().__init__(
            ft.Container(
                ft.Column(
                    [
                        ft.Image(imagen, width=150, border_radius=ft.BorderRadius.all(10)),
                        ft.Row(
                            [
                                ft.Column(
                                    [
                                        ft.Text(nombre, size=15, weight=ft.FontWeight.W_600),
                                        ft.Text(f"${precio}", size=13, weight=ft.FontWeight.W_400, color=ft.Colors.GREY_400)
                                    ],
                                    spacing=5,
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    expand=True
                                ),
                                ft.IconButton(
                                    ft.Icons.ADD,
                                    ft.Colors.WHITE,
                                    bgcolor="#a7201f",
                                    data=id,
                                    on_click=onClick
                                )
                            ],
                            expand=True
                        )
                    ]
                ),
                padding=10
            )
        )
        
        self.width=180
        self.height=275