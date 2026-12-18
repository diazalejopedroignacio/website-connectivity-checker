import tkinter as tk
from main import normalizar_url, validar_url, comprobar_conectividad

# Configuración de la ventana
TITULO_VENTANA = "Website Connectivity Checker - V2.0"
ANCHO_VENTANA = 650
ALTO_VENTANA = 520

# Paleta de colores
COLOR_FONDO = "#f5f5f5"
COLOR_PRIMARIO = "#2563eb"
COLOR_PRIMARIO_HOVER = "#1d4ed8"
COLOR_TEXTO = "#374151"
COLOR_SECUNDARIO = "#6b7280"
COLOR_BLANCO = "#ffffff"
COLOR_BORDE = "#e5e7eb"
COLOR_EXITO = "#16a34a"
COLOR_ERROR = "#dc2626"

# Tipografía
FUENTE = "DejaVu Sans"
FUENTE_TITULO = (FUENTE, 22, "bold")
FUENTE_SUBTITULO = (FUENTE, 11)
FUENTE_NORMAL = (FUENTE, 11)
FUENTE_PEQUENA = (FUENTE, 9)
FUENTE_BOTON = (FUENTE, 11, "bold")
FUENTE_RESULTADO = (FUENTE, 24, "bold")
FUENTE_ESTADO = (FUENTE, 13, "bold")


