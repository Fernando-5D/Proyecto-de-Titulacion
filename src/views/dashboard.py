import flet as ft
from controllers.PedidoCtrl import PedidoCtrl
from controllers.ProductoCtrl import ProductoCtrl
from views.components.layout import Layout
from views.components.producto_sheet import Producto_Sheet

def dashboard(page: ft.Page):
    pedidos = PedidoCtrl().get_pedidos(page.session.store.get("user"), ["en espera", "preparando", "listo para recoger"])
    productos = ProductoCtrl().get_productos()
    carrito = page.session.store.get("carrito") or {}
    
    alert_sheet = ft.BottomSheet(
        ft.Text(
            "Solo puedes tener 10 unidades por carrito a la vez",
            size=15,
            text_align=ft.TextAlign.CENTER,
            margin=ft.Margin(bottom=25, top=15)
        ),
        bgcolor=ft.Colors.SURFACE,
        shape=ft.RoundedRectangleBorder(radius=ft.BorderRadius(20, 20, 0, 0))
    )
    
    carrito_btn = ft.FilledButton(
        ft.Text("Ver carrito", size=20, color=ft.Colors.WHITE, weight=ft.FontWeight.W_600),
        bgcolor="#a7201f",
        width=300,
        style=ft.ButtonStyle(padding=15, shape=ft.RoundedRectangleBorder(radius=10)),
        align=ft.Alignment.BOTTOM_CENTER,
        expand=True,
        on_click=lambda _: page.go("/ver_carrito")
    )
    
    def carrito_update():
        if len(carrito) < 1:
            carrito_btn.disabled = True
            carrito_btn.bgcolor = "#d98f8f"
        else:
            carrito_btn.disabled = False
            carrito_btn.bgcolor = "#a7201f"
            carrito_btn.content.value = f"Ver carrito ({sum(carrito.values())})"
    
    def sumar_producto(e):
        return
        
    def restar_producto(e):
        return
        
    def agregar_al_carrito(id: int):
        carrito[id] = carrito.get(id, 0) + 1
        page.session.store.set("carrito", carrito)
        carrito_update()
        page.update()
    
    def abrir_producto(id: int):
        page.overlay.clear()
        
        if len(carrito) < 10:
            producto_sheet = Producto_Sheet(
                productos[id]["imagen"],
                productos[id]["nombre"],
                productos[id]["precio"],
                lambda _: agregar_al_carrito(id),
                productos[id]["descripcion"]
            )
                    
            page.overlay.append(producto_sheet)
            producto_sheet.open = True
        else:
            page.overlay.append(alert_sheet)
            alert_sheet.open = True
        
        page.update()
    
    carrito_update()        
    
    return ft.View(
        route="/dashboard",
        controls=[
            ft.AppBar(
                title=ft.Text("Sabrosos", size=20, color=ft.Colors.WHITE, weight=ft.FontWeight.W_600),
                actions=[
                    ft.IconButton(
                        ft.Icon(ft.Icons.ACCOUNT_CIRCLE, color=ft.Colors.WHITE),
                        margin=ft.Margin(right=10),
                        on_click=lambda _: page.go("/perfil")
                    )
                ],
                bgcolor="#a7201f",
                shape=ft.RoundedRectangleBorder(radius=ft.BorderRadius(10, 10, 10, 10))
            ),
            ft.Stack(
                [
                    ft.Column(
                        [
                            ft.Card(
                                ft.Tabs(
                                    ft.Column(
                                        [
                                            ft.TabBar(
                                                [
                                                    ft.Tab(
                                                        ft.Container(
                                                            bgcolor=ft.Colors.GREEN,
                                                            shape=ft.RoundedRectangleBorder(radius=10),
                                                            height=40,
                                                            expand=True
                                                        ),
                                                        expand=True
                                                    ) for _ in pedidos
                                                ]
                                            ),
                                            ft.TabBarView(
                                                [
                                                    ft.TabBarView(
                                                        ft.Column(
                                                            [
                                                                ft.Row(
                                                                    [
                                                                        ft.Text(pedido['estado']),
                                                                        ft.Text(f"#{pedido['id']}")
                                                                    ]
                                                                ),
                                                                ft.Row(
                                                                    [
                                                                        ft.Stack(
                                                                            [
                                                                                ft.Image(productos[producto.key]["imagen"], width=25),
                                                                                ft.Text(f"x{producto.value}")
                                                                            ],
                                                                            alignment=ft.Alignment.BOTTOM_RIGHT
                                                                        ) for producto in pedido["pedido"]                                                                    ],
                                                                    scroll=ft.ScrollMode.AUTO
                                                                )
                                                            ]
                                                        ) for pedido in pedidos
                                                    )
                                                ]
                                            )
                                        ]
                                    )
                                ),
                                visible=bool(pedidos)
                            ),
                            Layout(
                                "Burritos",
                                [p for p in productos if p["categoria"] == "burritos"], # type: ignore
                                lambda e: agregar_al_carrito(e.control.data),
                                "row"
                            ),
                            Layout(
                                "Hamburguesas",
                                [p for p in productos if p["categoria"] == "hamburguesas"], # type: ignore
                                lambda e: agregar_al_carrito(e.control.data),
                                "row"
                            ),
                            Layout(
                                "Snacks",
                                [p for p in productos if p["categoria"] == "snacks"], # type: ignore
                                lambda e: agregar_al_carrito(e.control.data),
                                "grid"
                            ),
                            Layout(
                                "Bebidas",
                                [p for p in productos if p["categoria"] == "bebidas"], # type: ignore
                                lambda e: agregar_al_carrito(e.control.data),
                                "grid"
                            )
                        ],
                        margin=ft.Margin(bottom=50),
                        scroll=ft.ScrollMode.AUTO,
                        expand=True
                    ),
                    carrito_btn
                ],
                expand=True
            )
        ],
        margin=ft.Margin(2),
        padding=ft.Padding.all(5),
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True
    )