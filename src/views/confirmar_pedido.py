import flet as ft
from controllers.ProductoCtrl import ProductoCtrl
from controllers.PedidoCtrl import PedidoCtrl
from views.components.producto_lista import Producto

def confirmar_pedido(page: ft.Page):
    lista_productos = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True)
    precio_total = ft.Text(size=20, weight=ft.FontWeight.W_600)
    
    alert_sheet = ft.BottomSheet(
        ft.Text(size=15, color=ft.Colors.ON_ERROR, text_align=ft.TextAlign.CENTER, margin=ft.Margin(bottom=25, top=15)),
        bgcolor=ft.Colors.SURFACE,
        shape=ft.RoundedRectangleBorder(radius=ft.BorderRadius(20, 20, 0, 0))
    )
    
    carrito = page.session.store.get("carrito") or {}
    def actualizar_productos():
        carrito = page.session.store.get("carrito") or {}
        productos = ProductoCtrl().get_productos(list(carrito.keys()))
        
        lista_productos.controls = [
            Producto(
                id=p["id"],
                imagen=p["imagen"],
                nombre=p["nombre"],
                cantidad=carrito[p["id"]],
                precio=p["precio"] * carrito[p["id"]],
                onClick=lambda e: restar_producto(e.control.data)
            ) for p in productos # type: ignore
        ]
        
        precio_total.value = f"${sum([p["precio"] * carrito[p["id"]] for p in ProductoCtrl().get_productos(list(carrito.keys()))])}" # type: ignore
        
        page.update()
    
    def restar_producto(id: int):
        carrito[id] -= 1
        if carrito[id] < 1: del carrito[id]
        
        page.session.store.set("carrito", carrito)
        
        if not carrito: page.go("/dashboard")
        else: actualizar_productos()
    
    page.overlay.append(alert_sheet)
    def ordenar():
        alert_sheet.open = False
        is_valid, mensaje = PedidoCtrl().crear_pedido(page.session.store.get("user"), carrito) # type: ignore
        
        alert_sheet.content.value = mensaje # type: ignore
        if not is_valid: alert_sheet.open = True
        else:
            page.session.store.set("carrito", {})
            page.go("/dashboard")
    
    actualizar_productos()
    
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
            ft.Column(
                [
                    lista_productos,
                    ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Text("Total a pagar: ", size=20, weight=ft.FontWeight.W_600),
                                    precio_total
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                expand=True
                            ),
                            ft.FilledButton(
                                ft.Text("Ordenar", size=20, color=ft.Colors.WHITE, weight=ft.FontWeight.W_600),
                                bgcolor="#a7201f",
                                width=300,
                                style=ft.ButtonStyle(
                                    padding=15,
                                    shape=ft.RoundedRectangleBorder(radius=10)
                                ),
                                expand=True,
                                on_click=lambda _: ordenar()
                            )
                        ],
                        align=ft.Alignment.BOTTOM_CENTER
                    )
                ],
                expand=True
            )
        ],
        margin=ft.Margin(3),
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=0
    )