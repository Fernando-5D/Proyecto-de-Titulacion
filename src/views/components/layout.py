import flet as ft
from views.components.producto_tarjeta import Producto
from typing import Literal

class Layout(ft.Column):
    def __init__(self, nombre: str, productos: list[dict], producto_onClick: ft.ControlEventHandler[ft.IconButton], layout: Literal["row", "grid"] = "row"):
        productos_tarjetas = [
            Producto(
                p["id"],
                p["nombre"],
                f"assets/images/{p["imagen"]}",
                p["precio"],
                producto_onClick
            ) for p in productos
        ]
        
        super().__init__(
            [
                ft.Text(nombre, size=20, weight=ft.FontWeight.W_600, margin=ft.Margin(5)),
                ft.GridView(
                    productos_tarjetas, # type: ignore
                    spacing=3,
                    run_spacing=3,
                    runs_count=2,
                    child_aspect_ratio=.65
                ) if layout == "grid" else
                ft.Row(
                    productos_tarjetas, # type: ignore
                    spacing=3,
                    scroll=ft.ScrollMode.AUTO
                )
            ]
        )
        
        self.margin = ft.Margin(top=20)