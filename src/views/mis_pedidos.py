import flet as ft
import json
from datetime import datetime
from controllers.PedidoCtrl import PedidoCtrl
from controllers.ProductoCtrl import ProductoCtrl
from views.components.pedido import Pedido

def mis_pedidos(page: ft.Page):
    pedidos = PedidoCtrl().get_pedido(page.session.store.get("user")) # type: ignore
    productos = ProductoCtrl().get_productos(
        ["id", "imagen", "precio"],
        list(set([producto for pedido in pedidos for producto in json.loads(pedido["pedido"]).keys()])) # type: ignore
    )
    
    pedidos_actuales = [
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
            )
        ) for pedido in pedidos if pedido["estado"] not in ["Cancelado","Entregado"] # type: ignore
    ]
    
    pedidos_historial = ft.Column(
        [
            ft.Text("Historial de Pedidos", size=20, weight=ft.FontWeight.W_600, margin=ft.Margin(5)),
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
                        )
                    ) for pedido in pedidos if pedido["estado"] in ["Cancelado","Entregado"] # type: ignore
                ]
            )
        ]
    )
    
    if not pedidos_historial.controls[1].controls: # type: ignore
        pedidos_historial.visible = False
    
    return ft.View(
        route="/mis_pedidos",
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
                        "Mis Pedidos",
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
                    ft.Column(
                        pedidos_actuales if pedidos_actuales else # type: ignore
                        [
                            ft.Text(
                                "No tienes pedidos ahora mismo",
                                size=15,
                                weight=ft.FontWeight.W_600,
                                align=ft.Alignment.CENTER,
                                margin=ft.Margin(top=50, bottom=50)
                            )
                        ],
                        align=ft.Alignment.CENTER
                    ),
                    pedidos_historial
                ],
                expand=True,
                scroll=ft.ScrollMode.AUTO
            )
        ],
        margin=ft.Margin(3),
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=0
    )