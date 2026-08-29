import flet as ft
import json
from controllers.UsuarioCtrl import UsuarioCtrl
from controllers.ProductoCtrl import ProductoCtrl
from controllers.PedidoCtrl import PedidoCtrl
from views.components.layout import Layout
from views.components.pedido import Pedido

def dashboard(page: ft.Page):
    rol = page.session.store.get("rol")
    pedidos = PedidoCtrl().get_pedido() if rol == "admin" else None
    productos = ProductoCtrl().get_productos(
        ["id", "imagen", "precio"],
        list(set([producto for pedido in pedidos for producto in json.loads(pedido["pedido"]).keys()])) # type: ignore
    ) if rol == "admin" else ProductoCtrl().get_productos()
    
    pedidos_listos = ft.Column(
        [
            ft.Text("Listos", size=20, weight=ft.FontWeight.W_600, margin=ft.Margin(5)),
            ft.Column(
                [
                    Pedido(
                        pedido["id"],
                        pedido["fecha"],
                        pedido["estado"],
                        [
                            (next(p["imagen"] for p in productos if p["id"] == int(id_producto)), cantidad) # type: ignore
                            for id_producto, cantidad in json.loads(pedido["pedido"]).items()
                        ],
                        sum(
                            [
                                next(p["precio"] for p in productos if p["id"] == int(id_producto)) * cantidad # type: ignore
                                for id_producto, cantidad in json.loads(pedido["pedido"]).items()
                            ]
                        ),
                        page.session.store.get("rol"), # type: ignore
                        lambda e: pedido_cancelar(e),
                        lambda e: pedido_aceptar(e)
                    ) for pedido in pedidos if pedido["estado"] == "Terminado" # type: ignore
                ]
            )
        ]
    )
    
    pedidos_activos = ft.Column(
        [
            ft.Text("Activos", size=20, weight=ft.FontWeight.W_600, margin=ft.Margin(5)),
            ft.Column(
                [
                    Pedido(
                        pedido["id"],
                        pedido["fecha"],
                        pedido["estado"],
                        [
                            (next(p["imagen"] for p in productos if p["id"] == int(id_producto)), cantidad) # type: ignore
                            for id_producto, cantidad in json.loads(pedido["pedido"]).items()
                        ],
                        sum(
                            [
                                next(p["precio"] for p in productos if p["id"] == int(id_producto)) * cantidad # type: ignore
                                for id_producto, cantidad in json.loads(pedido["pedido"]).items()
                            ]
                        ),
                        page.session.store.get("rol"), # type: ignore
                        lambda e: pedido_cancelar(e),
                        lambda e: pedido_aceptar(e)
                    ) for pedido in pedidos if pedido["estado"] == "Preparando" # type: ignore
                ]
            )
        ]
    )
    
    pedidos_pendientes = ft.Column(
        [
            ft.Text("Pendientes", size=20, weight=ft.FontWeight.W_600, margin=ft.Margin(5)),
            ft.Column(
                [
                    Pedido(
                        pedido["id"],
                        pedido["fecha"],
                        pedido["estado"],
                        [
                            (next(p["imagen"] for p in productos if p["id"] == int(id_producto)), cantidad) # type: ignore
                            for id_producto, cantidad in json.loads(pedido["pedido"]).items()
                        ],
                        sum(
                            [
                                next(p["precio"] for p in productos if p["id"] == int(id_producto)) * cantidad # type: ignore
                                for id_producto, cantidad in json.loads(pedido["pedido"]).items()
                            ]
                        ),
                        page.session.store.get("rol"), # type: ignore
                        lambda e: pedido_cancelar(e),
                        lambda e: pedido_aceptar(e)
                    ) for pedido in pedidos if pedido["estado"] == "En espera" # type: ignore
                ]
            )
        ]
    )
    
    sinPedidos_txt = ft.Text(
        "No tienes pedidos ahora mismo",
        size=15,
        weight=ft.FontWeight.W_600,
        align=ft.Alignment.CENTER,
        margin=ft.Margin(top=50, bottom=50),
        visible=False
    )
    
    dashboardAdmin = [
        pedidos_listos,
        pedidos_activos,
        pedidos_pendientes
    ]
    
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
    
    btn_continuar = ft.FilledButton(
        ft.Text("Continuar", size=20, color=ft.Colors.WHITE, weight=ft.FontWeight.W_600),
        bgcolor="#a7201f",
        width=300,
        style=ft.ButtonStyle(
            padding=15,
            shape=ft.RoundedRectangleBorder(radius=10)
        ),
        align=ft.Alignment.BOTTOM_CENTER,
        expand=True,
        on_click=lambda _: page.go("/confirmar_pedido")
    )
    
    carrito = page.session.store.get("carrito") or {}
    def carrito_update():
        if len(carrito) < 1:
            btn_continuar.disabled = True
            btn_continuar.bgcolor = "#cf7878"
        else:
            btn_continuar.disabled = False
            btn_continuar.bgcolor = "#a7201f"
    
    page.overlay.append(sheet_agregado)
    def agregar_al_carrito(id: int):
        carrito[id] = carrito.get(id, 0) + 1
        page.session.store.set("carrito", carrito)
        carrito_update()
        
        sheet_agregado.open = True
        page.update()
    
    def pedido_cancelar(e):
        PedidoCtrl().cambiarEstado_pedido(e.control.data[0], "Cancelado") # type: ignore
        pedidos_update()
    
    def pedido_aceptar(e):
        estado_sig = {
            "En espera": "Preparando",
            "Preparando": "Terminado",
            "Terminado": "Entregado"
        }
        
        PedidoCtrl().cambiarEstado_pedido(e.control.data[0], estado_sig[e.control.data[1]]) # type: ignore
        pedidos_update()
    
    def pedidos_update():
        pedidos = PedidoCtrl().get_pedido()
        productos = ProductoCtrl().get_productos(
            ["id", "imagen", "precio"],
            list(set([producto for pedido in pedidos for producto in json.loads(pedido["pedido"]).keys()])) # type: ignore
        )
        
        pedidos_listos.controls[1].controls = [ # type: ignore
            Pedido(
                pedido["id"],
                pedido["fecha"],
                pedido["estado"],
                [
                    (next(p["imagen"] for p in productos if p["id"] == int(id_producto)), cantidad) # type: ignore
                    for id_producto, cantidad in json.loads(pedido["pedido"]).items()
                ],
                sum(
                    [
                        next(p["precio"] for p in productos if p["id"] == int(id_producto)) * cantidad # type: ignore
                        for id_producto, cantidad in json.loads(pedido["pedido"]).items()
                    ]
                ),
                page.session.store.get("rol"), # type: ignore
                lambda e: pedido_cancelar(e),
                lambda e: pedido_aceptar(e)
            ) for pedido in pedidos if pedido["estado"] == "Terminado" # type: ignore
        ]
        
        pedidos_activos.controls[1].controls = [ # type: ignore
            Pedido(
                pedido["id"],
                pedido["fecha"],
                pedido["estado"],
                [
                    (next(p["imagen"] for p in productos if p["id"] == int(id_producto)), cantidad) # type: ignore
                    for id_producto, cantidad in json.loads(pedido["pedido"]).items()
                ],
                sum(
                    [
                        next(p["precio"] for p in productos if p["id"] == int(id_producto)) * cantidad # type: ignore
                        for id_producto, cantidad in json.loads(pedido["pedido"]).items()
                    ]
                ),
                page.session.store.get("rol"), # type: ignore
                lambda e: pedido_cancelar(e),
                lambda e: pedido_aceptar(e)
            ) for pedido in pedidos if pedido["estado"] == "Preparando" # type: ignore
        ]
        
        pedidos_pendientes.controls[1].controls = [ # type: ignore
            Pedido(
                pedido["id"],
                pedido["fecha"],
                pedido["estado"],
                [
                    (next(p["imagen"] for p in productos if p["id"] == int(id_producto)), cantidad) # type: ignore
                    for id_producto, cantidad in json.loads(pedido["pedido"]).items()
                ],
                sum(
                    [
                        next(p["precio"] for p in productos if p["id"] == int(id_producto)) * cantidad # type: ignore
                        for id_producto, cantidad in json.loads(pedido["pedido"]).items()
                    ]
                ),
                page.session.store.get("rol"), # type: ignore
                lambda e: pedido_cancelar(e),
                lambda e: pedido_aceptar(e)
            ) for pedido in pedidos if pedido["estado"] == "En espera" # type: ignore
        ]
        
        if not pedidos_listos.controls[1].controls: # type: ignore
            pedidos_listos.visible = False
        
        if not pedidos_activos.controls[1].controls: # type: ignore
            pedidos_activos.visible = False
        
        if not pedidos_pendientes.controls[1].controls: # type: ignore
            pedidos_pendientes.visible = False
        
        if not (pedidos_listos.controls[1].controls or pedidos_activos.controls[1].controls or pedidos_pendientes.controls[1].controls): # type: ignore
            nonlocal dashboardAdmin
            dashboardAdmin = [sinPedidos_txt]
    
    if rol == "cliente": carrito_update()
    elif rol == "admin":
        btn_continuar.visible = False
        pedidos_update()
    
    return ft.View(
        route="/dashboard",
        controls=[
            ft.Stack(
                [
                    ft.Stack(
                        [
                            ft.Column(
                                [
                                    ft.Container(height=40),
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
                                ] if rol == "cliente" else
                                dashboardAdmin,
                                scroll=ft.ScrollMode.AUTO,
                                expand=True
                            ),
                            btn_continuar
                        ]
                    ),
                    ft.AppBar(
                        title=ft.Text("Cafetería", size=20, color=ft.Colors.WHITE, weight=ft.FontWeight.W_600),
                        actions=[
                            ft.PopupMenuButton(
                                icon=ft.Icon(ft.Icons.MENU, color=ft.Colors.WHITE),
                                tooltip="Menu",
                                items=[
                                    ft.PopupMenuItem(
                                        "Ver mis pedidos" if rol == "cliente" else "Historial de pedidos",
                                        ft.Image(
                                            "assets/icons/orders.svg",
                                            color=ft.Colors.ON_SURFACE,
                                            width=20
                                        ),
                                        on_click=lambda _: page.go("/mis_pedidos") if rol == "cliente" else page.go("/historial_pedidos")
                                    ),
                                    ft.PopupMenuItem("Perfil", ft.Icons.PERSON, on_click=lambda _: page.go("/perfil")),
                                ],
                                margin=ft.Margin(right=10)
                            )
                        ],
                        bgcolor="#a7201f",
                        shape=ft.RoundedRectangleBorder(radius=ft.BorderRadius(10, 10, 10, 10))
                    )
                ]
            )
        ],
        margin=ft.Margin(2),
        padding=ft.Padding.all(5),
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True
    )