def main() -> None:
    """Crea y muestra la interfaz gráfica de la aplicación."""

    def limpiar() -> None:
        """Vacía la URL, restablece los resultados y devuelve el foco al campo."""
        campo_url.delete(0, tk.END)

        resultado_estado.config(text="Esperando comprobación...", fg=COLOR_SECUNDARIO)

        resultado_codigo.config(text="—")
        resultado_tiempo.config(text="—")

        campo_url.focus_set()

    def comprobar() -> None:
        """Comprueba la conectividad y actualiza la interfaz."""

        url = campo_url.get().strip()
        url_normalizada = normalizar_url(url)
        validacion = validar_url(url_normalizada)

        # Restablecer resultados anteriores
        resultado_codigo.config(text="—")
        resultado_tiempo.config(text="—")

        # Mostrar errores de validación
        if validacion is not None:
            resultado_estado.config(text=validacion, fg=COLOR_ERROR)
            campo_url.focus_set()
            return

        # Mostrar la URL normalizada
        campo_url.delete(0, tk.END)
        campo_url.insert(0, url_normalizada)

        # Realizar la petición HTTP
        resultado = comprobar_conectividad(url_normalizada)

        # Actualizar el estado
        if resultado["exito"]:
            color = COLOR_EXITO
        else:
            color = COLOR_ERROR

        resultado_estado.config(text=resultado["mensaje"], fg=color)

        # Mostrar el código HTTP
        if resultado["codigo_http"] is not None:
            resultado_codigo.config(text=str(resultado["codigo_http"]))

        # Mostrar el tiempo de respuesta
        if resultado["tiempo_respuesta"] is not None:
            resultado_tiempo.config(text=f"{resultado['tiempo_respuesta']:.2f}")

        campo_url.focus_set()

    # Ventana principal
    ventana = tk.Tk()
    ventana.title(TITULO_VENTANA)
    ventana.geometry(f"{ANCHO_VENTANA}x{ALTO_VENTANA}")
    ventana.resizable(False, False)
    ventana.configure(bg=COLOR_FONDO)

    # Contenedor principal
    contenedor = tk.Frame(ventana, bg=COLOR_FONDO)
    contenedor.pack(fill="both", expand=True, padx=30, pady=20)

    # Cabecera
    titulo = tk.Label(
        contenedor,
        text="Comprobador de conectividad web",
        font=FUENTE_TITULO,
        fg=COLOR_PRIMARIO,
        bg=COLOR_FONDO,
    )
    titulo.pack(pady=(0, 5))

    descripcion = tk.Label(
        contenedor,
        text="Comprueba si un sitio web responde correctamente.",
        font=FUENTE_SUBTITULO,
        fg=COLOR_SECUNDARIO,
        bg=COLOR_FONDO,
    )
    descripcion.pack(pady=(0, 22))

    # Campo de entrada
    frame_entrada = tk.Frame(contenedor, bg=COLOR_FONDO)
    frame_entrada.pack(fill="x")

    etiqueta_url = tk.Label(
        frame_entrada,
        text="Dirección URL",
        font=FUENTE_BOTON,
        fg=COLOR_TEXTO,
        bg=COLOR_FONDO,
    )
    etiqueta_url.pack(anchor="w", pady=(0, 6))

    campo_url = tk.Entry(
        frame_entrada,
        font=(FUENTE, 13),
        fg=COLOR_TEXTO,
        bg=COLOR_BLANCO,
        relief="flat",
        highlightthickness=1,
        highlightbackground=COLOR_BORDE,
        highlightcolor=COLOR_PRIMARIO,
    )
    campo_url.pack(fill="x", ipady=9)

    ejemplo = tk.Label(
        frame_entrada,
        text="Ejemplo: google.com o https://google.com",
        font=FUENTE_PEQUENA,
        fg=COLOR_SECUNDARIO,
        bg=COLOR_FONDO,
    )
    ejemplo.pack(anchor="w", pady=(5, 0))

    # Botones
    frame_botones = tk.Frame(contenedor, bg=COLOR_FONDO)
    frame_botones.pack(pady=18)

    boton_comprobar = tk.Button(
        frame_botones,
        text="Comprobar conexión",
        command=comprobar,
        font=FUENTE_BOTON,
        bg=COLOR_PRIMARIO,
        fg=COLOR_BLANCO,
        activebackground=COLOR_PRIMARIO_HOVER,
        activeforeground=COLOR_BLANCO,
        relief="flat",
        cursor="hand2",
        padx=18,
        pady=9,
    )
    boton_comprobar.grid(row=0, column=0, padx=6)

    boton_limpiar = tk.Button(
        frame_botones,
        text="Limpiar",
        command=limpiar,
        font=FUENTE_BOTON,
        bg=COLOR_BORDE,
        fg=COLOR_TEXTO,
        activebackground="#d1d5db",
        activeforeground=COLOR_TEXTO,
        relief="flat",
        cursor="hand2",
        padx=18,
        pady=9,
    )
    boton_limpiar.grid(row=0, column=1, padx=6)

    # Panel de resultados
    frame_resultados = tk.Frame(
        contenedor,
        bg=COLOR_BLANCO,
        highlightthickness=1,
        highlightbackground=COLOR_BORDE,
    )
    frame_resultados.pack(fill="x")

    resultado_estado = tk.Label(
        frame_resultados,
        text="Esperando comprobación...",
        font=FUENTE_ESTADO,
        fg=COLOR_SECUNDARIO,
        bg=COLOR_BLANCO,
        wraplength=540,
    )
    resultado_estado.pack(pady=(14, 12))

    # Separador horizontal
    separador = tk.Frame(frame_resultados, bg=COLOR_BORDE, height=1)
    separador.pack(fill="x", padx=20)

    # Métricas
    frame_metricas = tk.Frame(frame_resultados, bg=COLOR_BLANCO)
    frame_metricas.pack(fill="x", padx=20, pady=12)

    frame_metricas.columnconfigure(0, weight=1)
    frame_metricas.columnconfigure(1, weight=1)

    # Código HTTP
    etiqueta_codigo = tk.Label(
        frame_metricas,
        text="Código HTTP",
        font=FUENTE_NORMAL,
        fg=COLOR_SECUNDARIO,
        bg=COLOR_BLANCO,
    )
    etiqueta_codigo.grid(row=0, column=0)

    resultado_codigo = tk.Label(
        frame_metricas,
        text="—",
        font=FUENTE_RESULTADO,
        fg=COLOR_PRIMARIO,
        bg=COLOR_BLANCO,
    )
    resultado_codigo.grid(row=1, column=0)

    # Tiempo de respuesta
    etiqueta_tiempo = tk.Label(
        frame_metricas,
        text="Tiempo de respuesta",
        font=FUENTE_NORMAL,
        fg=COLOR_SECUNDARIO,
        bg=COLOR_BLANCO,
    )
    etiqueta_tiempo.grid(row=0, column=1)

    resultado_tiempo = tk.Label(
        frame_metricas,
        text="—",
        font=FUENTE_RESULTADO,
        fg=COLOR_PRIMARIO,
        bg=COLOR_BLANCO,
    )
    resultado_tiempo.grid(row=1, column=1)

    etiqueta_unidad = tk.Label(
        frame_metricas,
        text="milisegundos",
        font=FUENTE_PEQUENA,
        fg=COLOR_SECUNDARIO,
        bg=COLOR_BLANCO,
    )
    etiqueta_unidad.grid(row=2, column=1)

    # Pie de página
    pie = tk.Label(
        contenedor,
        text="Website Connectivity Checker · V2.0",
        font=FUENTE_PEQUENA,
        fg=COLOR_SECUNDARIO,
        bg=COLOR_FONDO,
    )
    pie.pack(side="bottom", pady=(8, 0))

    # Foco inicial
    campo_url.focus_set()

    ventana.mainloop()


if __name__ == "__main__":
    main()
