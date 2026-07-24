import flet as ft
from controllers.ProductoCtrl import ProductoCtrl
from views.components.display import Display

def dashboard(page: ft.Page):
    productos = ProductoCtrl().get_productos()
    
    return ft.View(
        route="/dashboard",
        controls=[
            ft.Stack(
                [
                    ft.Column(
                        [
                            Display(
                                "Categoría 1",
                                [p for p in productos if p["categoria"] == "Categoria"], # type: ignore
                                "row"
                            ),
                            Display(
                                "Categoría 2",
                                [p for p in productos if p["categoria"] == "Categoria"], # type: ignore
                                "grid"
                            ),
                            Display(
                                "Categoría 3",
                                [p for p in productos if p["categoria"] == "Categoria"], # type: ignore
                                "grid-sm"
                            )
                        ]
                    ),
                    ft.Column(
                        [
                            ft.AppBar(
                                ft.Icon(ft.Icons.LOCAL_CAFE, size=30, color="#a7201f"),
                                title=ft.Text("Cafetería", size=20, color="#a7201f"),
                                actions=[
                                    ft.IconButton(
                                        ft.Icons.PERSON,
                                        icon_color="#a7201f",
                                        on_click=lambda _: page.go("/perfil")
                                    )
                                ],
                                shape=ft.RoundedRectangleBorder(radius=ft.BorderRadius(15, 15, 15, 15)),
                                bgcolor=ft.Colors.SURFACE_CONTAINER_LOW,
                                expand=True
                            ),
                            ft.TextButton(
                                ft.Text("Cobrar", size=16, weight=ft.FontWeight.W_600, color=ft.Colors.ON_SURFACE),
                                width=300,
                                style=ft.ButtonStyle(
                                    bgcolor="#a7201f",
                                    padding=15,
                                    shape=ft.RoundedRectangleBorder(radius=10)
                                ),
                                margin=ft.Margin(top=5)
                            )
                        ],
                        expand=True
                    )
                ]
            )
        ],
        margin=ft.Margin(3),
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=0
    )