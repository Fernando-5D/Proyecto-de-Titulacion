import flet as ft
from typing import Literal
from decimal import Decimal

class Layout(ft.Column):
    def __init__(self, nombre: str, productos: list[dict], producto_on_click: ft.ControlEventHandler[ft.IconButton], layout: Literal["row", "grid"] = "row"):
        class Producto_Tarjeta(ft.Card):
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
                                                ft.Text(f"${precio}", size=15, weight=ft.FontWeight.W_400, color=ft.Colors.GREY)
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
        
        productos_tarjetas = [
            Producto_Tarjeta(
                p["id"],
                p["nombre"],
                f"assets/images/{p["imagen"]}",
                p["precio"],
                producto_on_click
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