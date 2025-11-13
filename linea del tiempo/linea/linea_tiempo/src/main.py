import flet as ft
from datetime import datetime

def main(page: ft.Page):
    page.title = "Línea del Tiempo Interactiva"
    page.padding = 20
    page.scroll = "auto"
    
    # Datos de la línea del tiempo con videos
    eventos = [
        {
            "año": "1791-1871", 
            "titulo": "Charles Babbage", 
            "descripcion": "Conocido como el padre de la computadora, Charles Babbage fue un matemático y científico de la computación británico. Diseñó la Máquina Analítica, considerada el primer diseño de una computadora de propósito general. Aunque nunca se construyó completamente en su vida, sus conceptos sentaron las bases de la computación moderna.",
            "color": ft.Colors.BLUE,
            "video": "https://drive.google.com/uc?export=download&id=11quy5gjxoZLasWd2SvL-PSynA4JWY209"
        },
        {
            "año": "1815-1852", 
            "titulo": "Ada Lovelace", 
            "descripcion": "Ada Lovelace fue reconocida como la primera programadora de la historia. Matemática y escritora británica, trabajó en la Máquina Analítica de Charles Babbage y escribió el primer algoritmo destinado a ser procesado por una máquina. Visionó que las computadoras podrían ir más allá de los simples cálculos numéricos.",
            "color": ft.Colors.PURPLE,
            "video": "https://drive.google.com/uc?export=download&id=1evn_myd6_yyNuXtXHt5r6eqJ4H2QjgU6"
        },
        {
            "año": "1623-1662", 
            "titulo": "Blaise Pascal", 
            "descripcion": "Blaise Pascal fue matemático, físico y filósofo francés. Inventó la Pascalina en 1642, una de las primeras calculadoras mecánicas. Este dispositivo podía realizar sumas y restas de manera automática, revolucionando el cálculo matemático de su época. Sus contribuciones fueron fundamentales para el desarrollo de la computación.",
            "color": ft.Colors.ORANGE,
            "video": "https://drive.google.com/uc?export=download&id=1_fHCHd_vKIYKlZvf0XVChWRyD1i-HoRG"
        },
        {
            "año": "1890", 
            "titulo": "Máquina Tabuladora de Hollerith", 
            "descripcion": "Herman Hollerith inventó la máquina tabuladora utilizando tarjetas perforadas. Esta máquina aceleró significativamente el procesamiento del censo estadounidense de 1890. Fue un hito importante en la automación del procesamiento de datos y sentó las bases para la computación de datos a gran escala.",
            "color": ft.Colors.TEAL,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID1"
        },
        {
            "año": "1936", 
            "titulo": "Alan Turing - Máquina de Turing", 
            "descripcion": "Alan Turing propuso el concepto teórico de la 'Máquina de Turing', un modelo matemático que formalizó el concepto de algoritmo y computabilidad. Este trabajo revolucionó la computación teórica y es considerado el fundamento de la ciencia de la computación moderna.",
            "color": ft.Colors.BLUE_ACCENT,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID2"
        },
        {
            "año": "1941", 
            "titulo": "Z3 - Konrad Zuse", 
            "descripcion": "Konrad Zuse completó la Z3, la primera computadora completamente funcional y programable usando el sistema binario. Aunque fue destruida durante la Segunda Guerra Mundial, representó un avance crucial en la historia de la computación electrónica y mecánica.",
            "color": ft.Colors.INDIGO,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID3"
        },
        {
            "año": "1943-1946", 
            "titulo": "ENIAC", 
            "descripcion": "El ENIAC (Electronic Numerical Integrator and Computer) fue la primera computadora digital electrónica de propósito general. Ocupaba 1,800 pies cuadrados y pesaba 30 toneladas, pero revolucionó el cálculo científico y militares. Su desarrollo marcó el inicio de la era de las computadoras electrónicas.",
            "color": ft.Colors.CYAN,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID4"
        },
        {
            "año": "1947", 
            "titulo": "Transistor - Bell Labs", 
            "descripcion": "Científicos de los Laboratorios Bell inventaron el transistor, reemplazando los enormes tubos de vacío. Este dispositivo semiconductor revolucionó la electrónica y permitió la creación de computadoras más pequeñas, rápidas y eficientes energéticamente.",
            "color": ft.Colors.LIME_ACCENT,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID5"
        },
        {
            "año": "1958", 
            "titulo": "Circuito Integrado", 
            "descripcion": "Jack Kilby e Independientemente Robert Noyce inventaron el circuito integrado, permitiendo integrar múltiples transistores en un solo chip. Este avance revolucionario hizo posible la miniaturización y el aumento de poder de procesamiento exponencial.",
            "color": ft.Colors.LIGHT_GREEN,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID6"
        },
        {
            "año": "1962", 
            "titulo": "Spacewar! - Primer Videojuego", 
            "descripcion": "Spacewar! fue uno de los primeros videojuegos digitales, desarrollado por estudiantes del MIT en la computadora PDP-1. Representó un hito en la interacción humano-máquina y demostró el potencial de las computadoras para entretenimiento y gráficos.",
            "color": ft.Colors.AMBER,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID7"
        },
        {
            "año": "1969", 
            "titulo": "ARPANET - Primer Internet", 
            "descripcion": "ARPANET, precursor de Internet, fue la primera red de computadoras de conmutación de paquetes. Conectó computadoras en diferentes universidades estadounidenses, sentando las bases para la revolución de la comunicación digital global.",
            "color": ft.Colors.DEEP_ORANGE,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID8"
        },
        {
            "año": "1971", 
            "titulo": "Intel 4004 - Primer Microprocesador", 
            "descripcion": "Intel lanzó el 4004, el primer microprocesador comercial. Con 2,300 transistores, fue mucho más potente que cualquier computadora anterior del mismo tamaño. Fue el inicio de la revolución de los microprocesadores y las computadoras personales.",
            "color": ft.Colors.RED_ACCENT,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID9"
        },
        {
            "año": "1975", 
            "titulo": "Altair 8800 - Computadora Personal", 
            "descripcion": "El Altair 8800 fue la primera computadora personal comercial ampliamente disponible. Su éxito inspiró la creación de Apple y Commodore, democratizando el acceso a las computadoras y marcando el inicio de la era de la computación personal.",
            "color": ft.Colors.PINK,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID10"
        },
        {
            "año": "1977", 
            "titulo": "Apple II - Revolución Personal", 
            "descripcion": "Steve Jobs y Steve Wozniak lanzaron la Apple II, la primera computadora personal con pantalla de color integrada. Su éxito comercial masivo fue un catalizador para que millones de personas tuvieran acceso a computadoras en sus hogares.",
            "color": ft.Colors.PURPLE_ACCENT,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID11"
        },
        {
            "año": "1981", 
            "titulo": "IBM PC", 
            "descripcion": "IBM lanzó el IBM PC, que se convirtió en el estándar de la industria. Su arquitectura abierta permitió que terceros desarrollaran software y hardware compatible, creando un ecosistema vibrante que dominó la industria durante décadas.",
            "color": ft.Colors.BLUE_GREY,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID12"
        },
        {
            "año": "1989", 
            "titulo": "World Wide Web - Tim Berners-Lee", 
            "descripcion": "Tim Berners-Lee inventó la World Wide Web en el CERN, creando HTML, HTTP y el primer navegador web. Este invento revolucionó la forma en que se comparte la información, facilitando la adopción masiva de Internet.",
            "color": ft.Colors.LIGHT_BLUE,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID13"
        },
        {
            "año": "1991", 
            "titulo": "Linus Torvalds - Linux", 
            "descripcion": "Linus Torvalds creó Linux, un sistema operativo de código abierto basado en Unix. Linux se convirtió en el núcleo de millones de servidores, smartphones y dispositivos embebidos, revolucionando la industria del software de código abierto.",
            "color": ft.Colors.ORANGE_ACCENT,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID14"
        },
        {
            "año": "1998", 
            "titulo": "Google - Búsqueda en Internet", 
            "descripcion": "Larry Page y Sergey Brin fundaron Google, revolucionando la búsqueda en Internet con su algoritmo PageRank. Google transformó la forma en que el mundo accede a la información y se convirtió en una de las empresas más influyentes de la historia.",
            "color": ft.Colors.DEEP_PURPLE,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID15"
        },
        {
            "año": "2007", 
            "titulo": "iPhone - Computación Móvil", 
            "descripcion": "Steve Jobs lanzó el iPhone, revolucionando la computación móvil y cambiando la forma en que la gente interactúa con la tecnología. Introdujo la interfaz táctil y abrió la era de las aplicaciones móviles, que transforma el mundo.",
            "color": ft.Colors.GREEN_ACCENT,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID16"
        },
        {
            "año": "2011", 
            "titulo": "Computación en la Nube", 
            "descripcion": "La computación en la nube se convirtió en la norma con servicios como AWS, Azure y Google Cloud. Esta arquitectura permitió que empresas y individuos accedan a recursos informáticos sin costosas infraestructuras locales.",
            "color": ft.Colors.CYAN_ACCENT,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID17"
        },
        {
            "año": "2016", 
            "titulo": "Inteligencia Artificial - AlphaGo", 
            "descripcion": "Google DeepMind presentó AlphaGo, un programa de inteligencia artificial que venció al campeón mundial de Go. Este hito demostraba el poder del aprendizaje automático profundo y abrió nuevas posibilidades para la IA en aplicaciones del mundo real.",
            "color": ft.Colors.TEAL_ACCENT,
            "video": "https://drive.google.com/uc?export=download&id=VIDEOID18"
        }
    ]
    
    def crear_evento(evento, index):
        # Componentes del detalle
        video_player = ft.Video(
            playlist=[ft.VideoMedia(evento["video"])],
            width=400,
            height=225,
            show_controls=True,
        ) if "video" in evento else None
        
        detalle_content = [
            ft.Text(evento["descripcion"], size=14, color=ft.Colors.WHITE70),
        ]
        
        if video_player:
            detalle_content.append(ft.Container(height=10))
            detalle_content.append(video_player)
        
        detalle = ft.Container(
            content=ft.Column(detalle_content),
            visible=False,
                animate_opacity=ft.Animation(300, "easeOut"),
        )
        
        def toggle_detalle(e):
            detalle.visible = not detalle.visible
            detalle.opacity = 1 if detalle.visible else 0
            page.update()
        
        return ft.Container(
            content=ft.Row([
                # Línea vertical y punto
                ft.Container(
                    content=ft.Column([
                        ft.Container(height=20),
                        ft.Container(
                            width=20,
                            height=20,
                            border_radius=10,
                            bgcolor=evento["color"],
                                animate_scale=ft.Animation(300, "bounceOut"),
                        ),
                        ft.Container(
                            width=4,
                            height=150 if not detalle.visible else 400,
                            bgcolor=ft.Colors.GREY_700 if index < len(eventos) - 1 else ft.Colors.TRANSPARENT,
                                animate_size=ft.Animation(300, "easeOut"),
                        ),
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                    width=50,
                ),
                # Contenido del evento
                ft.Container(
                    content=ft.Column([
                        ft.Text(evento["año"], size=20, weight=ft.FontWeight.BOLD, color=evento["color"]),
                        ft.Text(evento["titulo"], size=16, weight=ft.FontWeight.W_500),
                        ft.Text("👁️ Click para ver más", size=12, color=ft.Colors.GREY_400, italic=True),
                        detalle,
                    ]),
                    padding=10,
                    border_radius=10,
                    bgcolor=ft.Colors.ON_SURFACE_VARIANT,
                    expand=True,
                    on_click=toggle_detalle,
                        animate=ft.Animation(300, "easeOut"),
                )
            ], spacing=10),
            margin=ft.margin.only(bottom=10),
        )
    
    # Crear la línea del tiempo
    timeline = ft.Column([
        ft.Text("Historia de la Computación", size=30, weight=ft.FontWeight.BOLD),
        ft.Text("Pioneros de la Era Digital", size=16, color=ft.Colors.GREY_400),
        ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
        *[crear_evento(evento, i) for i, evento in enumerate(eventos)]
    ])
    
    page.add(timeline)

ft.app(target=main)