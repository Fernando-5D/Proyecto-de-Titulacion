import flet as ft
from controllers.PedidoCtrl import PedidoCtrl
from controllers.ProductoCtrl import ProductoCtrl
from views.components.layout import Layout

def dashboard(page: ft.Page):
    pedidos = PedidoCtrl().get_pedidos(page.session.store.get("user"))
    productos = ProductoCtrl().get_productos()
    
    btn_carrito = ft.FilledButton(
        ft.Text("Ver carrito", size=20, color=ft.Colors.WHITE, weight=ft.FontWeight.W_600),
        bgcolor="#a7201f",
        width=300,
        style=ft.ButtonStyle(
            padding=15,
            shape=ft.RoundedRectangleBorder(radius=10)
        ),
        align=ft.Alignment.BOTTOM_CENTER,
        expand=True,
        on_click=lambda _: page.go("/ver_carrito")
    )
    
    sheet_agregado = ft.BottomSheet(
        ft.Container(
            ft.Column(
                [
                    ft.Text(
                        "Agregado al carrito!",
                        size=20,
                        weight=ft.FontWeight.W_500,
                        text_align=ft.TextAlign.CENTER
                    ),
                    ft.Text(
                        "Toca fuera de este mensaje para descartarlo",
                        size=13,
                        color=ft.Colors.GREY_400,
                        text_align=ft.TextAlign.CENTER
                    )
                ],
                spacing=5,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                margin=ft.Margin(top=5, bottom=5),
                tight=True
            ), 
            width=300,
            padding=15
        ),
        shape=ft.RoundedRectangleBorder(radius=ft.BorderRadius(15, 15, 0, 0))
    )
    
    carrito = page.session.store.get("carrito") or {}
    def carrito_update():
        if len(carrito) < 1:
            btn_carrito.disabled = True
            btn_carrito.bgcolor = "#d98f8f"
        else:
            btn_carrito.disabled = False
            btn_carrito.bgcolor = "#a7201f"
            btn_carrito.content.value = f"Ver carrito ({sum(carrito.values())})"
    
    page.overlay.append(sheet_agregado)
    def agregar_al_carrito(id: int):
        if carrito.get(id, 0) <= 9: 
            carrito[id] = carrito.get(id, 0) + 1
            page.session.store.set("carrito", carrito)
            carrito_update()
        else: sheet_agregado.content.content.controls[0].value = "No puedes agregar más de 10 productos"
        
        sheet_agregado.open = True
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
                                            ft.TabBar(),
                                            ft.TabBarView()
                                        ]
                                    )
                                ),
                                visible=bool(pedidos)
                            ),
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
                            )
                        ],
                        margin=ft.Margin(bottom=50),
                        scroll=ft.ScrollMode.AUTO,
                        expand=True
                    ),
                    btn_carrito
                ],
                expand=True
            )
        ],
        margin=ft.Margin(2),
        padding=ft.Padding.all(5),
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True
    )