import flet as ft
from controllers.ProductoCtrl import ProductoCtrl
from views.components.layout import Layout

def dashboard(page: ft.Page):
    page.session.store.set("carrito", [])
    productos = ProductoCtrl().get_productos()
    
    return ft.View(
        route="/dashboard",
        controls=[
            ft.Stack(
                [
                    ft.Column(
                        [
                            ft.Container(height=75),
                            Layout(
                                "Burritos",
                                [p for p in productos if p["categoria"] == "Burritos"], # type: ignore
                                "row"
                            ),
                            Layout(
                                "Hamburguesas",
                                [p for p in productos if p["categoria"] == "Hamburguesas"], # type: ignore
                                "row"
                            ),
                            Layout(
                                "Snacks",
                                [p for p in productos if p["categoria"] == "Snacks"], # type: ignore
                                "grid"
                            ),
                            Layout(
                                "Bebidas",
                                [p for p in productos if p["categoria"] == "Bebidas"], # type: ignore
                                "grid"
                            ),
                            ft.Container(height=50)
                        ],
                        width=275,
                        scroll=ft.ScrollMode.AUTO
                    ),
                    ft.Column(
                        [
                            ft.AppBar(
                                title=ft.Text("Cafetería", size=20, color=ft.Colors.WHITE, weight=ft.FontWeight.W_600),
                                actions=[
                                    ft.IconButton(
                                        ft.Icons.PERSON,
                                        ft.Colors.WHITE,
                                        25,
                                        margin=ft.Margin(right=10),
                                        on_click=lambda _: page.go("/perfil")
                                    )
                                ],
                                bgcolor="#a7201f",
                                shape=ft.RoundedRectangleBorder(radius=ft.BorderRadius(10, 10, 10, 10))
                            ),
                            ft.TextButton(
                                ft.Text("Ordenar", size=20, color=ft.Colors.WHITE, weight=ft.FontWeight.W_600),
                                width=300,
                                style=ft.ButtonStyle(
                                    bgcolor="#a7201f",
                                    padding=15,
                                    shape=ft.RoundedRectangleBorder(radius=10)
                                ),
                                align=ft.Alignment.BOTTOM_CENTER,
                                expand=True
                            )
                        ],
                        expand=True
                    )
                ],
                expand=True
            )
        ],
        margin=ft.Margin(3),
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True
    )