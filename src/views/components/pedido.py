import flet as ft
from datetime import datetime
from typing import Literal
from decimal import Decimal

class Pedido(ft.Card):
    def __init__(self, id: int, fecha: datetime, estado: Literal["En espera", "Preparando", "Terminado", "Entregado"], pedido: list[tuple[str, int]], precio_total: Decimal):
        meses = [
            "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
            "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"
        ]
        
        estado_color = {
            "En espera": None,
            "Preparando": ft.Colors.AMBER,
            "Terminado": ft.Colors.LIGHT_GREEN,
            "Entregado": ft.Colors.LIGHT_BLUE
        }
        
        super().__init__(
            ft.Container(
                ft.Column(
                    [
                        ft.Row(
                            [
                                ft.Row(
                                    [
                                        ft.Text(f"#{id}", size=20, weight=ft.FontWeight.W_600),
                                        ft.Text("Hoy" if fecha.date() == datetime.today().date() else f'{fecha.day} de {meses[fecha.month - 1]}' + fecha.strftime(', %H:%M'), size=10, color=ft.Colors.GREY)
                                    ],
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER
                                ),
                                ft.Text(f"{estado}", size=20, weight=ft.FontWeight.W_600, color=estado_color[estado])
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                        ),
                        ft.ResponsiveRow(
                            [
                                ft.GridView(
                                    [
                                        ft.Stack(
                                            [
                                                ft.Image(f"assets/images/{producto[0]}"),
                                                ft.Text(f"x{producto[1]}", size=15, align=ft.Alignment.BOTTOM_RIGHT)
                                            ]
                                        ) for producto in pedido
                                    ],
                                    col=8,
                                    runs_count=3,
                                    expand=True
                                ),
                                ft.Text(f"${precio_total:.2f}", col=4, expand=True)
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                        )
                    ]
                ),
                padding=10
            )
        )