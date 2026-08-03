import flet as ft
from controllers.ProductoCtrl import ProductoCtrl

def confirmar_pedido(page: ft.Page):
    carrito = page.session.store.get("carrito") or {}
    def restar_producto(id: int):
        carrito[id] -= 1
        if carrito[id] < 1:
            del carrito[id]
        page.session.store.set("carrito", carrito)
        
        if carrito:
            page.go("/confirmar_pedido")
        else: page.go("/dashboard")
        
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
                                leading=ft.Image(f"assets/images/{p['imagen']}", border_radius=ft.BorderRadius.all(10)),
                                title=ft.Text(f"{p['nombre']} x{carrito[p['id']]}", weight=ft.FontWeight.W_600),
                                subtitle=ft.Text(f"${p['precio']:.2f}"),
                                trailing=ft.IconButton(
                                    ft.Icons.REMOVE,
                                    ft.Colors.ERROR,
                                    data=p["id"],
                                    on_click=lambda e: restar_producto(e.control.data)
                                )
                            ) for p in productos # type: ignore
                        ],
                        scroll=ft.ScrollMode.AUTO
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
                ],
                expand=True
            )
        ],
        margin=ft.Margin(3),
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=0
    )