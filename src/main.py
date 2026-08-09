import flet as ft
from views.sesion import sesion
from views.registro import registro
from views.dashboard import dashboard
from views.confirmar_pedido import confirmar_pedido
from views.mis_pedidos import mis_pedidos
from views.perfil import perfil

def main(page: ft.Page):
    page.title = "Proyecto Titulo"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window.width = 313
    page.window.height = 678
    page.window.resizable = False
    page.window.maximizable = False
    page.theme_mode = ft.ThemeMode.LIGHT
    
    def route_change():
        page.views.clear()
        if page.route == "/sesion" or page.route == "/":
            page.views.append(sesion(page))
        
        elif page.route == "/registro":
            page.views.append(registro(page))
        
        elif page.route == "/dashboard":
            page.views.append(dashboard(page))
        
        elif page.route == "/confirmar_pedido":
            page.views.append(confirmar_pedido(page))
        
        elif page.route == "/mis_pedidos":
            page.views.append(mis_pedidos(page))
                    
        elif page.route == "/perfil":
            page.views.append(perfil(page))
            
        page.update()

    page.on_route_change = lambda _: route_change()
    page.go("/sesion")

ft.app(main)