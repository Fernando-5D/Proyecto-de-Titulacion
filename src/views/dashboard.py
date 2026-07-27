import flet as ft
from controllers.ProductoCtrl import ProductoCtrl
from views.components.layout import Layout

def dashboard(page: ft.Page):
    sheet_agregado = ft.BottomSheet(
        ft.Container(
            ft.Column(
                [
                    ft.Text(
                        "Agregado al carrito!",
                        size=20,
                        color=ft.Colors.LIGHT_GREEN,
                        weight=ft.FontWeight.W_500,
                        text_align=ft.TextAlign.CENTER
                    )
                ],
                spacing=20,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                tight=True
            ), 
            width=300,
            padding=15
        ),
        shape=ft.RoundedRectangleBorder(radius=ft.BorderRadius(15, 15, 0, 0))
    )
    
    page.overlay.append(sheet_agregado)
    def agregar_al_carrito(id):
        carrito = page.session.store.get("carrito")
        carrito.append(id) # type: ignore
        page.session.store.set("carrito", carrito)
        
        sheet_agregado.open = True
        page.update()
    
    page.session.store.set("carrito", [])
    productos = ProductoCtrl().get_productos()
    
    return ft.View(
        route="/dashboard",
        controls=[
            ft.Stack(
                [
                    ft.Column(
                        [
                            ft.Container(height=50),
                            Layout(
                                "Burritos",
                                [p for p in productos if p["categoria"] == "Burritos"], # type: ignore
                                lambda e: agregar_al_carrito(e.control.data),
                                "row"
                            ),
                            Layout(
                                "Hamburguesas",
                                [p for p in productos if p["categoria"] == "Hamburguesas"], # type: ignore
                                lambda e: agregar_al_carrito(e.control.data),
                                "row"
                            ),
                            Layout(
                                "Snacks",
                                [p for p in productos if p["categoria"] == "Snacks"], # type: ignore
                                lambda e: agregar_al_carrito(e.control.data),
                                "grid"
                            ),
                            Layout(
                                "Bebidas",
                                [p for p in productos if p["categoria"] == "Bebidas"], # type: ignore
                                lambda e: agregar_al_carrito(e.control.data),
                                "grid"
                            ),
                            ft.Container(height=50)
                        ],
                        scroll=ft.ScrollMode.AUTO,
                        expand=True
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
                                ft.Text("Continuar", size=20, color=ft.Colors.WHITE, weight=ft.FontWeight.W_600),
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
        margin=ft.Margin(2),
        padding=ft.Padding.all(5),
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True
    )