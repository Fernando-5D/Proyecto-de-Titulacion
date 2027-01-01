import flet as ft

class Producto_Sheet(ft.BottomSheet):
    def __init__(self, id: int, imagen: str, nombre: str, precio: float, on_click_sumar: ft.ControlEventHandler[ft.IconButton], on_click_restar: ft.ControlEventHandler[ft.IconButton], on_click_agregar: ft.ControlEventHandler[ft.FilledButton], descripcion: str | None = None):
        self.cantidad = 1
        añadir_btn = ft.FilledButton(
            f"Añadir (${precio * self.cantidad})",
            bgcolor="#a7201f",
            width=170,
            style=ft.ButtonStyle(padding=15, shape=ft.RoundedRectangleBorder(radius=10)),
            data=id,
            on_click=lambda e: on_click_agregar(e.control.data)
        )
        
        super().__init__(
            ft.Container(
                ft.Column(
                    [
                        ft.Image(f"assets/images/{imagen}"),
                        ft.Row(
                            [
                                ft.Text(nombre.title(), size=20, weight=ft.FontWeight.W_600),
                                ft.IconButton(ft.Icons.CLOSE, ft.Colors.GREY)
                            ],
                            ft.MainAxisAlignment.SPACE_BETWEEN
                        ),
                        ft.Text(descripcion.capitalize(), size=14, color=ft.Colors.GREY_600, visible=descripcion != None and descripcion != ""),
                        ft.Text(f"${precio:.2f}", size=18, weight=ft.FontWeight.W_500),
                        ft.Row(
                            [
                                ft.Row(
                                    [
                                        ft.IconButton(ft.Icons.ADD, on_click=lambda e: on_click_sumar(e)),
                                        ft.Text(f"{self.cantidad}"),
                                        ft.IconButton(ft.Icons.REMOVE, on_click=lambda e: on_click_restar(e))
                                    ]
                                ),
                                añadir_btn
                            ]
                        )
                    ],
                    spacing=10,
                    tight=True
                ),
                padding=15
            ),
            shape=ft.RoundedRectangleBorder(radius=ft.BorderRadius(15, 15, 0, 0))
        )