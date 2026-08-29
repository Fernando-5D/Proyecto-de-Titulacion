import flet as ft
from datetime import datetime
from typing import Literal
from decimal import Decimal

class Pedido(ft.Card):
    estado_admin = {
        "En espera": "Preparar",
        "Preparando": "Listo",
        "Terminado": "Completar"
    }
    
    def __init__(self, id: int, fecha: datetime, estado: Literal["Cancelado", "En espera", "Preparando", "Terminado", "Entregado"], pedido: list[tuple[str, int]], precio_total: Decimal, rol: Literal["cliente", "admin"] = "cliente", onClick_cancelar: ft.ControlEventHandler[ft.IconButton] | None = None, onClick_aceptar: ft.ControlEventHandler[ft.FilledButton] | None = None):
        meses = [
            "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
            "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"
        ]
        
        estado_color = {
            "Cancelado": ft.Colors.RED_400,
            "En espera": ft.Colors.BLACK_87,
            "Preparando": ft.Colors.AMBER_400,
            "Terminado": ft.Colors.LIGHT_GREEN_400,
            "Entregado": ft.Colors.LIGHT_BLUE_300
        }
        
        status = ft.Container(
            shape=ft.BoxShape.CIRCLE,
            width=15,
            height=15,
            bgcolor=estado_color[estado],
            tooltip=ft.Tooltip(
                estado,
                bgcolor=ft.Colors.WHITE,
                text_style=ft.TextStyle(size=15, color=estado_color[estado], weight=ft.FontWeight.W_600),
                trigger_mode=ft.TooltipTriggerMode.TAP # type: ignore
            )
        )
        
        status_btn = ft.Row(
            [
                ft.IconButton(
                    ft.Icons.REMOVE,
                    ft.Colors.WHITE,
                    bgcolor=ft.Colors.RED_400,
                    on_click=onClick_cancelar # type: ignore
                ),
                ft.FilledButton(
                    ft.Text(self.estado_admin[estado]),
                    bgcolor=ft.Colors.LIGHT_GREEN_400,
                    data=[id, estado],
                    on_click=onClick_aceptar # type: ignore
                )
            ]
        )
        
        super().__init__(
            ft.Container(
                ft.Column(
                    [
                        ft.Row(
                            [
                                ft.Row(
                                    [
                                        ft.Text(f"#{id}", size=20, weight=ft.FontWeight.W_600),
                                        ft.Text(("Hoy" if fecha.date() == datetime.today().date() else f"{fecha.day}/{meses[fecha.month - 1]}") + fecha.strftime(", %I:%M %p"), size=15, color=ft.Colors.GREY)
                                    ],
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                                ),
                                status if rol == "cliente" else status_btn
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                        ),
                        ft.GridView(
                            [
                                ft.Stack(
                                    [
                                        ft.Image(f"assets/images/{producto[0]}"),
                                        ft.Text(f"x{producto[1]}", size=15, weight=ft.FontWeight.W_700, align=ft.Alignment.BOTTOM_RIGHT)
                                    ]
                                ) for producto in pedido
                            ],
                            runs_count=4,
                            expand=True
                        ),
                        ft.Row(
                            [
                                ft.Text("Monto Total: ", size=15, weight=ft.FontWeight.W_600),
                                ft.Text(f"${precio_total}", size=20, weight=ft.FontWeight.W_600)
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            expand=True
                        )
                    ],
                    spacing=12
                ),
                padding=10
            )
        )