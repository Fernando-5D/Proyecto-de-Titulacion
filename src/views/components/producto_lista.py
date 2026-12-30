import flet as ft
from decimal import Decimal

class Producto_Lista(ft.ListTile):
    def __init__(self, id: int, imagen: str, nombre: str, cantidad: int, precio: Decimal, eliminar_on_click: ft.ControlEventHandler[ft.IconButton]):
        super().__init__(
            leading=ft.Image(f"assets/images/{imagen}", border_radius=ft.BorderRadius.all(10)),
            title=ft.Text(f"{nombre} x{cantidad}", weight=ft.FontWeight.W_600),
            subtitle=ft.Text(f"${precio:.2f}"),
            trailing=ft.IconButton(
                ft.Icons.REMOVE,
                ft.Colors.ERROR,
                data=id,
                on_click=eliminar_on_click
            )
        )