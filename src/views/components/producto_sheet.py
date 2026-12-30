import flet as ft

class Producto_Sheet(ft.BottomSheet):
    def __init__(self, imagen: str, nombre: str, descripcion: str, precio: float, on_click_agregar: ft.ControlEventHandler[ft.FilledButton]):
        super().__init__(
            ft.Container(
                ft.Column(
                    [
                        ft.Image(imagen),
                        ft.Text(nombre, size=20, weight=ft.FontWeight.W_600),
                        ft.Text(descripcion, size=14, color=ft.Colors.GREY_600),
                        ft.Text(f"${precio:.2f}", size=18, weight=ft.FontWeight.W_500),
                        ft.FilledButton(
                            "Agregar al carrito",
                            bgcolor="#a7201f",
                            width=300,
                            style=ft.ButtonStyle(
                                padding=15,
                                shape=ft.RoundedRectangleBorder(radius=10)
                            ),
                            on_click=lambda _: on_click_agregar()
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