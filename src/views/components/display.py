import flet as ft
from views.components.producto import Producto
from typing import Literal

class Display(ft.Column):
    def __init__(self, nombre: str, productos: list[dict], layout: Literal["row", "grid", "grid-sm"]):
        super().__init__(
            [
                ft.Text(nombre),
                ft.Row(
                    [Producto(**p) for p in productos]
                ) if layout == "row" else 
                ft.GridView(
                    [Producto(**p) for p in productos]
                ) if layout == "grid" else
                ft.GridView(
                    [Producto(**p) for p in productos]
                ) if layout == "grid-sm" else
                ft.Container()
            ]
        )