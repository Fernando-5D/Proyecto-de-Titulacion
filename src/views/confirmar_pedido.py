import flet as ft
from controllers.ProductoCtrl import ProductoCtrl

def main(page: ft.Page):
    carrito = page.session.store.get("carrito") or {}
    productos = ProductoCtrl().get_productos(list(carrito.keys()))
    
    return ft.View(
        route="/confirmar_pedido",
        controls=[
            ft.Row(
                [
                    ft.IconButton(
                        ft.Icons.ARROW_BACK,
                        align=ft.Alignment.CENTER_LEFT,
                        margin=ft.Margin(top=2),
                        on_click=lambda _: page.go("/dashboard")
                    ),
                    ft.Text(
                        "Confirmar pedido",
                        size=20,
                        weight=ft.FontWeight.W_600,
                        align=ft.Alignment.CENTER,
                        expand=True,
                        margin=ft.Margin(right=50)
                    )
                ],
                margin=ft.Margin(bottom=5)
            ),
            ft.Divider(),
            ft.Stack(
                [
                    ft.Column(
                        [
                            ft.ListTile(
                                leading=ft.Image(f"assets/images/{p['imagen']}"),
                                title=ft.Text(f"{p['nombre']} x{carrito[p['id']]}"),
                                subtitle=ft.Text(f"${p['precio']:.2f}"),
                                trailing=ft.IconButton(ft.Icons.REMOVE)
                            ) for p in productos # type: ignore
                        ]
                    ),
                    ft.FilledButton(
                        ft.Text("Ordenar", size=20, color=ft.Colors.WHITE, weight=ft.FontWeight.W_600),
                        bgcolor="#a7201f",
                        width=300,
                        style=ft.ButtonStyle(
                            padding=15,
                            shape=ft.RoundedRectangleBorder(radius=10)
                        ),
                        align=ft.Alignment.BOTTOM_CENTER,
                        expand=True
                    )
                ]
            )
        ],
        margin=ft.Margin(3),
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        vertical_alignment=ft.MainAxisAlignment.CENTER,
        spacing=0
    )