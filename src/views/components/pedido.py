import flet as ft
import datetime
from typing import Literal
from decimal import Decimal

class Pedido(ft.Card):
    def __init__(self, id: int, fecha: datetime.datetime, estado: Literal["En espera", "Preparando", "Terminado", "Entregado"], pedido: list[tuple[str, int]], precio_total: Decimal):
        super().__init__(
            ft.Column(
                [
                    ft.Row(
                        [
                            ft.Row(
                                [
                                    ft.Text(f"Pedido #{id}"),
                                    ft.Text(f"{fecha.strftime('%d/%m/%Y %H:%M:%S')}", size=10)
                                ],
                                alignment=ft.MainAxisAlignment.START
                            ),
                            ft.Text(f"{estado}")
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    ),
                    ft.Row(
                        [
                            ft.GridView(
                                [
                                    ft.Stack(
                                        [
                                            ft.Image(f"assets/images/{producto[0]}"),
                                            ft.Text(f"x{producto[1]}")
                                        ]
                                    ) for producto in pedido
                                ],
                                expand=True
                            ),
                            ft.Text(f"${precio_total:.2f}")
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    )
                ]
            )
        )