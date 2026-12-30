import flet as ft
from controllers.ProductoCtrl import ProductoCtrl
from controllers.PedidoCtrl import PedidoCtrl
from views.components.producto_lista import Producto_Lista

def ver_carrito(page: ft.Page):
    carrito = page.session.store.get("carrito") or {}
    
    lista_productos = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True)
    precio_total = ft.Text(size=20, weight=ft.FontWeight.W_600)
    
    alert_sheet = ft.BottomSheet(
        ft.Text(
            "Solo puedes tener 3 pedidos activos a la vez",
            size=15,
            text_align=ft.TextAlign.CENTER,
            margin=ft.Margin(bottom=25, top=15)
        ),
        bgcolor=ft.Colors.SURFACE,
        shape=ft.RoundedRectangleBorder(radius=ft.BorderRadius(20, 20, 0, 0))
    )
    
    def actualizar_productos():
        carrito = page.session.store.get("carrito") or {}
        productos = ProductoCtrl().get_productos(id = list(carrito.keys()))
        
        lista_productos.controls = [
            Producto_Lista(
                p["id"],
                p["imagen"],
                p["nombre"],
                carrito[p["id"]],
                p["precio"] * carrito[p["id"]],
                lambda e: restar_producto(e.control.data)
            ) for p in productos
        ]
        
        precio_total.value = f"${sum([p["precio"] * carrito[p["id"]] for p in productos])}"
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
        
        pedidos = PedidoCtrl().get_pedidos(page.session.store.get("user"), ["en espera", "preparando", "listo para recoger"])
        if len(pedidos) > 2:
            alert_sheet.open = True
            page.update()
        else:
            is_valid, mensaje = PedidoCtrl().crear_pedido(page.session.store.get("user"), carrito)
            
            if is_valid:
                page.session.store.set("carrito", {})
                page.go("/dashboard")
            else: print(f"Error: {mensaje}")
    
    actualizar_productos()
    
    return ft.View(
        route="/ver_carrito",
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
                        "Mi carrito",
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