import flet as ft

class Producto_Sheet(ft.BottomSheet):
    def __init__(self, id: int, imagen: str, nombre: str, precio: float, on_click_sumar: ft.ControlEventHandler[ft.IconButton], on_click_restar: ft.ControlEventHandler[ft.IconButton], on_click_agregar: ft.ControlEventHandler[ft.FilledButton], descripcion: str | None = None):
        cantidad = 1
        añadir_btn = ft.FilledButton(
            f"Añadir (${precio * cantidad})",
            bgcolor="#a7201f",
            width=300,
            style=ft.ButtonStyle(padding=15, shape=ft.RoundedRectangleBorder(radius=10)),
            data=id,
            on_click=lambda e: on_click_agregar(e.control.data)
        )
        
        super().__init__(
            ft.Container(
                ft.Column(
                    [
                        ft.Image(imagen),
                        ft.Text(nombre, size=20, weight=ft.FontWeight.W_600),
                        ft.Text(descripcion, size=14, color=ft.Colors.GREY_600, visible=descripcion != None and descripcion != ""),
                        ft.Text(f"${precio:.2f}", size=18, weight=ft.FontWeight.W_500),
                        ft.Row(
                            [
                                ft.Row(
                                    [
                                        ft.IconButton(ft.Icons.ADD, on_click=lambda e: on_click_sumar(e)),
                                        ft.Text(f"{cantidad}"),
                                        ft.IconButton(ft.Icons.REMOVE, on_click=lambda e: on_click_restar(e))
                                    ]
                                ),
                                añadir_btn
                            ]
                        )
                    ],
                    spacing=10,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    tight=True
                ),
                padding=15
            ),
            shape=ft.RoundedRectangleBorder(radius=ft.BorderRadius(15, 15, 0, 0))
        )