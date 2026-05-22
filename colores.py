import curses
def setup_colores():
    
    #Inicializa todos los pares de color de curses.
    #LAS MATRICES DE CADA SPRITE( SONIC; EL FONDO; EL RING) SE SACAN
    #DE SU PROPIO ARCHIVO DE SPRITE; PERO AQUI AGREGAMOS TODOS LOS COLORES QUE USAREMOS
    #PARA DESPUES ASIGNARLOS A LOS SPRITES CORRESPONDIENTES
    curses.start_color()
    curses.use_default_colors()

    if curses.can_change_color():
        # ── Colores RGB personalizados (valores de 0 a 1000) ──────
        try:
            curses.init_color(20, 0,    627,  0  )  # Verde brillante
            curses.init_color(21, 0,    439,  0  )  # Verde oscuro
            curses.init_color(22, 439,  220,  0  )  # Café
            curses.init_color(23, 200,  98,   0  )  # Café oscuro
            curses.init_color(24, 0,    627,  1000)  # Cyan cielo
            curses.init_color(25, 400,  200,  0  )  # Azul Oscuro
            curses.init_color(26, 1000, 784,  588 )  # Piel
            curses.init_color(27, 0,    400,  800 )  # Azul

            curses.init_pair(1,  27, -1)   # Azul
            curses.init_pair(2,  curses.COLOR_WHITE,  -1)  # Blanco
            curses.init_pair(3,  curses.COLOR_RED,    -1)  # Rojo
            curses.init_pair(4,  20, -1)   # Verde brillante
            curses.init_pair(5,  21, -1)   # Verde oscuro
            curses.init_pair(6,  22, -1)   # Café
            curses.init_pair(7,  24, -1)   # Cyan cielo
            curses.init_pair(8,  25, -1)   # Azul Oscuro
            curses.init_pair(9,  26, -1)   # Piel
            curses.init_pair(10, curses.COLOR_BLACK,  -1)  # Negro
            curses.init_pair(11, curses.COLOR_YELLOW, -1)  # Amarillo
            curses.init_pair(12, 23, -1)   # Café oscuro
        except:
            pass

    else:
        # ── Colores del curses "basico" si la terminal no soportara el rgb para terminales sin soporte RGB 
        try:
            curses.init_pair(1,  curses.COLOR_BLUE,   -1)
            curses.init_pair(2,  curses.COLOR_WHITE,  -1)
            curses.init_pair(3,  curses.COLOR_RED,    -1)
            curses.init_pair(4,  curses.COLOR_GREEN,  -1)
            curses.init_pair(5,  curses.COLOR_GREEN,  -1)
            curses.init_pair(6,  curses.COLOR_YELLOW, -1)
            curses.init_pair(7,  curses.COLOR_CYAN,   -1)
            curses.init_pair(8,  curses.COLOR_BLUE,   -1)
            curses.init_pair(9,  curses.COLOR_YELLOW, -1)
            curses.init_pair(10, curses.COLOR_BLACK,  -1)
            curses.init_pair(11, curses.COLOR_YELLOW, -1)
            curses.init_pair(12, curses.COLOR_RED,    -1)
        except:
            pass