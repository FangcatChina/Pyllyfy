import flet as ft
import backend.jellyapi as jellyapi
import time

def login(page: ft.Page):
    page.title = "Test Window"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.MainAxisAlignment.CENTER



    # Tab 1
    ip_field = ft.TextField(label="Host", width=300)
    user_field = ft.TextField(label="Phone", width=200)
    pwd_field = ft.TextField(label="Code", password=True, can_reveal_password=True, width=300)
    def gc(e):
        jellyapi.get_Code(ip_field.value,user_field.value)

    getCode = ft.Button("Send",on_click=gc)
    
    def do_login(e):
        ip = ip_field.value or ""
        user = user_field.value or ""
        password = pwd_field.value or ""
        jellyapi.connect(ip, user, password)
        page.window.destroy()
        
    
    #Tab 2
    qr = ft.Image(
        
        src="",
        width=150,
        height=150,
    )
    
    dlg = ft.AlertDialog(
        title=ft.Text("Unable to refresh"),
        content=ft.Text("Invalid URL"),
        alignment=ft.MainAxisAlignment.CENTER,
        actions=[
            ft.Button("Alright")
        ]
    )
    
    def do_refresh(e):
        url = jellyapi.get_QRCode(ip_field.value)
        ip = ip_field.value
        qr.src = url[0]
        qr.update()
    
        #page.show_dialog(dlg)
            
            
        
    tabs = ft.Tabs(
        length=2,
        selected_index=1,
        content=ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            width=300,
            controls=[
                ft.TabBar(
                    tabs=[
                        ft.Tab(
                            label="Phone"
                        ),
                        ft.Tab(
                            label="QR Code"
                        )
                    ],
                ),
                ft.TabBarView(
                    height=300,
                    width=300,
                    controls=[
                        ft.Container(
                            content=ft.Column(
                                alignment=ft.MainAxisAlignment.CENTER,
                                controls=[
                                    ip_field,
                                    ft.Row(
                                        alignment=ft.MainAxisAlignment.START,
                                        controls=[
                                            user_field,
                                            getCode
                                        ]
                                    ),
                                    pwd_field,
                                    ft.Button(content="Login", on_click=do_login),
                                ]
                            )
                        ),
                        ft.Container(
                            content=ft.Column(
                                controls=[
                                    ip_field,
                                    qr,
                                    ft.Button(
                                        "Refresh",
                                        on_click=do_refresh
                                    )
                                ]
                            )
                        )
                    ]
                )
            ]
        )
    )
    

    page.add(
        ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.Text("Pymusic"),
                tabs
            ]
        )
    )
