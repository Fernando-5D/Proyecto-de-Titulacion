import flet as ft
from views.components.producto import Producto
from typing import Literal

class Layout(ft.Column):
    def __init__(self, nombre: str, productos: list[dict], layout: Literal["row", "grid"] = "row"):
        super().__init__(
            [
                ft.Text(nombre, size=20, weight=ft.FontWeight.W_600),
                ft.GridView(
                    [Producto(p["nombre"], f"assets/img/{p["imagen"]}") for p in productos], # type: ignore
                    runs_count=2,
                    child_aspect_ratio=.75
                ) if layout == "grid" else
                ft.Row(
                    [Producto(p["nombre"], f"assets/img/{p["imagen"]}") for p in productos], # type: ignore
                    scroll=ft.ScrollMode.AUTO
                )
            ]
        )