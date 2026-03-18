import tkinter as tk
from tkinter import messagebox, ttk
import customtkinter as ctk
from datetime import datetime
import json
import os
import db
import signal

# ═══════════════════════════════════════════════════════════════════════
# PALETA DE COLORES 
# ═══════════════════════════════════════════════════════════════════════
COLORS = {
    # ── Colores Primarios (Marrones/Naranjas) ──────────────────────
    "primary":         "#D84315",  # Naranja principal
    "primary_hover":   "#FF6E40",  # Naranja hover
    "primary_light":   "#FFCCBC",  # Naranja suave
    
    # ── Colores Secundarios ─────────────────────────────────────────
    "secondary":       "#5D4037",  # Marrón medio
    "secondary_hover": "#8D6E63",  # Marrón claro
    "secondary_dark":  "#3E2723",  # Marrón oscuro
    
    # ── Estados (Semánticos) ────────────────────────────────────────
    "success":         "#2E7D32",  # Verde éxito
    "success_hover":   "#43A047",  # Verde hover
    "warning":         "#F57C00",  # Naranja advertencia
    "warning_hover":   "#FB8C00",  # Naranja advertencia hover
    "danger":          "#C62828",  # Rojo peligro
    "danger_hover":    "#D32F2F",  # Rojo hover
    "info":            "#0277BD",  # Azul información
    
    # ── Fondos ──────────────────────────────────────────────────────
    "bg_main":         "#FFF3E0",  # Fondo principal (beige muy claro)
    "bg_card":         "#FFFFFF",  # Fondo de tarjetas (blanco)
    "bg_sidebar":      "#5D4037",  # Sidebar marrón
    "bg_input":        "#FFFFFF",  # Inputs blancos
    "bg_hover":        "#FFF8E1",  # Hover suave
    "bg_selected":     "#FFE0B2",  # Selección beige
    
    # ── Textos ──────────────────────────────────────────────────────
    "text_primary":    "#3E2723",  # Texto principal oscuro
    "text_secondary":  "#6D4C41",  # Texto secundario
    "text_light":      "#FFFFFF",  # Texto claro (sobre oscuro)
    "text_disabled":   "#A1887F",  # Texto deshabilitado
    
    # ── Bordes y Sombras ────────────────────────────────────────────
    "border":          "#BCAAA4",  # Borde neutro
    "border_focus":    "#D84315",  # Borde enfocado (naranja)
    "shadow":          "#00000015", # Sombra suave (negro con alpha)
}

# ═══════════════════════════════════════════════════════════════════════
# ESTILOS DE CARDS Y COMPONENTES MODERNOS
# ═══════════════════════════════════════════════════════════════════════
CARD_STYLE = {
    "corner_radius": 12,
    "border_width": 0,
    "fg_color": COLORS["bg_card"],
}

BUTTON_PRIMARY = {
    "corner_radius": 8,
    "fg_color": COLORS["primary"],
    "hover_color": COLORS["primary_hover"],
    "text_color": COLORS["text_light"],
}

BUTTON_SUCCESS = {
    "corner_radius": 8,
    "fg_color": COLORS["success"],
    "hover_color": COLORS["success_hover"],
    "text_color": COLORS["text_light"],
}

BUTTON_DANGER = {
    "corner_radius": 8,
    "fg_color": COLORS["danger"],
    "hover_color": COLORS["danger_hover"],
    "text_color": COLORS["text_light"],
}

BUTTON_SECONDARY = {
    "corner_radius": 8,
    "fg_color": COLORS["secondary"],
    "hover_color": COLORS["secondary_hover"],
    "text_color": COLORS["text_light"],
}

INPUT_STYLE = {
    "corner_radius": 8,
    "border_width": 1,
    "border_color": COLORS["border"],
    "fg_color": COLORS["bg_input"],
    "text_color": COLORS["text_primary"],
}

LABEL_STYLE = {
    "text_color": COLORS["text_primary"],
    "font": ("Arial", 11),
}

HEADING_STYLE = {
    "text_color": COLORS["text_primary"],
    "font": ("Arial", 16, "bold"),
}

# --- Configuración Inicial de CustomTkinter ---
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


def apply_custom_styles():
    """Aplicar estilos personalizados a ttk widgets (Treeview, Combobox, Scrollbar)"""
    style = ttk.Style()
    
    # ═══════════════════════════════════════════════════════════════
    # ESTILO TREEVIEW (Tablas)
    # ═══════════════════════════════════════════════════════════════
    style.theme_use("clam")
    
    # ── Treeview — estilo unificado basado en tabla Clientes ──
    BG_ROW      = "#FAF7F2"   # beige muy claro (fila clara)
    BG_ALT      = "#EDE8DF"   # beige más oscuro (fila zebra)
    HDR_BG      = "#3D1F0D"   # marrón oscuro del header
    SEL_BG      = "#6B3A2A"   # marrón selección
    FG          = "#2C1810"   # texto oscuro

    style.configure("Treeview",
        background=BG_ROW,
        foreground=FG,
        fieldbackground=BG_ROW,
        borderwidth=0,
        relief="flat",
        rowheight=28,
        font=("Arial", 10)
    )

    style.configure("Treeview.Heading",
        background=HDR_BG,
        foreground="#FFFFFF",
        borderwidth=0,
        relief="flat",
        font=("Arial", 10, "bold"),
        padding=(8, 6)
    )

    style.map("Treeview.Heading",
        background=[("active", "#5C2E18")]
    )

    style.map("Treeview",
        background=[("selected", SEL_BG)],
        foreground=[("selected", "#FFFFFF")]
    )

    # Tags globales zebra (se configuran en cada refresh también)
    _ZEBRA_EVEN = BG_ROW
    _ZEBRA_ODD  = BG_ALT
    
    # ═══════════════════════════════════════════════════════════════
    # ESTILO COMBOBOX
    # ═══════════════════════════════════════════════════════════════
    style.configure("TCombobox",
        fieldbackground=COLORS["bg_input"],
        background=COLORS["secondary"],
        foreground=COLORS["text_primary"],
        arrowcolor=COLORS["secondary_dark"],
        borderwidth=1,
        bordercolor=COLORS["border"],
        relief="solid",
        padding=8
    )
    
    style.map("TCombobox",
        fieldbackground=[("readonly", COLORS["bg_input"])],
        selectbackground=[("readonly", COLORS["bg_selected"])],
        selectforeground=[("readonly", COLORS["text_primary"])],
        background=[
            ("readonly", COLORS["secondary"]),
            ("active", COLORS["secondary_hover"])
        ],
        arrowcolor=[("active", COLORS["primary"])]
    )
    
    style.configure("TCombobox.Listbox",
        background=COLORS["bg_input"],
        foreground=COLORS["text_primary"],
        selectbackground=COLORS["bg_selected"],
        selectforeground=COLORS["text_primary"],
        borderwidth=1,
        relief="solid"
    )
    
    # ═══════════════════════════════════════════════════════════════
    # ESTILO SCROLLBAR
    # ═══════════════════════════════════════════════════════════════
    style.configure("Vertical.TScrollbar",
        background=COLORS["secondary"],
        troughcolor=COLORS["secondary_dark"],
        borderwidth=0,
        arrowcolor="#FFFFFF",
        width=14
    )
    
    style.map("Vertical.TScrollbar",
        background=[
            ("active", COLORS["primary"]),
            ("pressed", COLORS["primary"])
        ]
    )
    
    style.configure("Horizontal.TScrollbar",
        background=COLORS["secondary"],
        troughcolor=COLORS["secondary_dark"],
        borderwidth=0,
        arrowcolor="#FFFFFF",
        height=14
    )
    
    style.map("Horizontal.TScrollbar",
        background=[
            ("active", COLORS["primary"]),
            ("pressed", COLORS["primary"])
        ]
    )


class LoginWindow(ctk.CTkToplevel):
    """Ventana de inicio de sesión"""
    def __init__(self, root):
        super().__init__(root)

        self.current_user = None
        self.current_role = None

        self.title("🔐 Inicio de Sesión - Tu Amigo Ronald")
        self.geometry("480x620")
        self.resizable(False, False)

        # Centrar ventana
        self.update_idletasks()
        x = (self.winfo_screenwidth() // 2) - (480 // 2)
        y = (self.winfo_screenheight() // 2) - (620 // 2)
        self.geometry(f"480x620+{x}+{y}")

        self.configure(fg_color=COLORS["secondary_dark"])
        self.protocol("WM_DELETE_WINDOW", self._on_close)
        self._build_ui()

    def _build_ui(self):
        # ── Cabecera ──────────────────────────────────────────────────
        header = ctk.CTkFrame(self, fg_color=COLORS["primary"], corner_radius=0, height=180)
        header.pack(fill="x")
        header.pack_propagate(False)

        ctk.CTkLabel(
            header, text="🍔", font=("Arial", 58)
        ).pack(pady=(28, 4))

        ctk.CTkLabel(
            header,
            text="Tu Amigo Ronald",
            font=("Arial Black", 18, "bold"),
            text_color=COLORS["text_light"]
        ).pack()

        ctk.CTkLabel(
            header,
            text="Ingrese sus credenciales para continuar",
            font=("Arial", 11),
            text_color=COLORS["primary_light"]
        ).pack(pady=(4, 0))

        # ── Formulario ────────────────────────────────────────────────
        form = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=16)
        form.pack(padx=40, pady=30, fill="both", expand=True)

        ctk.CTkLabel(
            form,
            text="Iniciar Sesión",
            font=("Arial", 18, "bold"),
            text_color=COLORS["secondary_dark"]
        ).pack(pady=(30, 20))

        # Usuario
        ctk.CTkLabel(
            form, text="Usuario",
            font=("Arial", 12, "bold"),
            text_color=COLORS["text_secondary"],
            anchor="w"
        ).pack(anchor="w", padx=30)

        self.entry_user = ctk.CTkEntry(
            form,
            placeholder_text="Ingrese su usuario",
            height=44,
            border_color=COLORS["primary"],
            border_width=2,
            font=("Arial", 13),
            fg_color=COLORS["bg_input"],
            text_color=COLORS["text_primary"]
        )
        self.entry_user.pack(padx=30, pady=(6, 16), fill="x")

        # Contraseña
        ctk.CTkLabel(
            form, text="Contraseña",
            font=("Arial", 12, "bold"),
            text_color=COLORS["text_secondary"],
            anchor="w"
        ).pack(anchor="w", padx=30)

        self.entry_password = ctk.CTkEntry(
            form,
            placeholder_text="Ingrese su contraseña",
            show="●",
            height=44,
            border_color=COLORS["primary"],
            border_width=2,
            font=("Arial", 13),
            fg_color=COLORS["bg_input"],
            text_color=COLORS["text_primary"]
        )
        self.entry_password.pack(padx=30, pady=(6, 24), fill="x")

        # Binds Enter
        self.entry_user.bind("<Return>", lambda e: self.entry_password.focus())
        self.entry_password.bind("<Return>", lambda e: self._do_login())

        # Botón login
        ctk.CTkButton(
            form,
            text="INICIAR SESIÓN",
            command=self._do_login,
            height=50,
            font=("Arial", 15, "bold"),
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            text_color=COLORS["text_light"],
            corner_radius=10
        ).pack(padx=30, fill="x")

        # Info usuarios por defecto
        info = ctk.CTkFrame(form, fg_color=COLORS["bg_main"], corner_radius=10)
        info.pack(padx=30, pady=(22, 30), fill="x")

        ctk.CTkLabel(
            info, text="ℹ️  Usuarios disponibles:",
            font=("Arial", 10, "bold"),
            text_color=COLORS["text_secondary"]
        ).pack(pady=(10, 4))

        ctk.CTkLabel(
            info,
            text="• Administrador:  admin / admin\n• Empleado:          empleado / empleado",
            font=("Arial", 10),
            text_color=COLORS["text_disabled"],
            justify="left"
        ).pack(pady=(0, 10))

        self.entry_user.focus()
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    def _on_close(self):
        self.current_user = None
        self.current_role = None
        self.destroy()

    def _do_login(self):
        username = self.entry_user.get().strip()
        password = self.entry_password.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Por favor ingrese usuario y contraseña")
            return

        ok, role = db.authenticate_user(username, password)
        if ok:
            self.current_user = username
            self.current_role = role
            self.destroy()
        else:
            messagebox.showerror("Acceso denegado", "Usuario o contraseña incorrectos")
            self.entry_password.delete(0, "end")
            self.entry_password.focus()


class BillingSystem(ctk.CTkToplevel):
    def __init__(self, root, current_user: str = None, current_role: str = None):
        super().__init__(root)

        # Referencia a la ventana raíz oculta
        self._root = root

        # Variables de sesión
        self.current_user = current_user or "admin"
        self.current_role = current_role or "admin"

        self.title("Sistema de Información - Tu Amigo Ronald")
        self.geometry("1200x700")
        self.minsize(1000, 600)
        self.after(150, lambda: self.state("zoomed"))
        
        # Aplicar estilos personalizados
        apply_custom_styles()
        
        # Configurar colores de fondo para CustomTkinter
        self.configure(fg_color=COLORS["bg_main"])

        # Variables de estado
        self.theme_mode = "light"
        self.products = []
        self.clients = []
        self.invoices = []
        self.current_invoice_items = []
        self.invoice_counter = 1000
        self.iva_rate = 0.16  # IVA configurable
        self.exchange_rate = 350.0  # Tasa de cambio USD a VES
        
        # Nuevas variables para el sistema de ingredientes y recetas
        self.ingredients = []
        self.today_date = datetime.now().strftime("%Y-%m-%d")
        self.daily_earnings = 0.0
        
        # Cargar datos guardados
        self.load_data()

        # Configurar signal handler para guardar datos al cerrar abruptamente
        def signal_handler(sig, frame):
            self.save_data()
            self.quit()
        signal.signal(signal.SIGINT, signal_handler)
        signal.signal(signal.SIGTERM, signal_handler)

        # Configurar iconos
        self.setup_icons()
        
        # --- Frame Superior (Barra de Herramientas) ---
        self.create_top_bar()

        # --- NUEVO: Contenedor principal con menú lateral ---
        main_container = ctk.CTkFrame(self, fg_color=COLORS["bg_main"])
        main_container.pack(expand=True, fill="both", padx=10, pady=(0, 10))
        
        # Menú lateral izquierdo con colores marrones
        sidebar = ctk.CTkFrame(
            main_container, 
            width=200,
            fg_color=COLORS["bg_sidebar"],
            border_width=0,
            corner_radius=0
        )
        sidebar.pack(side="left", fill="y", padx=(0, 10))
        sidebar.pack_propagate(False)
        
        # Título del menú
        ctk.CTkLabel(
            sidebar,
            text="MENÚ",
            font=("Arial", 16, "bold"),
            text_color="white"
        ).pack(pady=20)
        
        # Variable para rastrear sección actual
        self.current_section = None
        
        # Botones del menú vertical con colores naranjas
        menu_buttons = [
            ("🏪 Punto de Venta", "pos"),
            ("🥕 Ingredientes", "ingredients"),
            ("📦 Productos", "inventory"),
            ("👥 Clientes", "clients"),
            ("📄 Facturas", "invoices"),
            ("📊 Reportes", "reports")
        ]
        
        self.menu_buttons_dict = {}

        # Secciones restringidas para el rol empleado
        RESTRICTED_FOR_EMPLEADO = {"invoices", "reports"}

        for text, section in menu_buttons:
            is_restricted = (self.current_role == "empleado" and section in RESTRICTED_FOR_EMPLEADO)

            # Si la sección está restringida, mostrar candado en el texto
            btn_text = f"🔒 {text.split(' ', 1)[1] if ' ' in text else text}" if is_restricted else text

            btn = ctk.CTkButton(
                sidebar,
                text=btn_text,
                command=lambda s=section: self.show_section(s),
                height=50,
                font=("Arial", 13, "bold"),
                anchor="w",
                fg_color="transparent",
                text_color=COLORS["text_disabled"] if is_restricted else "white",
                hover_color=COLORS["secondary_hover"]
            )
            btn.pack(fill="x", padx=10, pady=5)
            self.menu_buttons_dict[section] = btn
        
        # Área de contenido principal (derecha) con fondo beige claro
        self.content_area = ctk.CTkFrame(
            main_container,
            fg_color=COLORS["bg_main"],
            border_width=0,
            corner_radius=12
        )
        self.content_area.pack(side="right", fill="both", expand=True)
        
        # Crear todas las secciones (ocultas inicialmente) con fondo beige
        self.tab_point_of_sale = ctk.CTkFrame(self.content_area, fg_color=COLORS["bg_main"], corner_radius=12)
        self.tab_ingredients   = ctk.CTkFrame(self.content_area, fg_color=COLORS["bg_main"], corner_radius=12)
        self.tab_inventory     = ctk.CTkFrame(self.content_area, fg_color=COLORS["bg_main"], corner_radius=12)
        self.tab_clients       = ctk.CTkFrame(self.content_area, fg_color=COLORS["bg_main"], corner_radius=12)
        self.tab_invoices      = ctk.CTkFrame(self.content_area, fg_color=COLORS["bg_main"], corner_radius=12)
        self.tab_reports       = ctk.CTkFrame(self.content_area, fg_color=COLORS["bg_main"], corner_radius=12)

        # Inicializar contenido de pestañas
        self.create_point_of_sale_tab()
        self.create_ingredients_tab()  # Nueva pestaña
        self.create_inventory_tab()
        self.create_clients_tab()
        self.create_invoices_tab()
        self.create_reports_tab()

        # Mostrar Punto de Venta por defecto
        self.show_section("pos")

        # Actualizar contadores
        self.update_counters()
        
        # Iniciar actualización de reloj
        self.update_clock()

        # Configurar cierre de ventana
        self.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def update_clock(self):
        """Actualizar fecha y hora cada segundo"""
        now = datetime.now()
        if hasattr(self, 'date_label'):
            self.date_label.configure(text=f"Fecha: {now.strftime('%d/%m/%Y')}")
        if hasattr(self, 'time_label'):
            self.time_label.configure(text=f"Hora: {now.strftime('%H:%M:%S')}")
        # Programar siguiente actualización en 1000ms (1 segundo)
        self.after(1000, self.update_clock)
    
    def show_section(self, section):
        """Mostrar una sección específica del menú"""

        # ── Restricción de acceso para empleados ──────────────────────
        RESTRICTED_SECTIONS = {
            "invoices": "Facturas",
            "reports":  "Reportes",
        }
        if self.current_role == "empleado" and section in RESTRICTED_SECTIONS:
            nombre_seccion = RESTRICTED_SECTIONS[section]
            messagebox.showwarning(
                "⛔ Acceso Restringido",
                f"No tienes permiso para acceder a la sección de {nombre_seccion}.\n\n"
                f"Esta área es exclusiva para administradores.\n"
                f"Comunícate con tu supervisor si necesitas acceso."
            )
            return  # No navegar a la sección restringida

        # Ocultar todas las secciones
        self.tab_point_of_sale.pack_forget()
        self.tab_ingredients.pack_forget()
        self.tab_inventory.pack_forget()
        self.tab_clients.pack_forget()
        self.tab_invoices.pack_forget()
        self.tab_reports.pack_forget()
        
        # Resetear color de todos los botones a transparente
        for btn in self.menu_buttons_dict.values():
            btn.configure(fg_color="transparent")
        
        # Mostrar sección seleccionada y resaltar botón con color primary (naranja)
        if section == "pos":
            self.tab_point_of_sale.pack(fill="both", expand=True)
            self.menu_buttons_dict["pos"].configure(fg_color=COLORS["primary"])
        elif section == "ingredients":
            self.tab_ingredients.pack(fill="both", expand=True)
            self.menu_buttons_dict["ingredients"].configure(fg_color=COLORS["primary"])
        elif section == "inventory":
            self.tab_inventory.pack(fill="both", expand=True)
            self.menu_buttons_dict["inventory"].configure(fg_color=COLORS["primary"])
        elif section == "clients":
            self.tab_clients.pack(fill="both", expand=True)
            self.menu_buttons_dict["clients"].configure(fg_color=COLORS["primary"])
        elif section == "invoices":
            self.tab_invoices.pack(fill="both", expand=True)
            self.menu_buttons_dict["invoices"].configure(fg_color=COLORS["primary"])
        elif section == "reports":
            self.tab_reports.pack(fill="both", expand=True)
            self.menu_buttons_dict["reports"].configure(fg_color=COLORS["primary"])
        
        self.current_section = section

    def setup_icons(self):
        """Configurar iconos para botones"""
        self.icons = {
            "add": "",
            "delete": "🗑️",
            "edit": "✏️",
            "print": "🖨️",
            "save": "💾",
            "search": "🔍",
            "theme": "🌙",
            "new_invoice": "🧾",
            "add_item": "📥",
            "payment": "💰",
            "clear": "🗑️",
            "client": "👤",
            "products": "📦",
            "reports": "📊"
        }

    def create_top_bar(self):
        """Crear barra superior con herramientas"""
        top_frame = ctk.CTkFrame(self, height=60, fg_color=COLORS["secondary_dark"], corner_radius=0)
        top_frame.pack(side="top", fill="x", padx=0, pady=0)
        top_frame.pack_propagate(False)

        # ── Contadores rápidos ────────────────────────────────────────
        self.quick_stats_frame = ctk.CTkFrame(top_frame, fg_color="transparent")
        self.quick_stats_frame.pack(side="left", padx=15, pady=10)

        self.product_count_label = ctk.CTkLabel(
            self.quick_stats_frame,
            text="Productos: 0",
            font=("Arial", 11),
            text_color=COLORS["primary_light"]
        )
        self.product_count_label.pack(side="left", padx=10)

        self.client_count_label = ctk.CTkLabel(
            self.quick_stats_frame,
            text="Clientes: 0",
            font=("Arial", 11),
            text_color=COLORS["primary_light"]
        )
        self.client_count_label.pack(side="left", padx=10)

        self.invoice_count_label = ctk.CTkLabel(
            self.quick_stats_frame,
            text="Facturas hoy: 0",
            font=("Arial", 11),
            text_color=COLORS["primary_light"]
        )
        self.invoice_count_label.pack(side="left", padx=10)

        # ── Lado derecho: usuario + botones ──────────────────────────
        right_frame = ctk.CTkFrame(top_frame, fg_color="transparent")
        right_frame.pack(side="right", padx=10, pady=8)

        # Botón Tasa de Cambio
        ctk.CTkButton(
            right_frame,
            text="💱 Tasa de Cambio",
            command=self.open_exchange_rate_dialog,
            width=150,
            height=38,
            font=("Arial", 11, "bold"),
            fg_color=COLORS["warning"],
            hover_color=COLORS["warning_hover"],
            text_color=COLORS["text_light"],
            corner_radius=8
        ).pack(side="right", padx=5)

        # Botón Cerrar Sesión
        ctk.CTkButton(
            right_frame,
            text="🚪 Cerrar Sesión",
            command=self._logout,
            width=140,
            height=38,
            font=("Arial", 11, "bold"),
            fg_color=COLORS["danger"],
            hover_color=COLORS["danger_hover"],
            text_color=COLORS["text_light"],
            corner_radius=8
        ).pack(side="right", padx=5)

        # Botón Gestionar Usuarios (solo admin)
        if self.current_role == "admin":
            ctk.CTkButton(
                right_frame,
                text="👥 Usuarios",
                command=self._open_user_management,
                width=120,
                height=38,
                font=("Arial", 11, "bold"),
                fg_color=COLORS["warning"],
                hover_color=COLORS["warning_hover"],
                text_color=COLORS["text_light"],
                corner_radius=8
            ).pack(side="right", padx=5)

        # Separador visual + info de usuario
        sep = ctk.CTkFrame(right_frame, width=2, fg_color=COLORS["secondary_hover"], height=36)
        sep.pack(side="right", padx=8)

        role_emoji = "👑" if self.current_role == "admin" else "👤"
        role_text  = "Administrador" if self.current_role == "admin" else "Empleado"

        user_frame = ctk.CTkFrame(right_frame, fg_color="transparent")
        user_frame.pack(side="right", padx=5)

        ctk.CTkLabel(
            user_frame,
            text=f"{role_emoji} {self.current_user}",
            font=("Arial", 12, "bold"),
            text_color=COLORS["text_light"]
        ).pack(anchor="e")

        ctk.CTkLabel(
            user_frame,
            text=role_text,
            font=("Arial", 9),
            text_color=COLORS["primary_light"]
        ).pack(anchor="e")

    def create_point_of_sale_tab(self):
        """Crear interfaz de punto de venta"""
        # Frame principal dividido en dos columnas
        main_frame = ctk.CTkFrame(self.tab_point_of_sale, fg_color=COLORS["bg_main"], corner_radius=0)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Columna izquierda: Selección de productos
        left_frame = ctk.CTkFrame(main_frame, width=600, fg_color=COLORS["bg_card"], corner_radius=10)
        left_frame.pack(side="left", fill="both", expand=True, padx=(0, 10))

        # Cabecera de productos
        header_frame = ctk.CTkFrame(left_frame, fg_color=COLORS["bg_card"], corner_radius=0)
        header_frame.pack(fill="x", pady=(0, 6))

        ctk.CTkLabel(
            header_frame,
            text="PRODUCTOS DISPONIBLES",
            font=("Arial", 14, "bold")
        ).pack(side="left", padx=10, pady=8)

        # Tabla de productos
        self.pos_tree_frame = ctk.CTkFrame(left_frame, fg_color=COLORS["secondary_dark"], corner_radius=0)
        self.pos_tree_frame.pack(fill="both", expand=True)

        columns = ("ID", "Nombre", "Precio", "Stock")
        self.pos_tree = ttk.Treeview(
            self.pos_tree_frame,
            columns=columns,
            show="headings",
            height=15
        )

        for col in columns:
            self.pos_tree.heading(col, text=col, anchor="w")

        self.pos_tree.column("ID",     minwidth=50,  width=60,  stretch=True, anchor="w")
        self.pos_tree.column("Nombre", minwidth=100, width=250, stretch=True, anchor="w")
        self.pos_tree.column("Precio", minwidth=80,  width=100, stretch=True, anchor="w")
        self.pos_tree.column("Stock",  minwidth=60,  width=80,  stretch=True, anchor="w")

        scrollbar = ttk.Scrollbar(self.pos_tree_frame, orient="vertical", command=self.pos_tree.yview)
        self.pos_tree.configure(yscrollcommand=scrollbar.set)

        self.pos_tree.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.pos_tree_frame.grid_rowconfigure(0, weight=1)
        self.pos_tree_frame.grid_columnconfigure(0, weight=1)

        # Doble clic para agregar producto
        self.pos_tree.bind("<Double-1>", self.add_product_to_invoice)

        # Columna derecha: Factura actual
        right_frame = ctk.CTkFrame(main_frame, width=400, fg_color=COLORS["bg_card"], corner_radius=10)
        right_frame.pack(side="right", fill="both", padx=(10, 0))

        # --- ENCABEZADO: Número de factura + Fecha y Hora separadas ---
        invoice_header = ctk.CTkFrame(right_frame, fg_color=COLORS["bg_card"], corner_radius=0)
        invoice_header.pack(fill="x", pady=(0, 10))

        ctk.CTkLabel(
            invoice_header,
            text=f"FACTURA #{self.invoice_counter}",
            font=("Arial", 16, "bold")
        ).pack(pady=(8, 4))

        # Fecha y Hora en frame separado con etiquetas claras
        datetime_frame = ctk.CTkFrame(invoice_header, fg_color="transparent")
        datetime_frame.pack(pady=(0, 8))

        self.date_label = ctk.CTkLabel(
            datetime_frame,
            text="Fecha: 00/00/0000",
            font=("Arial", 12, "bold"),
        )
        self.date_label.pack(side="left", padx=(10, 20))

        self.time_label = ctk.CTkLabel(
            datetime_frame,
            text="Hora: 00:00:00",
            font=("Arial", 12, "bold"),
        )
        self.time_label.pack(side="left", padx=(0, 10))

        # Mantener referencia al label viejo por compatibilidad
        self.invoice_date_label = self.date_label

        # --- SELECTOR DE CLIENTE: más grande, sin botones extra ---
        client_frame = ctk.CTkFrame(right_frame, fg_color=COLORS["bg_card"], corner_radius=0)
        client_frame.pack(fill="x", pady=(0, 10), padx=5)

        ctk.CTkLabel(
            client_frame,
            text="Cliente:",
            font=("Arial", 12, "bold")
        ).pack(side="left", padx=(8, 6))

        self.client_var = tk.StringVar()
        self.client_combobox = ttk.Combobox(
            client_frame,
            textvariable=self.client_var,
            values=[c["name"] for c in self.clients],
            state="readonly",
            width=22,
            font=("Arial", 11)
        )
        self.client_combobox.pack(side="left", padx=(0, 8), ipady=4)
        self.client_combobox.set("Cliente General")

        ctk.CTkButton(
            client_frame,
            text="Nuevo Cliente",
            command=self.open_new_client_quick,
            height=34,
            font=("Arial", 11, "bold"),
            fg_color=COLORS["success"],
            hover_color=COLORS["success_hover"],
            text_color=COLORS["text_light"],
            corner_radius=8
        ).pack(side="left", fill="x", expand=True, padx=(0, 8))

        # --- TABLA DE ITEMS ---
        items_frame = ctk.CTkFrame(right_frame, fg_color=COLORS["secondary_dark"], corner_radius=0)
        items_frame.pack(fill="both", expand=True, pady=(0, 10))

        columns = ("Producto", "Cant", "Precio", "Total")
        self.invoice_tree = ttk.Treeview(
            items_frame,
            columns=columns,
            show="headings",
            height=10
        )

        for col in columns:
            self.invoice_tree.heading(col, text=col, anchor="w")

        self.invoice_tree.column("Producto", minwidth=120, width=200, stretch=True, anchor="w")
        self.invoice_tree.column("Cant",     minwidth=50,  width=60,  stretch=True, anchor="w")
        self.invoice_tree.column("Precio",   minwidth=70,  width=85,  stretch=True, anchor="w")
        self.invoice_tree.column("Total",    minwidth=70,  width=85,  stretch=True, anchor="w")

        scrollbar = ttk.Scrollbar(items_frame, orient="vertical", command=self.invoice_tree.yview)
        self.invoice_tree.configure(yscrollcommand=scrollbar.set)

        self.invoice_tree.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")
        items_frame.grid_rowconfigure(0, weight=1)
        items_frame.grid_columnconfigure(0, weight=1)

        # --- TOTALES + BOTÓN PROCESAR PAGO ---
        bottom_frame = ctk.CTkFrame(right_frame, fg_color=COLORS["bg_card"], corner_radius=0)
        bottom_frame.pack(fill="x", pady=(0, 8))

        # Totales a la IZQUIERDA (mismo tamaño y color)
        totals_left = ctk.CTkFrame(bottom_frame, fg_color="transparent")
        totals_left.pack(side="left", padx=10, pady=5)

        self.total_label = ctk.CTkLabel(
            totals_left,
            text="TOTAL: $0.00",
            font=("Arial", 18, "bold"),
            text_color=COLORS["success"]
        )
        self.total_label.pack(anchor="w", pady=3)

        self.total_bs_label = ctk.CTkLabel(
            totals_left,
            text="TOTAL: Bs. 0.00",
            font=("Arial", 18, "bold"),
            text_color=COLORS["primary"]
        )
        self.total_bs_label.pack(anchor="w", pady=3)

        # Botón Procesar Pago a la DERECHA
        ctk.CTkButton(
            bottom_frame,
            text=f"{self.icons['payment']} Procesar Pago",
            command=self.process_payment,
            width=180,
            height=70,
            fg_color=COLORS["success"],
            hover_color=COLORS["success_hover"],
            text_color=COLORS["text_light"],
            font=("Arial", 14, "bold"),
            corner_radius=10,
        ).pack(side="right", padx=10, pady=10)

        # --- BOTONES AGREGAR PRODUCTO Y LIMPIAR (ancho completo) ---
        buttons_frame = ctk.CTkFrame(right_frame, fg_color="transparent")
        buttons_frame.pack(fill="x", pady=(0, 5), padx=5)

        ctk.CTkButton(
            buttons_frame,
            text=f"{self.icons['add_item']} Agregar Producto",
            command=self.add_product_to_invoice,
            height=45,
            font=("Arial", 12, "bold"),
            fg_color=COLORS["primary"],
            hover_color=COLORS["primary_hover"],
            text_color=COLORS["text_light"],
            corner_radius=8,
        ).pack(side="left", fill="x", expand=True, padx=(0, 4))

        ctk.CTkButton(
            buttons_frame,
            text=f"{self.icons['clear']} Limpiar",
            command=self.clear_current_invoice,
            height=45,
            fg_color=COLORS["secondary"],
            hover_color=COLORS["secondary_hover"],
            text_color=COLORS["text_light"],
            font=("Arial", 12, "bold"),
            corner_radius=8,
        ).pack(side="left", fill="x", expand=True, padx=(4, 0))

        # Cargar productos en el POS
        self.refresh_pos_products()

    def create_ingredients_tab(self):
        """Crear interfaz de gestión de ingredientes"""
        main_frame = ctk.CTkFrame(self.tab_ingredients, fg_color=COLORS["bg_main"], corner_radius=0)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Frame de controles superiores
        controls_frame = ctk.CTkFrame(main_frame, fg_color=COLORS["bg_card"], corner_radius=8)
        controls_frame.pack(fill="x", pady=(0, 10))

        # Botones de acción (visibles siempre; guards en los métodos para empleado)
        ctk.CTkButton(
            controls_frame,
            text=f"{self.icons['add']} Nuevo Ingrediente",
            command=self.open_new_ingredient_dialog,
            width=160,
            **BUTTON_PRIMARY
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            controls_frame,
            text=f"Agregar Stock",
            command=self.open_add_ingredient_stock_dialog,
            width=130,
            **BUTTON_SUCCESS
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            controls_frame,
            text=f"{self.icons['edit']} Editar",
            command=self.open_edit_ingredient_dialog,
            width=100,
            **BUTTON_SECONDARY
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            controls_frame,
            text=f"{self.icons['delete']} Eliminar",
            command=self.delete_ingredient,
            width=100,
            **BUTTON_DANGER
        ).pack(side="left", padx=5)

        # Tabla de ingredientes
        tree_frame = ctk.CTkFrame(main_frame, fg_color=COLORS["secondary_dark"], corner_radius=0)
        tree_frame.pack(fill="both", expand=True)

        columns = ("ID", "Nombre", "Cantidad", "Tipo de Unidad")
        self.ingredients_tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            height=20
        )

        for col in columns:
            self.ingredients_tree.heading(col, text=col, anchor="w")

        self.ingredients_tree.column("ID",            minwidth=50,  width=70,  stretch=True, anchor="w")
        self.ingredients_tree.column("Nombre",        minwidth=120, width=300, stretch=True, anchor="w")
        self.ingredients_tree.column("Cantidad",      minwidth=80,  width=150, stretch=True, anchor="w")
        self.ingredients_tree.column("Tipo de Unidad",minwidth=100, width=180, stretch=True, anchor="w")

        vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=self.ingredients_tree.yview)
        self.ingredients_tree.configure(yscrollcommand=vsb.set)

        self.ingredients_tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")

        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)

        # Cargar ingredientes
        self.refresh_ingredients()

    def create_inventory_tab(self):
        """Crear interfaz de inventario"""
        main_frame = ctk.CTkFrame(self.tab_inventory, fg_color=COLORS["bg_main"], corner_radius=0)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Frame de controles superiores
        controls_frame = ctk.CTkFrame(main_frame, fg_color=COLORS["bg_card"], corner_radius=8)
        controls_frame.pack(fill="x", pady=(0, 10))

        # Botones de acción
        ctk.CTkButton(
            controls_frame,
            text=f"{self.icons['add']} Nuevo Producto",
            command=self.open_new_product_dialog,
            width=150,
            **BUTTON_PRIMARY
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            controls_frame,
            text=f"{self.icons['edit']} Editar",
            command=self.open_edit_product_dialog,
            width=100,
            **BUTTON_SECONDARY
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            controls_frame,
            text=f"{self.icons['delete']} Eliminar",
            command=self.delete_product,
            width=100,
            **BUTTON_DANGER
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            controls_frame,
            text="🔍 Detalles",
            command=self.open_product_details_dialog,
            width=110,
            height=34,
            font=("Arial", 12, "bold"),
            fg_color=COLORS["info"],
            hover_color="#01579B",
            text_color=COLORS["text_light"],
            corner_radius=8
        ).pack(side="left", padx=5)

        # Tabla de inventario
        tree_frame = ctk.CTkFrame(main_frame, fg_color=COLORS["secondary_dark"], corner_radius=0)
        tree_frame.pack(fill="both", expand=True)

        columns = ("ID", "Nombre", "Precio", "Stock")
        self.inventory_tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            height=20
        )

        for col in columns:
            self.inventory_tree.heading(col, text=col, anchor="w")

        self.inventory_tree.column("ID",     minwidth=50,  width=80,   stretch=True, anchor="w")
        self.inventory_tree.column("Nombre", minwidth=150, width=350,  stretch=True, anchor="w")
        self.inventory_tree.column("Precio", minwidth=80,  width=150,  stretch=True, anchor="w")
        self.inventory_tree.column("Stock",  minwidth=80,  width=150,  stretch=True, anchor="w")

        vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=self.inventory_tree.yview)
        self.inventory_tree.configure(yscrollcommand=vsb.set)

        self.inventory_tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")

        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)

        # Cargar datos
        self.refresh_inventory()

    def create_clients_tab(self):
        """Crear interfaz de gestión de clientes"""
        main_frame = ctk.CTkFrame(self.tab_clients, fg_color=COLORS["bg_main"], corner_radius=0)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Frame de controles
        controls_frame = ctk.CTkFrame(main_frame, fg_color=COLORS["bg_card"], corner_radius=8)
        controls_frame.pack(fill="x", pady=(0, 10))

        ctk.CTkButton(
            controls_frame,
            text=f"{self.icons['add']} Nuevo Cliente",
            command=self.open_new_client_dialog,
            width=150,
            **BUTTON_PRIMARY
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            controls_frame,
            text=f"{self.icons['edit']} Editar",
            command=self.open_edit_client_dialog,
            width=100,
            **BUTTON_SECONDARY
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            controls_frame,
            text=f"{self.icons['delete']} Eliminar",
            command=self.delete_client,
            width=100,
            **BUTTON_DANGER
        ).pack(side="left", padx=5)

        # Tabla de clientes
        tree_frame = ctk.CTkFrame(main_frame, fg_color=COLORS["secondary_dark"], corner_radius=0)
        tree_frame.pack(fill="both", expand=True)

        columns = ("ID", "Nombre", "Cédula", "Teléfono")
        self.clients_tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            height=20
        )

        for col in columns:
            self.clients_tree.heading(col, text=col, anchor="w")

        self.clients_tree.column("ID",       minwidth=50,  width=80,  stretch=True, anchor="w")
        self.clients_tree.column("Nombre",   minwidth=150, width=300, stretch=True, anchor="w")
        self.clients_tree.column("Cédula",   minwidth=100, width=200, stretch=True, anchor="w")
        self.clients_tree.column("Teléfono", minwidth=100, width=200, stretch=True, anchor="w")

        vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=self.clients_tree.yview)
        self.clients_tree.configure(yscrollcommand=vsb.set)

        self.clients_tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")

        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)

        # Cargar clientes
        self.refresh_clients()

    def create_invoices_tab(self):
        """Crear interfaz de gestión de facturas"""
        main_frame = ctk.CTkFrame(self.tab_invoices, fg_color=COLORS["bg_main"], corner_radius=0)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Frame de filtros
        filters_frame = ctk.CTkFrame(main_frame)
        filters_frame.pack(fill="x", pady=(0, 10))

        ctk.CTkLabel(filters_frame, text="Filtrar por:").pack(side="left", padx=(10, 5))

        # Fecha desde
        ctk.CTkLabel(filters_frame, text="Desde:").pack(side="left", padx=(10, 5))
        self.date_from_entry = ctk.CTkEntry(filters_frame, width=100, placeholder_text="DD/MM/AAAA")
        self.date_from_entry.pack(side="left", padx=(0, 10))

        # Fecha hasta
        ctk.CTkLabel(filters_frame, text="Hasta:").pack(side="left", padx=(0, 5))
        self.date_to_entry = ctk.CTkEntry(filters_frame, width=100, placeholder_text="DD/MM/AAAA")
        self.date_to_entry.pack(side="left", padx=(0, 10))

        # Botón aplicar filtros
        ctk.CTkButton(
            filters_frame,
            text="Aplicar Filtros",
            command=self.apply_invoice_filters,
            width=120,
            **BUTTON_PRIMARY
        ).pack(side="left", padx=10)

        # Botón limpiar filtros
        ctk.CTkButton(
            filters_frame,
            text="Limpiar",
            command=self.clear_invoice_filters,
            width=100,
            corner_radius=8,
            fg_color=COLORS["secondary"],
            hover_color=COLORS["secondary_hover"],
            text_color=COLORS["text_light"],
            font=("Arial", 11, "bold"),
            height=36
        ).pack(side="left", padx=5)

        # Tabla de facturas
        tree_frame = ctk.CTkFrame(main_frame, fg_color=COLORS["secondary_dark"], corner_radius=0)
        tree_frame.pack(fill="both", expand=True)

        columns = ("N° Factura", "Fecha", "Cliente", "Total", "Estado", "Método Pago")
        self.invoices_tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            height=20
        )

        for col in columns:
            self.invoices_tree.heading(col, text=col, anchor="w")

        self.invoices_tree.column("N° Factura",  minwidth=60,  width=90,  stretch=True, anchor="w")
        self.invoices_tree.column("Fecha",        minwidth=80,  width=130, stretch=True, anchor="w")
        self.invoices_tree.column("Cliente",      minwidth=100, width=200, stretch=True, anchor="w")
        self.invoices_tree.column("Total",        minwidth=70,  width=100, stretch=True, anchor="w")
        self.invoices_tree.column("Estado",       minwidth=60,  width=90,  stretch=True, anchor="w")
        self.invoices_tree.column("Método Pago",  minwidth=80,  width=120, stretch=True, anchor="w")

        # Scrollbars
        vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=self.invoices_tree.yview)
        self.invoices_tree.configure(yscrollcommand=vsb.set)

        self.invoices_tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")

        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)

        # Frame de botones de acción
        action_frame = ctk.CTkFrame(main_frame)
        action_frame.pack(fill="x", pady=(10, 0))

        ctk.CTkButton(
            action_frame,
            text="Ver Detalle",
            command=self.view_invoice_detail,
            width=120,
            **BUTTON_PRIMARY
        ).pack(side="left", padx=5)

        if self.current_role == "admin":
            ctk.CTkButton(
                action_frame,
                text="Cancelar Factura",
                command=self.cancel_invoice,
                width=120,
                corner_radius=8,
                fg_color=COLORS["warning"],
                hover_color=COLORS["warning_hover"],
                text_color=COLORS["text_light"],
                font=("Arial", 12, "bold"),
                height=40
            ).pack(side="left", padx=5)

            ctk.CTkButton(
                action_frame,
                text="Eliminar Factura",
                command=self.delete_invoice,
                width=120,
                **BUTTON_DANGER
            ).pack(side="left", padx=5)

        # Cargar facturas
        self.refresh_invoices()

    def create_reports_tab(self):
        """Crear interfaz de reportes con tarjetas visuales + detalle"""
        main_frame = ctk.CTkFrame(self.tab_reports, fg_color=COLORS["bg_main"], corner_radius=0)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # ── Barra superior: ganancias del día ────────────────────────
        earnings_frame = ctk.CTkFrame(main_frame, fg_color=COLORS["bg_card"], corner_radius=12)
        earnings_frame.pack(fill="x", pady=(0, 10))

        ctk.CTkLabel(
            earnings_frame,
            text="💰 GANANCIAS DEL DÍA",
            font=("Arial", 14, "bold"),
            text_color=COLORS["secondary_dark"]
        ).pack(side="left", padx=20, pady=12)

        self.daily_earnings_label = ctk.CTkLabel(
            earnings_frame,
            text=f"${self.daily_earnings:.2f}",
            font=("Arial", 18, "bold"),
            text_color=COLORS["success"]
        )
        self.daily_earnings_label.pack(side="left", padx=5, pady=12)

        ctk.CTkButton(
            earnings_frame,
            text="🔄 Actualizar",
            command=self.update_daily_earnings,
            width=110, height=36,
            corner_radius=8,
            fg_color=COLORS["secondary"],
            hover_color=COLORS["secondary_hover"],
            text_color=COLORS["text_light"],
            font=("Arial", 11, "bold")
        ).pack(side="right", padx=20)

        # ── Cuerpo principal: panel izquierdo + área de reporte ──────
        body_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        body_frame.pack(fill="both", expand=True)

        # ── Panel izquierdo: selección de reporte ────────────────────
        reports_frame = ctk.CTkFrame(body_frame, width=250, fg_color=COLORS["bg_card"], corner_radius=10)
        reports_frame.pack(side="left", fill="y", padx=(0, 10))
        reports_frame.pack_propagate(False)

        ctk.CTkLabel(
            reports_frame,
            text="REPORTES DISPONIBLES",
            font=("Arial", 13, "bold"),
            text_color=COLORS["secondary_dark"]
        ).pack(pady=(20, 8))

        ctk.CTkFrame(reports_frame, height=2, fg_color=COLORS["primary"], corner_radius=2
        ).pack(fill="x", padx=20, pady=(0, 10))

        reports = [
            ("📊", "Ventas por Día"),
            ("📈", "Ventas por Mes"),
            ("👥", "Ventas por Cliente"),
            ("📦", "Productos Más Vendidos"),
            ("💰", "Flujo de Caja"),
            ("🏪", "Desempeño General"),
        ]

        self.report_var = tk.StringVar(value=f"{reports[0][0]} {reports[0][1]}")
        self._report_buttons = {}

        def select_report(label, btn):
            self.report_var.set(label)
            for b in self._report_buttons.values():
                b.configure(fg_color=COLORS["bg_main"], text_color=COLORS["text_primary"],
                            border_width=1, border_color=COLORS["border"])
            btn.configure(fg_color=COLORS["primary"], text_color=COLORS["text_light"],
                          border_width=0)

        for icon, name in reports:
            label = f"{icon} {name}"
            btn = ctk.CTkButton(
                reports_frame, text=label,
                font=("Arial", 12, "bold"), anchor="w",
                height=42, corner_radius=8,
                fg_color=COLORS["bg_main"],
                text_color=COLORS["text_primary"],
                hover_color=COLORS["primary_hover"],
                border_width=1, border_color=COLORS["border"],
            )
            btn.configure(command=lambda l=label, b=btn: select_report(l, b))
            btn.pack(fill="x", padx=15, pady=4)
            self._report_buttons[label] = btn

        first_label = f"{reports[0][0]} {reports[0][1]}"
        self._report_buttons[first_label].configure(
            fg_color=COLORS["primary"], text_color=COLORS["text_light"], border_width=0
        )

        ctk.CTkButton(
            reports_frame,
            text="📋 Generar Reporte",
            command=self.generate_report,
            height=46, font=("Arial", 13, "bold"), corner_radius=8,
            fg_color=COLORS["secondary_dark"],
            hover_color=COLORS["primary"],
            text_color=COLORS["text_light"]
        ).pack(side="bottom", pady=20, padx=15, fill="x")

        # ── Área derecha: layout horizontal (tarjetas | detalle) ────
        right_area = ctk.CTkFrame(body_frame, fg_color=COLORS["bg_card"], corner_radius=10)
        right_area.pack(side="right", fill="both", expand=True)

        # Header que abarca todo el ancho
        report_header = ctk.CTkFrame(right_area, fg_color=COLORS["primary"], corner_radius=8)
        report_header.pack(fill="x", padx=10, pady=(10, 6))

        self.report_title_label = ctk.CTkLabel(
            report_header,
            text="📊 Ventas por Día",
            font=("Arial", 15, "bold"),
            text_color=COLORS["text_light"]
        )
        self.report_title_label.pack(pady=9)

        # Contenedor horizontal: detalle a la izquierda, tarjetas a la derecha
        content_row = ctk.CTkFrame(right_area, fg_color="transparent")
        content_row.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        # ── Columna izquierda: detalle expandido ─────────────────
        detail_col = ctk.CTkFrame(content_row, fg_color="transparent")
        detail_col.pack(side="left", fill="both", expand=True, padx=(0, 8))

        ctk.CTkLabel(
            detail_col,
            text="📋 Detalle del Reporte",
            font=("Arial", 12, "bold"),
            text_color=COLORS["secondary_dark"]
        ).pack(anchor="w", pady=(0, 4))

        self.report_text = ctk.CTkTextbox(
            detail_col,
            font=("Consolas", 10),
            wrap="word"
        )
        self.report_text.pack(fill="both", expand=True)

        # ── Separador vertical ────────────────────────────────────
        ctk.CTkFrame(content_row, width=2, fg_color=COLORS["border"]
        ).pack(side="left", fill="y", padx=(0, 8))

        # ── Columna derecha: tarjetas en vertical ────────────────
        self.stats_frame = ctk.CTkFrame(content_row, fg_color="transparent", width=230)
        self.stats_frame.pack(side="right", fill="y", padx=(0, 4))
        self.stats_frame.pack_propagate(False)

        self.stats_row1 = self.stats_frame
        self.stats_row2 = self.stats_frame

        # Mostrar reporte por defecto
        self.show_daily_sales_report()

    # === FUNCIONES PRINCIPALES ===

    def create_new_invoice(self):
        """Crear una nueva factura"""
        self.current_invoice_items = []
        self.invoice_counter += 1
        self.clear_current_invoice()
        
        # Actualizar encabezado
        for widget in self.tab_point_of_sale.winfo_children():
            if isinstance(widget, ctk.CTkFrame):
                for child in widget.winfo_children():
                    if isinstance(child, ctk.CTkFrame):
                        for grandchild in child.winfo_children():
                            if isinstance(grandchild, ctk.CTkFrame):
                                for greatgrand in grandchild.winfo_children():
                                    if isinstance(greatgrand, ctk.CTkLabel) and "FACTURA #" in greatgrand.cget("text"):
                                        greatgrand.configure(text=f"FACTURA #{self.invoice_counter}")
        
        # Mostrar sección de Punto de Venta
        self.show_section("pos")
        self.save_data()

    def add_product_to_invoice(self, event=None):
        """Agregar producto seleccionado a la factura (directamente con cantidad 1)"""
        selection = self.pos_tree.selection()
        if not selection:
            messagebox.showwarning("Sin selección", "Por favor selecciona un producto")
            return
        
        item = self.pos_tree.item(selection[0])
        # Obtener id real y buscar producto en inventario
        try:
            product_id = int(item["values"][0])
        except Exception:
            product_id = None

        product = None
        if product_id is not None:
            for p in self.products:
                if p.get("id") == product_id:
                    product = p
                    break

        # Fallback a los valores de la tabla
        product_name = item["values"][1]
        price = float(product.get("price", 0)) if product else 0.0
        
        # Agregar directamente con cantidad 1
        qty = 1

        unit_price = product.get("price") if product else price

        # Calcular cuántas unidades ya están en la factura para este producto
        already_in_invoice = 0
        for existing in self.current_invoice_items:
            if existing["product"] == product_name and existing.get("price") == unit_price:
                already_in_invoice = existing["quantity"]
                break

        # Verificar que el stock alcanza para la cantidad acumulada
        if product:
            stock_disponible = product.get("stock", 0)
            if stock_disponible <= 0:
                messagebox.showwarning(
                    "Sin Stock",
                    f"No hay unidades disponibles de '{product_name}'."
                )
                return
            if already_in_invoice + qty > stock_disponible:
                messagebox.showwarning(
                    "Stock Insuficiente",
                    f"No hay suficiente stock de '{product_name}'.\n"
                    f"Disponible: {stock_disponible}  —  Ya en factura: {already_in_invoice}"
                )
                return

            # Verificar ingredientes para la nueva cantidad acumulada total
            nueva_cantidad_total = already_in_invoice + qty
            faltantes_ing = db.check_ingredients_for_sale([
                {"product_id": product["id"], "product_name": product_name, "quantity": nueva_cantidad_total}
            ])
            if faltantes_ing:
                messagebox.showwarning(
                    "Ingredientes Insuficientes",
                    f"No se puede agregar '{product_name}' (cantidad total: {nueva_cantidad_total})\n"
                    f"porque no hay suficientes ingredientes:\n\n" +
                    "\n".join(f"  • {s}" for s in faltantes_ing),
                )
                return

        # Agrupar si ya existe el mismo producto en la factura
        for existing in self.current_invoice_items:
            if existing["product"] == product_name and existing.get("price") == unit_price:
                existing["quantity"] += qty
                existing["total"] = existing["quantity"] * unit_price
                break
        else:
            self.current_invoice_items.append({
                "product": product_name,
                "quantity": qty,
                "price": unit_price,
                "total": unit_price * qty
            })

        self.refresh_invoice_tree()

    def add_item_manual(self):
        """Agregar item manualmente"""
        dialog = ctk.CTkToplevel(self)
        dialog.title("Agregar Item Manual")
        dialog.geometry("400x300")
        dialog.transient(self)
        dialog.grab_set()
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (400 // 2)
        y = (dialog.winfo_screenheight() // 2) - (300 // 2)
        dialog.geometry(f"400x300+{x}+{y}")
        
        # Campos del formulario
        ctk.CTkLabel(dialog, text="Descripción:").pack(pady=(10, 0))
        desc_entry = ctk.CTkEntry(dialog, width=300)
        desc_entry.pack(pady=5)
        
        ctk.CTkLabel(dialog, text="Cantidad:").pack(pady=(10, 0))
        qty_entry = ctk.CTkEntry(dialog, width=100)
        qty_entry.insert(0, "1")
        qty_entry.pack(pady=5)
        
        def add_manual_item():
            try:
                desc = desc_entry.get()
                qty = int(qty_entry.get())

                if qty <= 0:
                    messagebox.showerror("Error", "La cantidad debe ser mayor a 0", parent=dialog)
                    return

                # Determinar precio unitario automáticamente desde inventario
                unit_price = 0.0
                matched_product = None
                if desc:
                    q = desc.strip().lower()
                    for p in self.products:
                        if q == str(p.get("name", "")).lower() or q == str(p.get("code", "")).lower():
                            matched_product = p
                            unit_price = float(matched_product.get("price", 0))
                            break
                elif self.pos_tree.selection():
                    # Usar producto seleccionado en POS si existe
                    sel_item = self.pos_tree.item(self.pos_tree.selection()[0])
                    try:
                        sel_id = int(sel_item["values"][0])
                    except Exception:
                        sel_id = None
                    for p in self.products:
                        if p.get("id") == sel_id:
                            matched_product = p
                            desc = p.get("name")
                            unit_price = float(matched_product.get("price", 0))
                            break

                # Si no hay descripción, usar un texto genérico
                if not desc:
                    desc = "Item"

                # Verificar stock e ingredientes si el producto está en el inventario
                if matched_product:
                    stock_disponible = matched_product.get("stock", 0)
                    already_in_invoice = 0
                    for existing in self.current_invoice_items:
                        if existing["product"] == desc and existing.get("price") == unit_price:
                            already_in_invoice = existing["quantity"]
                            break
                    if stock_disponible <= 0:
                        messagebox.showwarning(
                            "Sin Stock",
                            f"No hay unidades disponibles de '{desc}'.",
                            parent=dialog
                        )
                        return
                    if already_in_invoice + qty > stock_disponible:
                        messagebox.showwarning(
                            "Stock Insuficiente",
                            f"No hay suficiente stock de '{desc}'.\n"
                            f"Disponible: {stock_disponible}  —  Ya en factura: {already_in_invoice}  —  Solicitado: {qty}",
                            parent=dialog
                        )
                        return
                    # Verificar ingredientes para la cantidad total acumulada
                    nueva_cantidad_total = already_in_invoice + qty
                    faltantes_ing = db.check_ingredients_for_sale([
                        {"product_id": matched_product["id"], "product_name": desc, "quantity": nueva_cantidad_total}
                    ])
                    if faltantes_ing:
                        messagebox.showwarning(
                            "Ingredientes Insuficientes",
                            f"No se puede agregar '{desc}' (cantidad total: {nueva_cantidad_total})\n"
                            f"porque no hay suficientes ingredientes:\n\n" +
                            "\n".join(f"  • {s}" for s in faltantes_ing),
                            parent=dialog
                        )
                        return

                # Agrupar si ya existe
                for existing in self.current_invoice_items:
                    if existing["product"] == desc and existing.get("price") == unit_price:
                        existing["quantity"] += qty
                        existing["total"] = existing["quantity"] * unit_price
                        break
                else:
                    self.current_invoice_items.append({
                        "product": desc,
                        "quantity": qty,
                        "price": unit_price,
                        "total": unit_price * qty
                    })

                self.refresh_invoice_tree()
                dialog.destroy()
                
            except ValueError:
                messagebox.showerror("Error", "Valores inválidos", parent=dialog)
        
        ctk.CTkButton(dialog, text="Agregar", command=add_manual_item, height=40, font=("Arial", 12, "bold"), **BUTTON_PRIMARY).pack(pady=20)

    def refresh_invoice_tree(self):
        """Refrescar la tabla de items de la factura"""
        for item in self.invoice_tree.get_children():
            self.invoice_tree.delete(item)
        self.invoice_tree.tag_configure("even", background="#FAF7F2")
        self.invoice_tree.tag_configure("odd",  background="#EDE8DF")

        total = 0
        for idx, item in enumerate(self.current_invoice_items):
            tag = "even" if idx % 2 == 0 else "odd"
            self.invoice_tree.insert("", "end", values=(
                item["product"],
                item["quantity"],
                f"${item['price']:.2f}",
                f"${item['total']:.2f}"
            ), tags=(tag,))
            total += item["total"]

        if hasattr(self, 'total_label'):
            self.total_label.configure(text=f"TOTAL: ${total:.2f}")
        if hasattr(self, 'total_bs_label'):
            self.total_bs_label.configure(text=f"TOTAL: Bs. {total * self.exchange_rate:,.2f}")

    def clear_current_invoice(self):
        """Limpiar la factura actual"""
        self.current_invoice_items = []
        self.client_var.set("Cliente General")
        self.refresh_invoice_tree()
        self.invoice_date_label.configure(text=f"Fecha: {datetime.now().strftime('%d/%m/%Y %H:%M')}")

    def process_payment(self):
        """Procesar pago de la factura"""
        if not self.current_invoice_items:
            messagebox.showwarning("Factura Vacía", "Agregue productos a la factura primero")
            return
        
        # Usar directamente el cliente seleccionado en el combobox
        client_name = self.client_var.get()
        
        if not client_name:
            messagebox.showwarning("Sin Cliente", "Por favor selecciona un cliente")
            return
        
        # Ir directamente al diálogo de pago
        self.show_payment_dialog(client_name)
    
    def show_payment_dialog(self, client_name):
        """Mostrar diálogo de pago moderno con IVA, métodos tipo card y tasa visible"""
        # Calcular subtotal, IVA y total
        subtotal = sum(item["total"] for item in self.current_invoice_items)
        tax = subtotal * self.iva_rate
        total = subtotal + tax
        
        # Diálogo moderno con card design
        dialog = ctk.CTkToplevel(self)
        dialog.title("Procesar Pago")
        dialog.transient(self)
        dialog.grab_set()
        dialog.resizable(False, False)
        dialog.update_idletasks()
        # Calcular altura disponible y ajustar la ventana para que quepa completa
        screen_h = dialog.winfo_screenheight()
        dlg_w, dlg_h = 700, min(820, screen_h - 80)
        x = (dialog.winfo_screenwidth() // 2) - (dlg_w // 2)
        y = max(20, (screen_h // 2) - (dlg_h // 2))
        dialog.geometry(f"{dlg_w}x{dlg_h}+{x}+{y}")
        dialog.configure(fg_color=COLORS["bg_main"])
        
        # ══════════════════════════════════════════════════════════════
        # HEADER
        # ══════════════════════════════════════════════════════════════
        header = ctk.CTkFrame(dialog, fg_color=COLORS["primary"], corner_radius=0, height=70)
        header.pack(fill="x")
        header.pack_propagate(False)
        
        ctk.CTkLabel(
            header, 
            text="💳 PROCESAR PAGO", 
            font=("Arial", 20, "bold"),
            text_color=COLORS["text_light"]
        ).pack(expand=True)

        # Contenedor principal (sin scroll)
        scroll = ctk.CTkFrame(dialog, fg_color=COLORS["bg_main"])
        scroll.pack(fill="both", expand=True)

        # ══════════════════════════════════════════════════════════════
        # CARD: DESGLOSE DE TOTALES
        # ══════════════════════════════════════════════════════════════
        totals_card = ctk.CTkFrame(scroll, **CARD_STYLE)
        totals_card.pack(fill="x", padx=30, pady=15)
        
        ctk.CTkLabel(
            totals_card,
            text="Desglose del Pago",
            **HEADING_STYLE
        ).pack(pady=(15, 10))
        
        # Subtotal
        row1 = ctk.CTkFrame(totals_card, fg_color="transparent")
        row1.pack(fill="x", padx=20, pady=5)
        ctk.CTkLabel(row1, text="Subtotal:", font=("Arial", 13), text_color=COLORS["text_secondary"]).pack(side="left")
        ctk.CTkLabel(row1, text=f"${subtotal:.2f}", font=("Arial", 13, "bold"), text_color=COLORS["text_primary"]).pack(side="right")
        
        # IVA
        row2 = ctk.CTkFrame(totals_card, fg_color="transparent")
        row2.pack(fill="x", padx=20, pady=5)
        ctk.CTkLabel(row2, text=f"IVA ({self.iva_rate*100:.0f}%):", font=("Arial", 13), text_color=COLORS["text_secondary"]).pack(side="left")
        ctk.CTkLabel(row2, text=f"${tax:.2f}", font=("Arial", 13, "bold"), text_color=COLORS["text_primary"]).pack(side="right")
        
        # Separador
        ctk.CTkFrame(totals_card, height=2, fg_color=COLORS["border"]).pack(fill="x", padx=20, pady=10)
        
        # Total USD
        row3 = ctk.CTkFrame(totals_card, fg_color="transparent")
        row3.pack(fill="x", padx=20, pady=8)
        ctk.CTkLabel(row3, text="TOTAL USD:", font=("Arial", 15, "bold"), text_color=COLORS["text_primary"]).pack(side="left")
        ctk.CTkLabel(row3, text=f"${total:.2f}", font=("Arial", 18, "bold"), text_color=COLORS["success"]).pack(side="right")
        
        # Total Bs con tasa visible en badge
        row4 = ctk.CTkFrame(totals_card, fg_color="transparent")
        row4.pack(fill="x", padx=20, pady=(5, 15))
        ctk.CTkLabel(row4, text="TOTAL Bs:", font=("Arial", 15, "bold"), text_color=COLORS["text_primary"]).pack(side="left")
        ctk.CTkLabel(row4, text=f"Bs. {total * self.exchange_rate:,.2f}", font=("Arial", 18, "bold"), text_color=COLORS["primary"]).pack(side="right")
        
        # Badge de tasa de cambio (visible y destacado)
        rate_badge = ctk.CTkFrame(
            totals_card, 
            fg_color=COLORS["warning"],
            corner_radius=20,
            height=36
        )
        rate_badge.pack(pady=(0, 15))
        rate_badge.pack_propagate(False)
        
        ctk.CTkLabel(
            rate_badge,
            text=f"  💱 Tasa: $1 = Bs. {self.exchange_rate:.2f}  ",
            font=("Arial", 12, "bold"),
            text_color=COLORS["text_light"]
        ).pack(expand=True, padx=15)
        
        # ══════════════════════════════════════════════════════════════
        # CARD: MÉTODO DE PAGO (Botones tipo card seleccionables)
        # ══════════════════════════════════════════════════════════════
        payment_card = ctk.CTkFrame(scroll, **CARD_STYLE)
        payment_card.pack(fill="x", padx=30, pady=(0, 15))
        
        ctk.CTkLabel(
            payment_card,
            text="Seleccionar Método de Pago",
            font=("Arial", 14, "bold"),
            text_color=COLORS["text_primary"]
        ).pack(pady=(15, 10))
        
        # Variable de método de pago
        payment_method = tk.StringVar(value="Efectivo")
        
        # Frame para los botones de método
        methods_container = ctk.CTkFrame(payment_card, fg_color="transparent")
        methods_container.pack(fill="x", padx=20, pady=(0, 20))
        
        # Botones de método de pago tipo card (4 métodos en 2 filas)
        payment_buttons = {}
        methods = [
            ("💵", "Efectivo"),
            ("💳", "Tarjeta"),
            ("🏦", "Transferencia"),
            ("📱", "Pagomóvil")
        ]

        def select_payment_method(method):
            payment_method.set(method)
            for m, btn in payment_buttons.items():
                if m == method:
                    btn.configure(
                        fg_color=COLORS["primary"],
                        border_color=COLORS["primary"],
                        text_color=COLORS["text_light"]
                    )
                else:
                    btn.configure(
                        fg_color=COLORS["bg_input"],
                        border_color=COLORS["border"],
                        text_color=COLORS["text_primary"]
                    )

        # Fila 1: Efectivo y Tarjeta
        row1_methods = ctk.CTkFrame(methods_container, fg_color="transparent")
        row1_methods.pack(fill="x", pady=(0, 6))
        # Fila 2: Transferencia y Pagomóvil
        row2_methods = ctk.CTkFrame(methods_container, fg_color="transparent")
        row2_methods.pack(fill="x")

        rows = [row1_methods, row1_methods, row2_methods, row2_methods]
        for (icon, method), row in zip(methods, rows):
            btn = ctk.CTkButton(
                row,
                text=f"{icon}\n{method}",
                command=lambda m=method: select_payment_method(m),
                height=72,
                corner_radius=12,
                border_width=2,
                fg_color=COLORS["primary"] if method == "Efectivo" else COLORS["bg_input"],
                border_color=COLORS["primary"] if method == "Efectivo" else COLORS["border"],
                text_color=COLORS["text_light"] if method == "Efectivo" else COLORS["text_primary"],
                hover_color=COLORS["primary_hover"],
                font=("Arial", 12, "bold")
            )
            btn.pack(side="left", padx=6, expand=True, fill="x")
            payment_buttons[method] = btn
        
        # ══════════════════════════════════════════════════════════════
        # BOTÓN COMPLETAR PAGO
        # ══════════════════════════════════════════════════════════════
        def complete_payment():
            # ── 1. VALIDAR STOCK DE PRODUCTOS ─────────────────────────
            faltantes_stock = []
            for item in self.current_invoice_items:
                for product in self.products:
                    if product["name"] == item["product"]:
                        if product.get("stock", 0) < item["quantity"]:
                            faltantes_stock.append(
                                f"{product['name']}: necesitas {item['quantity']}, "
                                f"disponible {product.get('stock', 0)}"
                            )
                        break

            if faltantes_stock:
                messagebox.showerror(
                    "Stock Insuficiente — Venta Cancelada",
                    "No se puede completar la venta por falta de stock:\n\n" +
                    "\n".join(f"  • {s}" for s in faltantes_stock) +
                    "\n\nAgrega stock antes de vender.",
                    parent=dialog
                )
                return

            # ── 2. VALIDAR INGREDIENTES ────────────────────────────────
            items_para_check = [
                {"product_id": p["id"], "product_name": item["product"], "quantity": item["quantity"]}
                for item in self.current_invoice_items
                for p in self.products
                if p["name"] == item["product"]
            ]
            faltantes_ing = db.check_ingredients_for_sale(items_para_check)

            if faltantes_ing:
                messagebox.showerror(
                    "Ingredientes Insuficientes — Venta Cancelada",
                    "No se puede completar la venta por falta de ingredientes:\n\n" +
                    "\n".join(f"  • {s}" for s in faltantes_ing) +
                    "\n\nAgrega ingredientes antes de vender.",
                    parent=dialog
                )
                return

            # ── 3. TODO OK: crear factura y descontar ─────────────────
            invoice = {
                "number": self.invoice_counter,
                "date": datetime.now().strftime("%d/%m/%Y %H:%M"),
                "client": client_name,
                "items": self.current_invoice_items.copy(),
                "subtotal": subtotal,
                "tax": tax,
                "total": total,
                "payment_method": payment_method.get(),
                "status": "Pagada"
            }

            for item in self.current_invoice_items:
                for product in self.products:
                    if product["name"] == item["product"]:
                        product["stock"] -= item["quantity"]
                        db.deduct_ingredients_from_sale(product["id"], item["quantity"])
                        break

            self.invoices.append(invoice)

            products_detail = "; ".join([f"{item['quantity']}x {item['product']}" for item in self.current_invoice_items])
            self.register_daily_sale(
                client_name=client_name,
                products_detail=products_detail,
                total=total,
                invoice_number=self.invoice_counter
            )

            self.save_data()
            self.refresh_inventory()
            self.refresh_pos_products()
            self.refresh_invoices()
            self.update_counters()

            self.load_ingredients()
            if hasattr(self, 'ingredients_tree'):
                self.refresh_ingredients()

            messagebox.showinfo("Pago Completado", f"Factura #{self.invoice_counter} procesada exitosamente", parent=dialog)
            dialog.destroy()
            self.create_new_invoice()
        
        ctk.CTkButton(
            scroll,
            text="✅ COMPLETAR PAGO",
            command=complete_payment,
            corner_radius=8,
            fg_color=COLORS["success"],
            hover_color=COLORS["success_hover"],
            text_color=COLORS["text_light"],
            height=54,
            width=320,
            font=("Arial", 15, "bold")
        ).pack(pady=24)

    def open_exchange_rate_dialog(self):
        """Abrir diálogo para cambiar tasa de cambio"""
        dialog = ctk.CTkToplevel(self)
        dialog.title("Configurar Tasa de Cambio")
        dialog.geometry("500x400")  # Aumentado de 450x300 a 500x400
        dialog.transient(self)
        dialog.grab_set()
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (500 // 2)
        y = (dialog.winfo_screenheight() // 2) - (400 // 2)
        dialog.geometry(f"500x400+{x}+{y}")
        dialog.configure(fg_color=COLORS["bg_main"])
        
        # Header con color primario
        header = ctk.CTkFrame(dialog, fg_color=COLORS["warning"], corner_radius=0, height=70)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(
            header, 
            text="💱 TASA DE CAMBIO", 
            font=("Arial", 18, "bold"),
            text_color=COLORS["text_light"]
        ).pack(expand=True)
        
        # Información actual
        info_card = ctk.CTkFrame(dialog, **CARD_STYLE)
        info_card.pack(fill="x", padx=30, pady=20)
        
        ctk.CTkLabel(
            info_card,
            text=f"Tasa actual: $1 = Bs. {self.exchange_rate:.2f}",
            font=("Arial", 13, "bold"),
            text_color=COLORS["text_secondary"]
        ).pack(pady=15)
        
        # Entrada para nueva tasa
        input_card = ctk.CTkFrame(dialog, **CARD_STYLE)
        input_card.pack(fill="x", padx=30, pady=(0, 20))
        
        ctk.CTkLabel(
            input_card, 
            text="Nueva tasa (1 USD = ? Bs):", 
            font=("Arial", 13, "bold"),
            text_color=COLORS["text_primary"]
        ).pack(pady=(15, 5))
        
        exchange_entry = ctk.CTkEntry(
            input_card, 
            width=200, 
            height=38,
            font=("Arial", 14),
            placeholder_text="Ejemplo: 42.50",
            corner_radius=8,
            border_width=1,
            border_color=COLORS["border"],
            fg_color=COLORS["bg_input"],
            text_color=COLORS["text_primary"]
        )
        exchange_entry.insert(0, f"{self.exchange_rate:.2f}")
        exchange_entry.pack(pady=(5, 15))
        exchange_entry.focus()
        
        def save_rate():
            try:
                new_rate = float(exchange_entry.get())
                if new_rate <= 0:
                    messagebox.showerror("Error", "La tasa debe ser mayor a 0", parent=dialog)
                    return
                
                self.exchange_rate = new_rate
                self.save_data()
                self.refresh_invoice_tree()  # Actualizar cálculos en factura actual
                
                messagebox.showinfo(
                    "Tasa Actualizada", 
                    f"Nueva tasa de cambio:\n$1 = Bs. {new_rate:.2f}",
                    parent=dialog
                )
                dialog.destroy()
            except ValueError:
                messagebox.showerror("Error", "Ingrese un número válido", parent=dialog)
        
        ctk.CTkButton(
            dialog, 
            text="💾 GUARDAR TASA", 
            command=save_rate,
            corner_radius=8,
            fg_color=COLORS["success"],
            hover_color=COLORS["success_hover"],
            text_color=COLORS["text_light"],
            font=("Arial", 14, "bold"),
            height=45, 
            width=220
        ).pack(pady=20)

    def open_product_details_dialog(self):
        """Mostrar detalles del producto seleccionado"""
        selection = self.inventory_tree.selection()
        if not selection:
            messagebox.showwarning("Sin selección", "Selecciona un producto para ver sus detalles")
            return

        product_id = int(self.inventory_tree.item(selection[0])["values"][0])
        product = next((p for p in self.products if p["id"] == product_id), None)
        if not product:
            return

        dialog = ctk.CTkToplevel(self)
        dialog.title("🔍 Detalles del Producto")
        dialog.resizable(False, False)
        dialog.transient(self)
        dialog.grab_set()
        dialog.configure(fg_color=COLORS["bg_main"])
        dialog.update_idletasks()
        w, h = 480, 420
        x = (dialog.winfo_screenwidth() // 2) - (w // 2)
        y = (dialog.winfo_screenheight() // 2) - (h // 2)
        dialog.geometry(f"{w}x{h}+{x}+{y}")

        # Header
        header = ctk.CTkFrame(dialog, fg_color=COLORS["info"], corner_radius=0, height=60)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text="🔍 Detalles del Producto",
                     font=("Arial", 16, "bold"), text_color="#FFFFFF").pack(expand=True)

        # Card de datos básicos
        card = ctk.CTkFrame(dialog, fg_color=COLORS["bg_card"], corner_radius=10)
        card.pack(fill="x", padx=25, pady=(18, 10))

        fields = [
            ("ID",      str(product["id"])),
            ("Nombre",  product["name"]),
            ("Precio",  f"${product['price']:.2f}"),
            ("Stock",   str(product["stock"])),
        ]
        for label, value in fields:
            row = ctk.CTkFrame(card, fg_color="transparent")
            row.pack(fill="x", padx=16, pady=5)
            ctk.CTkLabel(row, text=f"{label}:", font=("Arial", 12, "bold"),
                         text_color=COLORS["text_secondary"], width=80, anchor="w").pack(side="left")
            ctk.CTkLabel(row, text=value, font=("Arial", 12),
                         text_color=COLORS["text_primary"]).pack(side="left", padx=8)

        # Card de ingredientes
        ing_label_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        ing_label_frame.pack(fill="x", padx=25, pady=(4, 0))
        ctk.CTkLabel(ing_label_frame, text="Ingredientes de la receta:",
                     font=("Arial", 12, "bold"), text_color=COLORS["secondary_dark"]).pack(anchor="w")

        ing_frame = ctk.CTkFrame(dialog, fg_color=COLORS["bg_card"], corner_radius=10)
        ing_frame.pack(fill="both", expand=True, padx=25, pady=(4, 18))

        recipe = db.get_recipe(product_id) or []
        if recipe:
            cols = ("Ingrediente", "Cantidad")
            ing_tree_frame = ctk.CTkFrame(ing_frame, fg_color="transparent")
            ing_tree_frame.pack(fill="both", expand=True, padx=8, pady=8)
            ing_tree = ttk.Treeview(ing_tree_frame, columns=cols, show="headings", height=6)
            for c in cols:
                ing_tree.heading(c, text=c, anchor="w")
                ing_tree.column(c, stretch=True, anchor="w")
            ing_vsb = ttk.Scrollbar(ing_tree_frame, orient="vertical", command=ing_tree.yview)
            ing_tree.configure(yscrollcommand=ing_vsb.set)
            ing_tree.grid(row=0, column=0, sticky="nsew")
            ing_vsb.grid(row=0, column=1, sticky="ns")
            ing_tree_frame.grid_rowconfigure(0, weight=1)
            ing_tree_frame.grid_columnconfigure(0, weight=1)
            for r in recipe:
                ing_tree.insert("", "end", values=(
                    r.get("name", r.get("ingredient_id", "?")),
                    r.get("quantity", 1)
                ))
        else:
            ctk.CTkLabel(ing_frame, text="Este producto no tiene ingredientes asignados.",
                         font=("Arial", 11), text_color=COLORS["text_secondary"]).pack(expand=True)

        ctk.CTkButton(dialog, text="Cerrar", command=dialog.destroy,
                      width=120, height=36, font=("Arial", 12, "bold"),
                      fg_color=COLORS["secondary_dark"], hover_color=COLORS["secondary_hover"],
                      text_color=COLORS["text_light"], corner_radius=8).pack(pady=(0, 16))

    def open_new_product_dialog(self):
        """Agregar producto — solo nombre, precio, stock e ingredientes"""
        dialog = ctk.CTkToplevel(self)
        dialog.title("Nuevo Producto")
        dialog.geometry("580x620")
        dialog.transient(self)
        dialog.grab_set()
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (580 // 2)
        y = (dialog.winfo_screenheight() // 2) - (620 // 2)
        dialog.geometry(f"580x620+{x}+{y}")
        dialog.configure(fg_color=COLORS["bg_main"])

        header = ctk.CTkFrame(dialog, fg_color=COLORS["primary"], corner_radius=0, height=62)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text="📦 Nuevo Producto", font=("Arial", 16, "bold"), text_color=COLORS["text_light"]).pack(expand=True)

        # ── Campos básicos ──────────────────────────────────────────────
        basic = ctk.CTkFrame(dialog, fg_color=COLORS["bg_card"], corner_radius=10)
        basic.pack(fill="x", padx=20, pady=(12, 5))

        row0 = ctk.CTkFrame(basic, fg_color="transparent")
        row0.pack(fill="x", padx=15, pady=(12, 4))
        ctk.CTkLabel(row0, text="Nombre del producto:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=150, anchor="w").pack(side="left")
        name_entry = ctk.CTkEntry(row0, width=300, height=34, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        name_entry.pack(side="left")
        name_entry.focus()

        row1 = ctk.CTkFrame(basic, fg_color="transparent")
        row1.pack(fill="x", padx=15, pady=4)
        ctk.CTkLabel(row1, text="Precio de venta ($):", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=150, anchor="w").pack(side="left")
        price_entry = ctk.CTkEntry(row1, width=300, height=34, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        price_entry.insert(0, "0.00")
        price_entry.pack(side="left")

        row2 = ctk.CTkFrame(basic, fg_color="transparent")
        row2.pack(fill="x", padx=15, pady=(4, 12))
        ctk.CTkLabel(row2, text="Stock inicial:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=150, anchor="w").pack(side="left")
        stock_entry = ctk.CTkEntry(row2, width=300, height=34, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        stock_entry.insert(0, "0")
        stock_entry.pack(side="left")

        # ── Ingredientes de la receta ────────────────────────────────────
        ctk.CTkLabel(dialog, text="Ingredientes necesarios (receta):", font=("Arial", 11, "bold")).pack(anchor="w", padx=20, pady=(10, 4))

        recipe_outer = ctk.CTkFrame(dialog)
        recipe_outer.pack(fill="both", expand=True, padx=20, pady=(0, 8))

        # Lista de ingredientes añadidos a la receta
        recipe_items = []   # [{"ingredient_id", "name", "qty"}]

        # Fila para añadir ingrediente
        add_row = ctk.CTkFrame(recipe_outer, fg_color="transparent")
        add_row.pack(fill="x", pady=(6, 4))

        ingredient_names = [i["name"] for i in self.ingredients] if self.ingredients else ["(sin ingredientes)"]
        ing_var = tk.StringVar()
        ing_combo = ttk.Combobox(add_row, textvariable=ing_var, values=ingredient_names,
                                  state="readonly", width=22, font=("Arial", 10))
        ing_combo.pack(side="left", padx=(4, 6))
        if ingredient_names:
            ing_combo.set(ingredient_names[0])

        ctk.CTkLabel(add_row, text="Cantidad:").pack(side="left")
        qty_entry = ctk.CTkEntry(add_row, width=80, height=28)
        qty_entry.insert(0, "1")
        qty_entry.pack(side="left", padx=6)

        # Tabla de receta
        rec_cols = ("Ingrediente", "Cantidad")
        recipe_tree_frame = ctk.CTkFrame(recipe_outer, fg_color="transparent")
        recipe_tree_frame.pack(fill="both", expand=True, pady=4)
        recipe_tree = ttk.Treeview(recipe_tree_frame, columns=rec_cols, show="headings", height=5)
        for c in rec_cols:
            recipe_tree.heading(c, text=c, anchor="center")
            recipe_tree.column(c, stretch=True, anchor="center")
        rec_vsb = ttk.Scrollbar(recipe_tree_frame, orient="vertical", command=recipe_tree.yview)
        recipe_tree.configure(yscrollcommand=rec_vsb.set)
        recipe_tree.grid(row=0, column=0, sticky="nsew")
        rec_vsb.grid(row=0, column=1, sticky="ns")
        recipe_tree_frame.grid_rowconfigure(0, weight=1)
        recipe_tree_frame.grid_columnconfigure(0, weight=1)

        def add_to_recipe():
            ing_name = ing_var.get()
            try:
                qty = float(qty_entry.get())
            except ValueError:
                messagebox.showerror("Error", "Cantidad inválida", parent=dialog); return
            if not ing_name or ing_name == "(sin ingredientes)":
                messagebox.showerror("Error", "Selecciona un ingrediente", parent=dialog); return

            # Buscar id
            ing_id = next((i["id"] for i in self.ingredients if i["name"] == ing_name), None)
            # Actualizar si ya existe
            for item in recipe_items:
                if item["name"] == ing_name:
                    item["qty"] = qty
                    break
            else:
                recipe_items.append({"ingredient_id": ing_id, "name": ing_name, "qty": qty})
            # Refrescar árbol
            for row in recipe_tree.get_children():
                recipe_tree.delete(row)
            for item in recipe_items:
                recipe_tree.insert("", "end", values=(item["name"], item["qty"]))

        def remove_from_recipe():
            sel = recipe_tree.selection()
            if not sel: return
            name_sel = recipe_tree.item(sel[0])["values"][0]
            recipe_items[:] = [i for i in recipe_items if i["name"] != name_sel]
            recipe_tree.delete(sel[0])

        btn_row = ctk.CTkFrame(recipe_outer, fg_color="transparent")
        btn_row.pack(fill="x")
        ctk.CTkButton(btn_row, text="Agregar", command=add_to_recipe,
                      height=30, width=120, font=("Arial", 10, "bold"),
                      fg_color=COLORS["success"], hover_color=COLORS["success_hover"],
                      text_color=COLORS["text_light"], corner_radius=8).pack(side="left", padx=4)
        ctk.CTkButton(btn_row, text="🗑 Quitar seleccionado", command=remove_from_recipe,
                      height=30, width=170, font=("Arial", 10, "bold"),
                      fg_color=COLORS["secondary"], hover_color=COLORS["secondary_hover"],
                      text_color=COLORS["text_light"], corner_radius=8).pack(side="left", padx=4)

        # ── Guardar ─────────────────────────────────────────────────────
        def save_product():
            nombre = name_entry.get().strip()
            if not nombre:
                messagebox.showerror("Error", "El nombre es obligatorio", parent=dialog); return
            try:
                price = float(price_entry.get() or 0)
                stock = int(stock_entry.get() or 0)
            except ValueError:
                messagebox.showerror("Error", "Precio o stock inválido", parent=dialog); return

            new_id = max((p.get("id", 0) for p in self.products), default=0) + 1
            product = {
                "id": new_id, "name": nombre, "code": "", "category": "",
                "price": price, "purchase_price": 0,
                "stock": stock,
                "location": "", "supplier": "", "notes": "",
                "recipe": recipe_items.copy()
            }
            # Guardar receta en db
            if recipe_items:
                db.save_recipe(new_id, recipe_items)

            self.products.append(product)
            self.save_data()
            self.refresh_inventory()
            self.refresh_pos_products()
            self.update_counters()
            messagebox.showinfo("Éxito", f"Producto '{nombre}' registrado correctamente", parent=dialog)
            dialog.destroy()

        btn_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        btn_frame.pack(pady=10)
        ctk.CTkButton(btn_frame, text="💾 Guardar",  command=save_product,    height=40, font=("Arial", 12, "bold"), **BUTTON_SUCCESS,width=140).pack(side="left", padx=8)
        ctk.CTkButton(btn_frame, text="❌ Cancelar", command=dialog.destroy,  height=36, font=("Arial", 11, "bold"), **BUTTON_SECONDARY,width=140).pack(side="left", padx=8)


    def open_edit_product_dialog(self):
        """Editar producto — nombre, precio, stock e ingredientes — solo admin"""
        if self.current_role != "admin":
            messagebox.showerror("Acceso denegado", "Solo el administrador puede editar productos")
            return
        selection = self.inventory_tree.selection()
        if not selection:
            messagebox.showwarning("Sin selección", "Seleccione un producto para editar"); return

        item = self.inventory_tree.item(selection[0])
        product_id = int(item["values"][0])
        product = next((p for p in self.products if p["id"] == product_id), None)
        if not product:
            messagebox.showerror("Error", "Producto no encontrado"); return


        dialog = ctk.CTkToplevel(self)
        dialog.title("Editar Producto")
        dialog.geometry("580x620")
        dialog.transient(self)
        dialog.grab_set()
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (580 // 2)
        y = (dialog.winfo_screenheight() // 2) - (620 // 2)
        dialog.geometry(f"580x620+{x}+{y}")
        dialog.configure(fg_color=COLORS["bg_main"])

        header = ctk.CTkFrame(dialog, fg_color=COLORS["primary"], corner_radius=0, height=62)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text="✏️ Editar Producto", font=("Arial", 16, "bold"), text_color=COLORS["text_light"]).pack(expand=True)

        # ── Campos básicos ──────────────────────────────────────────────
        basic = ctk.CTkFrame(dialog, fg_color=COLORS["bg_card"], corner_radius=10)
        basic.pack(fill="x", padx=20, pady=(12, 5))

        row0 = ctk.CTkFrame(basic, fg_color="transparent")
        row0.pack(fill="x", padx=15, pady=(12, 4))
        ctk.CTkLabel(row0, text="Nombre del producto:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=150, anchor="w").pack(side="left")
        name_entry = ctk.CTkEntry(row0, width=300, height=34, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        name_entry.insert(0, product["name"])
        name_entry.pack(side="left")

        row1 = ctk.CTkFrame(basic, fg_color="transparent")
        row1.pack(fill="x", padx=15, pady=4)
        ctk.CTkLabel(row1, text="Precio de venta ($):", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=150, anchor="w").pack(side="left")
        price_entry = ctk.CTkEntry(row1, width=300, height=34, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        price_entry.insert(0, str(product.get("price", 0)))
        price_entry.pack(side="left")

        row2 = ctk.CTkFrame(basic, fg_color="transparent")
        row2.pack(fill="x", padx=15, pady=(4, 12))
        ctk.CTkLabel(row2, text="Stock actual:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=150, anchor="w").pack(side="left")
        stock_entry = ctk.CTkEntry(row2, width=300, height=34, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        stock_entry.insert(0, str(product.get("stock", 0)))
        stock_entry.pack(side="left")

        # ── Ingredientes de la receta ────────────────────────────────────
        ctk.CTkLabel(dialog, text="Ingredientes necesarios (receta):", font=("Arial", 11, "bold")).pack(anchor="w", padx=20, pady=(10, 4))

        recipe_outer = ctk.CTkFrame(dialog)
        recipe_outer.pack(fill="both", expand=True, padx=20, pady=(0, 8))

        # Cargar receta existente
        existing_recipe = db.get_recipe(product_id) or []
        recipe_items = []
        for r in existing_recipe:
            ing = next((i for i in self.ingredients if i["id"] == r.get("ingredient_id")), None)
            if ing:
                recipe_items.append({"ingredient_id": ing["id"], "name": ing["name"], "qty": r.get("quantity", 1)})

        add_row = ctk.CTkFrame(recipe_outer, fg_color="transparent")
        add_row.pack(fill="x", pady=(6, 4))

        ingredient_names = [i["name"] for i in self.ingredients] if self.ingredients else ["(sin ingredientes)"]
        ing_var = tk.StringVar()
        ing_combo = ttk.Combobox(add_row, textvariable=ing_var, values=ingredient_names,
                                  state="readonly", width=22, font=("Arial", 10))
        ing_combo.pack(side="left", padx=(4, 6))
        if ingredient_names:
            ing_combo.set(ingredient_names[0])

        ctk.CTkLabel(add_row, text="Cantidad:").pack(side="left")
        qty_entry = ctk.CTkEntry(add_row, width=80, height=28)
        qty_entry.insert(0, "1")
        qty_entry.pack(side="left", padx=6)

        rec_cols = ("Ingrediente", "Cantidad")
        edit_recipe_frame = ctk.CTkFrame(recipe_outer, fg_color="transparent")
        edit_recipe_frame.pack(fill="both", expand=True, pady=4)
        recipe_tree = ttk.Treeview(edit_recipe_frame, columns=rec_cols, show="headings", height=5)
        for c in rec_cols:
            recipe_tree.heading(c, text=c, anchor="center")
            recipe_tree.column(c, stretch=True, anchor="center")
        edit_rec_vsb = ttk.Scrollbar(edit_recipe_frame, orient="vertical", command=recipe_tree.yview)
        recipe_tree.configure(yscrollcommand=edit_rec_vsb.set)
        recipe_tree.grid(row=0, column=0, sticky="nsew")
        edit_rec_vsb.grid(row=0, column=1, sticky="ns")
        edit_recipe_frame.grid_rowconfigure(0, weight=1)
        edit_recipe_frame.grid_columnconfigure(0, weight=1)

        # Poblar con receta existente
        for item in recipe_items:
            recipe_tree.insert("", "end", values=(item["name"], item["qty"]))

        def add_to_recipe():
            ing_name = ing_var.get()
            try: qty = float(qty_entry.get())
            except ValueError:
                messagebox.showerror("Error", "Cantidad inválida", parent=dialog); return
            if not ing_name or ing_name == "(sin ingredientes)": return
            ing_id = next((i["id"] for i in self.ingredients if i["name"] == ing_name), None)
            for ri in recipe_items:
                if ri["name"] == ing_name:
                    ri["qty"] = qty; break
            else:
                recipe_items.append({"ingredient_id": ing_id, "name": ing_name, "qty": qty})
            for row in recipe_tree.get_children(): recipe_tree.delete(row)
            for ri in recipe_items:
                recipe_tree.insert("", "end", values=(ri["name"], ri["qty"]))

        def remove_from_recipe():
            sel = recipe_tree.selection()
            if not sel: return
            name_sel = recipe_tree.item(sel[0])["values"][0]
            recipe_items[:] = [i for i in recipe_items if i["name"] != name_sel]
            recipe_tree.delete(sel[0])

        btn_row = ctk.CTkFrame(recipe_outer, fg_color="transparent")
        btn_row.pack(fill="x")
        ctk.CTkButton(btn_row, text="Agregar", command=add_to_recipe,
                      height=30, width=120, font=("Arial", 10, "bold"),
                      fg_color=COLORS["success"], hover_color=COLORS["success_hover"],
                      text_color=COLORS["text_light"], corner_radius=8).pack(side="left", padx=4)
        ctk.CTkButton(btn_row, text="🗑 Quitar seleccionado", command=remove_from_recipe,
                      height=30, width=170, font=("Arial", 10, "bold"),
                      fg_color=COLORS["danger"], hover_color=COLORS["danger_hover"],
                      text_color=COLORS["text_light"], corner_radius=8).pack(side="left", padx=4)

        def update_product():
            nombre = name_entry.get().strip()
            if not nombre:
                messagebox.showerror("Error", "El nombre es obligatorio", parent=dialog); return
            try:
                price = float(price_entry.get() or 0)
                stock = int(stock_entry.get() or 0)
            except ValueError:
                messagebox.showerror("Error", "Precio o stock inválido", parent=dialog); return

            product["name"]  = nombre
            product["price"] = price
            product["stock"] = stock
            if recipe_items:
                db.save_recipe(product_id, recipe_items)

            self.save_data()
            self.refresh_inventory()
            self.refresh_pos_products()
            messagebox.showinfo("Éxito", "Producto actualizado correctamente", parent=dialog)
            dialog.destroy()

        btn_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        btn_frame.pack(pady=10)
        ctk.CTkButton(btn_frame, text="💾 Actualizar", command=update_product,   height=40, font=("Arial", 12, "bold"), **BUTTON_SUCCESS,width=140).pack(side="left", padx=8)
        ctk.CTkButton(btn_frame, text="❌ Cancelar",   command=dialog.destroy,   height=36, font=("Arial", 11, "bold"), **BUTTON_SECONDARY,width=140).pack(side="left", padx=8)


    def delete_product(self):
        """Eliminar producto seleccionado — solo admin"""
        if self.current_role != "admin":
            messagebox.showerror("Acceso denegado", "Solo el administrador puede eliminar productos")
            return
        selection = self.inventory_tree.selection()
        if not selection:
            messagebox.showwarning("Sin selección", "Seleccione un producto para eliminar")
            return
        
        item = self.inventory_tree.item(selection[0])
        product_name = item["values"][2]
        
        confirm = messagebox.askyesno(
            "Confirmar Eliminación",
            f"¿Está seguro de eliminar el producto '{product_name}'?\n\nEsta acción no se puede deshacer.",
            icon="warning"
        )
        
        if confirm:
            product_id = int(item["values"][0])
            self.products = [p for p in self.products if p["id"] != product_id]
            self.save_data()
            self.refresh_inventory()
            self.refresh_pos_products()
            self.update_counters()
            messagebox.showinfo("Éxito", "Producto eliminado correctamente")

    def open_new_client_quick(self):
        """Abrir diálogo rápido para crear cliente desde punto de venta"""
        dialog = ctk.CTkToplevel(self)
        dialog.title("Registrar Nuevo Cliente")
        dialog.geometry("440x340")
        dialog.transient(self)
        dialog.grab_set()
        dialog.configure(fg_color=COLORS["bg_main"])
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (440 // 2)
        y = (dialog.winfo_screenheight() // 2) - (340 // 2)
        dialog.geometry(f"440x340+{x}+{y}")

        header = ctk.CTkFrame(dialog, fg_color=COLORS["success"], corner_radius=0, height=62)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text="👤 Registrar Nuevo Cliente", font=("Arial", 16, "bold"), text_color=COLORS["text_light"]).pack(expand=True)

        fields_frame = ctk.CTkFrame(dialog, fg_color=COLORS["bg_card"], corner_radius=10)
        fields_frame.pack(fill="both", expand=True, padx=20, pady=12)

        row0 = ctk.CTkFrame(fields_frame, fg_color="transparent")
        row0.pack(fill="x", padx=15, pady=(15, 5))
        ctk.CTkLabel(row0, text="Nombre:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=130, anchor="w").pack(side="left")
        name_entry = ctk.CTkEntry(row0, width=250, height=36, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        name_entry.pack(side="left")
        name_entry.focus()

        row1 = ctk.CTkFrame(fields_frame, fg_color="transparent")
        row1.pack(fill="x", padx=15, pady=5)
        ctk.CTkLabel(row1, text="Cédula:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=130, anchor="w").pack(side="left")
        cedula_entry = ctk.CTkEntry(row1, width=250, height=36, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        cedula_entry.pack(side="left")

        row2 = ctk.CTkFrame(fields_frame, fg_color="transparent")
        row2.pack(fill="x", padx=15, pady=(5, 15))
        ctk.CTkLabel(row2, text="Teléfono (opc.):", font=("Arial", 11), text_color=COLORS["text_secondary"], width=130, anchor="w").pack(side="left")
        phone_entry = ctk.CTkEntry(row2, width=250, height=36, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        phone_entry.pack(side="left")

        def save_quick_client():
            nombre  = name_entry.get().strip()
            cedula  = cedula_entry.get().strip()
            telefono = phone_entry.get().strip()
            
            if not nombre:
                messagebox.showerror("Error", "El nombre es obligatorio", parent=dialog)
                return
            if not cedula:
                messagebox.showerror("Error", "La cédula es obligatoria", parent=dialog)
                return
            
            # Verificar que no exista ya
            for client in self.clients:
                if client["name"].lower() == nombre.lower():
                    messagebox.showwarning("Cliente Existente", f"El cliente '{nombre}' ya existe", parent=dialog)
                    return
            
            new_id = max([c.get("id", 0) for c in self.clients]) + 1 if self.clients else 1
            
            new_client = {
                "id": new_id,
                "name": nombre,
                "type": "Público",
                "phone": telefono if telefono else "",
                "email": "",
                "rfc": cedula
            }
            
            self.clients.append(new_client)
            self.save_data()
            
            self.refresh_client_list()
            self.refresh_clients()
            self.client_var.set(nombre)
            
            messagebox.showinfo("Cliente Registrado", f"Cliente '{nombre}' registrado exitosamente", parent=dialog)
            dialog.destroy()
        

        # Botones
        button_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        button_frame.pack(pady=12)
        
        ctk.CTkButton(
            button_frame,
            text="💾 Guardar",
            command=save_quick_client,
            width=130,
            **BUTTON_SUCCESS
        ).pack(side="left", padx=5)
        
        ctk.CTkButton(
            button_frame,
            text="❌ Cancelar",
            command=dialog.destroy,
            width=130,
            **BUTTON_SECONDARY
        ).pack(side="left", padx=5)
    

    def refresh_client_list(self):
        """Refrescar lista de clientes en el combobox"""
        if hasattr(self, 'client_combobox'):
            current = self.client_var.get()
            self.client_combobox['values'] = [c["name"] for c in self.clients]
            # Mantener selección si aún existe
            if current in [c["name"] for c in self.clients]:
                self.client_var.set(current)
            else:
                self.client_var.set("Cliente General")
    
    def open_new_client_dialog(self):
        """Abrir diálogo para nuevo cliente"""
        dialog = ctk.CTkToplevel(self)
        dialog.title("Nuevo Cliente")
        dialog.geometry("480x360")
        dialog.transient(self)
        dialog.grab_set()
        dialog.configure(fg_color=COLORS["bg_main"])
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (480 // 2)
        y = (dialog.winfo_screenheight() // 2) - (360 // 2)
        dialog.geometry(f"480x360+{x}+{y}")

        header = ctk.CTkFrame(dialog, fg_color=COLORS["primary"], corner_radius=0, height=62)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text="👤 Registrar Nuevo Cliente", font=("Arial", 16, "bold"), text_color=COLORS["text_light"]).pack(expand=True)

        fields_frame = ctk.CTkFrame(dialog, fg_color=COLORS["bg_card"], corner_radius=10)
        fields_frame.pack(fill="both", expand=True, padx=20, pady=12)

        row0 = ctk.CTkFrame(fields_frame, fg_color="transparent")
        row0.pack(fill="x", padx=15, pady=(15, 5))
        ctk.CTkLabel(row0, text="Nombre:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=130, anchor="w").pack(side="left")
        name_entry = ctk.CTkEntry(row0, width=280, height=36, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        name_entry.pack(side="left")
        name_entry.focus()

        row1 = ctk.CTkFrame(fields_frame, fg_color="transparent")
        row1.pack(fill="x", padx=15, pady=5)
        ctk.CTkLabel(row1, text="Cédula:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=130, anchor="w").pack(side="left")
        cedula_entry = ctk.CTkEntry(row1, width=280, height=36, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        cedula_entry.pack(side="left")

        row2 = ctk.CTkFrame(fields_frame, fg_color="transparent")
        row2.pack(fill="x", padx=15, pady=(5, 15))
        ctk.CTkLabel(row2, text="Teléfono (opc.):", font=("Arial", 11), text_color=COLORS["text_secondary"], width=130, anchor="w").pack(side="left")
        phone_entry = ctk.CTkEntry(row2, width=280, height=36, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"], placeholder_text="Opcional")
        phone_entry.pack(side="left")

        def save_client():
            nombre   = name_entry.get().strip()
            cedula   = cedula_entry.get().strip()
            telefono = phone_entry.get().strip()
            
            if not nombre:
                messagebox.showerror("Error", "El nombre es obligatorio", parent=dialog)
                return
            if not cedula:
                messagebox.showerror("Error", "La cédula es obligatoria", parent=dialog)
                return
            
            if any(c["name"].lower() == nombre.lower() for c in self.clients):
                messagebox.showwarning("Cliente Existente", f"Ya existe un cliente llamado '{nombre}'", parent=dialog)
                return
            
            new_client = {
                "id":    max((c.get("id", 0) for c in self.clients), default=0) + 1,
                "name":  nombre,
                "type":  "Público",
                "phone": telefono,
                "email": "", "rfc": cedula, "address": "",
                "city":  "", "state": "", "postal_code": "", "notes": ""
            }
            
            self.clients.append(new_client)
            self.save_data()
            self.refresh_clients()
            self.refresh_client_list()
            self.update_counters()
            messagebox.showinfo("Éxito", f"Cliente '{nombre}' registrado correctamente", parent=dialog)
            dialog.destroy()
        

        # Botones
        btn_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        btn_frame.pack(pady=15)
        ctk.CTkButton(btn_frame, text="💾 Guardar", command=save_client, height=40, font=("Arial", 12, "bold"), **BUTTON_SUCCESS,width=150).pack(side="left", padx=8)
        ctk.CTkButton(btn_frame, text="❌ Cancelar", command=dialog.destroy, height=36, font=("Arial", 11, "bold"), **BUTTON_SECONDARY,width=150).pack(side="left", padx=8)


    def open_edit_client_dialog(self):
        """Abrir diálogo para editar cliente (simplificado)"""
        selection = self.clients_tree.selection()
        if not selection:
            messagebox.showwarning("Sin selección", "Seleccione un cliente para editar")
            return

        item = self.clients_tree.item(selection[0])
        client_id = int(item["values"][0])

        client = next((c for c in self.clients if c["id"] == client_id), None)
        if not client:
            messagebox.showerror("Error", "Cliente no encontrado")
            return

        dialog = ctk.CTkToplevel(self)
        dialog.title("Editar Cliente")
        dialog.geometry("460x340")
        dialog.transient(self)
        dialog.grab_set()
        dialog.configure(fg_color=COLORS["bg_main"])
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (460 // 2)
        y = (dialog.winfo_screenheight() // 2) - (340 // 2)
        dialog.geometry(f"460x340+{x}+{y}")

        header = ctk.CTkFrame(dialog, fg_color=COLORS["primary"], corner_radius=0, height=62)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text="✏️ Editar Cliente", font=("Arial", 16, "bold"), text_color=COLORS["text_light"]).pack(expand=True)

        fields_frame = ctk.CTkFrame(dialog, fg_color=COLORS["bg_card"], corner_radius=10)
        fields_frame.pack(fill="both", expand=True, padx=20, pady=12)

        row0 = ctk.CTkFrame(fields_frame, fg_color="transparent")
        row0.pack(fill="x", padx=15, pady=(15, 5))
        ctk.CTkLabel(row0, text="Nombre:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=140, anchor="w").pack(side="left")
        name_entry = ctk.CTkEntry(row0, width=260, height=36, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        name_entry.insert(0, client["name"])
        name_entry.pack(side="left")
        name_entry.focus()

        row1 = ctk.CTkFrame(fields_frame, fg_color="transparent")
        row1.pack(fill="x", padx=15, pady=5)
        ctk.CTkLabel(row1, text="Cédula:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=140, anchor="w").pack(side="left")
        cedula_entry = ctk.CTkEntry(row1, width=260, height=36, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        cedula_entry.insert(0, client.get("rfc", ""))
        cedula_entry.pack(side="left")

        row2 = ctk.CTkFrame(fields_frame, fg_color="transparent")
        row2.pack(fill="x", padx=15, pady=(5, 15))
        ctk.CTkLabel(row2, text="Teléfono (opc.):", font=("Arial", 11), text_color=COLORS["text_secondary"], width=140, anchor="w").pack(side="left")
        phone_entry = ctk.CTkEntry(row2, width=260, height=36, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        phone_entry.insert(0, client.get("phone", ""))
        phone_entry.pack(side="left")

        def update_client():
            nombre_new  = name_entry.get().strip()
            cedula_new  = cedula_entry.get().strip()
            telefono_new = phone_entry.get().strip()

            if not nombre_new:
                messagebox.showerror("Error", "El nombre es obligatorio", parent=dialog)
                return
            if not cedula_new:
                messagebox.showerror("Error", "La cédula es obligatoria", parent=dialog)
                return

            client["name"]  = nombre_new
            client["phone"] = telefono_new
            client["rfc"]   = cedula_new

            self.save_data()
            self.refresh_clients()
            self.refresh_client_list()
            messagebox.showinfo("Éxito", "Cliente actualizado correctamente", parent=dialog)
            dialog.destroy()


        btn_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        btn_frame.pack(pady=15)
        ctk.CTkButton(btn_frame, text="💾 Actualizar", command=update_client,    height=40, font=("Arial", 12, "bold"), **BUTTON_SUCCESS,width=140).pack(side="left", padx=8)
        ctk.CTkButton(btn_frame, text="❌ Cancelar",   command=dialog.destroy,   height=36, font=("Arial", 11, "bold"), **BUTTON_SECONDARY,width=140).pack(side="left", padx=8)


    def delete_client(self):
        """Eliminar cliente seleccionado — solo admin"""
        if self.current_role != "admin":
            messagebox.showerror("Acceso denegado", "Solo el administrador puede eliminar clientes")
            return
        selection = self.clients_tree.selection()
        if not selection:
            messagebox.showwarning("Sin selección", "Seleccione un cliente para eliminar")
            return
        
        item = self.clients_tree.item(selection[0])
        client_name = item["values"][1]
        
        confirm = messagebox.askyesno(
            "Confirmar Eliminación",
            f"¿Está seguro de eliminar el cliente '{client_name}'?\n\nEsta acción no se puede deshacer.",
            icon="warning"
        )
        
        if confirm:
            client_id = int(item["values"][0])
            self.clients = [c for c in self.clients if c["id"] != client_id]
            self.save_data()
            self.refresh_clients()
            self.update_client_combobox()
            self.update_counters()
            messagebox.showinfo("Éxito", "Cliente eliminado correctamente")

    def add_client_from_pos(self):
        """Agregar cliente rápido desde el POS"""
        dialog = ctk.CTkToplevel(self)
        dialog.title("Nuevo Cliente Rápido")
        dialog.geometry("400x300")
        dialog.transient(self)
        dialog.grab_set()
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (400 // 2)
        y = (dialog.winfo_screenheight() // 2) - (300 // 2)
        dialog.geometry(f"400x300+{x}+{y}")
        
        ctk.CTkLabel(dialog, text="Nuevo Cliente", font=("Arial", 14, "bold")).pack(pady=10)
        
        ctk.CTkLabel(dialog, text="Nombre:").pack(pady=(10, 0))
        name_entry = ctk.CTkEntry(dialog, width=300)
        name_entry.pack(pady=5)
        
        ctk.CTkLabel(dialog, text="Teléfono:").pack(pady=(10, 0))
        phone_entry = ctk.CTkEntry(dialog, width=200)
        phone_entry.pack(pady=5)
        
        ctk.CTkLabel(dialog, text="Email:").pack(pady=(10, 0))
        email_entry = ctk.CTkEntry(dialog, width=250)
        email_entry.pack(pady=5)
        
        def save_quick_client():
            name = name_entry.get()
            if not name:
                messagebox.showerror("Error", "El nombre es requerido", parent=dialog)
                return
            
            client = {
                "id": max((c["id"] for c in self.clients), default=0) + 1,
                "name": name,
                "phone": phone_entry.get(),
                "email": email_entry.get(),
                "type": "General"
            }
            
            self.clients.append(client)
            self.save_data()
            self.refresh_clients()
            self.update_client_combobox()
            self.update_counters()
            
            self.client_var.set(name)
            messagebox.showinfo("Éxito", "Cliente agregado correctamente", parent=dialog)
            dialog.destroy()
        
        ctk.CTkButton(dialog, text="💾 Guardar", command=save_quick_client, height=40, font=("Arial", 12, "bold"), **BUTTON_SUCCESS).pack(pady=20)

    def update_client_combobox(self):
        """Actualizar lista de clientes en el combobox"""
        client_names = [c["name"] for c in self.clients]
        self.client_combobox.configure(values=client_names)

    def print_invoice(self):
        """Imprimir factura seleccionada"""
        selection = self.invoices_tree.selection()
        if not selection:
            messagebox.showwarning("Sin selección", "Seleccione una factura para imprimir")
            return
        
        item = self.invoices_tree.item(selection[0])
        invoice_number = int(item["values"][0])
        
        # Buscar factura
        invoice = None
        for inv in self.invoices:
            if inv["number"] == invoice_number:
                invoice = inv
                break
        
        if not invoice:
            messagebox.showerror("Error", "Factura no encontrada")
            return
        
        # Generar contenido para impresión
        content = f"""
{'='*60}
{'FACTURA':^60}
{'='*60}
Número: #{invoice['number']:06d}
Fecha:  {invoice['date']}
Cliente: {invoice['client']}
{'='*60}
{'Producto':<30} {'Cant':>6} {'Precio':>10} {'Total':>12}
{'-'*60}
"""
        
        for item in invoice["items"]:
            product_name = item["product"]
            if len(product_name) > 28:
                product_name = product_name[:25] + "..."
            content += f"{product_name:<30} {item['quantity']:>6} ${item['price']:>9.2f} ${item['total']:>11.2f}\n"
        
        content += f"{'-'*60}\n"
        content += f"{'Subtotal:':<46} ${invoice['subtotal']:>11.2f}\n"
        content += f"{'IVA:':<46} ${invoice['tax']:>11.2f}\n"
        content += f"{'='*60}\n"
        content += f"{'TOTAL:':<46} ${invoice['total']:>11.2f}\n"
        content += f"{'='*60}\n"
        content += f"Método de Pago: {invoice['payment_method']}\n"
        content += f"Estado: {invoice['status']}\n"
        content += f"\n{'¡Gracias por su compra!':^60}\n"
        content += f"{'='*60}"
        
        # Mostrar diálogo de impresión
        dialog = ctk.CTkToplevel(self)
        dialog.title("Vista Previa de Impresión")
        dialog.geometry("600x700")
        dialog.transient(self)
        dialog.grab_set()
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (600 // 2)
        y = (dialog.winfo_screenheight() // 2) - (700 // 2)
        dialog.geometry(f"600x700+{x}+{y}")
        
        text_widget = ctk.CTkTextbox(dialog, font=("Courier New", 10))
        text_widget.pack(fill="both", expand=True, padx=10, pady=10)
        text_widget.insert("1.0", content)
        text_widget.configure(state="disabled")
        
        def copy_to_clipboard():
            self.clipboard_clear()
            self.clipboard_append(content)
            messagebox.showinfo("Copiado", "Factura copiada al portapapeles", parent=dialog)
        
        button_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        button_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        ctk.CTkButton(button_frame, text="📋 Copiar al Portapapeles", command=copy_to_clipboard, height=36, font=("Arial", 11, "bold"), **BUTTON_SECONDARY).pack(side="left", padx=5)
        ctk.CTkButton(button_frame, text="✖ Cerrar", command=dialog.destroy, height=40, font=("Arial", 12, "bold"), **BUTTON_DANGER).pack(side="right", padx=5)

    def view_invoice_detail(self):
        """Ver detalle de factura seleccionada"""
        selection = self.invoices_tree.selection()
        if not selection:
            messagebox.showwarning("Sin selección", "Seleccione una factura para ver el detalle")
            return
        
        item = self.invoices_tree.item(selection[0])
        invoice_number = int(item["values"][0])
        
        # Buscar factura
        invoice = None
        for inv in self.invoices:
            if inv["number"] == invoice_number:
                invoice = inv
                break
        
        if not invoice:
            messagebox.showerror("Error", "Factura no encontrada")
            return
        
        # Mostrar diálogo con detalles
        dialog = ctk.CTkToplevel(self)
        dialog.title(f"Detalle Factura #{invoice_number}")
        dialog.geometry("720x640")
        dialog.transient(self)
        dialog.grab_set()
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (720 // 2)
        y = (dialog.winfo_screenheight() // 2) - (640 // 2)
        dialog.geometry(f"720x640+{x}+{y}")
        dialog.configure(fg_color=COLORS["bg_main"])
        
        # Header
        header = ctk.CTkFrame(dialog, fg_color=COLORS["primary"], corner_radius=0, height=70)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text=f"📄 FACTURA #{invoice_number:06d}", font=("Arial", 18, "bold"), text_color=COLORS["text_light"]).pack(expand=True)
        
        # Contenido principal
        main_frame = ctk.CTkFrame(dialog, fg_color=COLORS["bg_main"])
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Información de la factura
        info_frame = ctk.CTkFrame(main_frame, **CARD_STYLE)
        info_frame.pack(fill="x", pady=(0, 10))
        
        info_grid = ctk.CTkFrame(info_frame, fg_color="transparent")
        info_grid.pack(pady=12)
        
        labels = [
            ("Fecha:", invoice['date']),
            ("Cliente:", invoice['client']),
            ("Método de Pago:", invoice['payment_method']),
            ("Estado:", invoice['status'])
        ]
        
        for i, (label, value) in enumerate(labels):
            ctk.CTkLabel(info_grid, text=label, font=("Arial", 11, "bold"), text_color=COLORS["text_secondary"]).grid(row=i//2, column=(i%2)*2, sticky="w", padx=15, pady=4)
            ctk.CTkLabel(info_grid, text=value, font=("Arial", 11), text_color=COLORS["text_primary"]).grid(row=i//2, column=(i%2)*2+1, sticky="w", padx=5, pady=4)
        
        # Tabla de items
        tree_frame = ctk.CTkFrame(main_frame)
        tree_frame.pack(fill="both", expand=True, pady=(0, 10))
        
        columns = ("Producto", "Cantidad", "Precio Unitario", "Total")
        tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=10)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150, anchor="center")
        
        tree.column("Producto", width=300, anchor="w")
        tree.column("Precio Unitario", anchor="e")
        tree.column("Total", anchor="e")
        
        for item in invoice["items"]:
            tree.insert("", "end", values=(
                item["product"],
                item["quantity"],
                f"${item['price']:.2f}",
                f"${item['total']:.2f}"
            ))
        
        vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=vsb.set)
        
        tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")
        
        # Totales
        totals_frame = ctk.CTkFrame(main_frame, **CARD_STYLE)
        totals_frame.pack(fill="x", pady=(5, 0))
        
        totals_row = ctk.CTkFrame(totals_frame, fg_color="transparent")
        totals_row.pack(fill="x", padx=20, pady=10)
        
        ctk.CTkLabel(totals_row, text=f"Subtotal: ${invoice['subtotal']:.2f}", font=("Arial", 12), text_color=COLORS["text_secondary"]).pack(side="left", padx=20)
        ctk.CTkLabel(totals_row, text=f"IVA: ${invoice['tax']:.2f}", font=("Arial", 12), text_color=COLORS["text_secondary"]).pack(side="left", padx=20)
        ctk.CTkLabel(totals_row, text=f"TOTAL: ${invoice['total']:.2f}", font=("Arial", 15, "bold"), text_color=COLORS["success"]).pack(side="right", padx=20)

    def cancel_invoice(self):
        """Cancelar factura seleccionada — solo admin"""
        if self.current_role != "admin":
            messagebox.showerror("Acceso denegado", "Solo el administrador puede cancelar facturas")
            return
        selection = self.invoices_tree.selection()
        if not selection:
            messagebox.showwarning("Sin selección", "Seleccione una factura para cancelar")
            return
        
        item = self.invoices_tree.item(selection[0])
        invoice_number = int(item["values"][0])
        
        confirm = messagebox.askyesno(
            "Confirmar Cancelación",
            f"¿Está seguro de cancelar la factura #{invoice_number}?\n\nEsta acción revertirá el stock de productos.",
            icon="warning"
        )
        
        if confirm:
            # Buscar y cancelar factura
            for invoice in self.invoices:
                if invoice["number"] == invoice_number:
                    if invoice["status"] == "Cancelada":
                        messagebox.showwarning("Ya Cancelada", "Esta factura ya está cancelada")
                        return
                    
                    # Revertir stock
                    for item in invoice["items"]:
                        for product in self.products:
                            if product["name"] == item["product"]:
                                product["stock"] += item["quantity"]
                                break
                    
                    invoice["status"] = "Cancelada"
                    self.save_data()
                    self.refresh_inventory()
                    self.refresh_invoices()
                    
                    messagebox.showinfo("Éxito", f"Factura #{invoice_number} cancelada correctamente")
                    break

    def delete_invoice(self):
        """Eliminar factura seleccionada — solo admin"""
        if self.current_role != "admin":
            messagebox.showerror("Acceso denegado", "Solo el administrador puede eliminar facturas")
            return
        selection = self.invoices_tree.selection()
        if not selection:
            messagebox.showwarning("Sin selección", "Seleccione una factura para eliminar")
            return
        
        item = self.invoices_tree.item(selection[0])
        invoice_number = int(item["values"][0])
        
        confirm = messagebox.askyesno(
            "Confirmar Eliminación",
            f"¿Está seguro de eliminar la factura #{invoice_number}?\n\nEsta acción no se puede deshacer.",
            icon="warning"
        )
        
        if confirm:
            # Eliminar factura
            self.invoices = [inv for inv in self.invoices if inv["number"] != invoice_number]
            self.save_data()
            self.refresh_invoices()
            self.update_counters()
            
            messagebox.showinfo("Éxito", f"Factura #{invoice_number} eliminada correctamente")

    def apply_invoice_filters(self):
        """Aplicar filtros a la lista de facturas"""
        date_from = self.date_from_entry.get()
        date_to = self.date_to_entry.get()
        
        # Limpiar tabla
        for item in self.invoices_tree.get_children():
            self.invoices_tree.delete(item)
        
        # Aplicar filtros
        filtered_invoices = self.invoices.copy()
        
        if date_from:
            try:
                day, month, year = map(int, date_from.split('/'))
                from_date = datetime(year, month, day)
                filtered_invoices = [
                    inv for inv in filtered_invoices
                    if datetime.strptime(inv['date'].split()[0], '%d/%m/%Y') >= from_date
                ]
            except ValueError:
                pass
        
        if date_to:
            try:
                day, month, year = map(int, date_to.split('/'))
                to_date = datetime(year, month, day)
                filtered_invoices = [
                    inv for inv in filtered_invoices
                    if datetime.strptime(inv['date'].split()[0], '%d/%m/%Y') <= to_date
                ]
            except ValueError:
                pass
        
        # Mostrar facturas filtradas
        for invoice in filtered_invoices:
            self.invoices_tree.insert("", "end", values=(
                invoice["number"],
                invoice["date"],
                invoice["client"],
                f"${invoice['subtotal']:.2f}",
                f"${invoice['tax']:.2f}",
                f"${invoice['total']:.2f}",
                invoice["status"],
                invoice["payment_method"]
            ))

    def clear_invoice_filters(self):
        """Limpiar filtros de facturas"""
        self.date_from_entry.delete(0, "end")
        self.date_to_entry.delete(0, "end")
        self.refresh_invoices()

    def export_invoices_excel(self):
        """Exportar facturas a CSV"""
        import csv
        
        filename = f"facturas_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ["N° Factura", "Fecha", "Cliente", "Subtotal", "IVA", "Total", "Estado", "Método Pago"]
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                
                writer.writeheader()
                
                for inv in self.invoices:
                    writer.writerow({
                        "N° Factura": inv["number"],
                        "Fecha": inv["date"],
                        "Cliente": inv["client"],
                        "Subtotal": inv["subtotal"],
                        "IVA": inv["tax"],
                        "Total": inv["total"],
                        "Estado": inv["status"],
                        "Método Pago": inv["payment_method"]
                    })
            
            messagebox.showinfo("Exportado", f"Facturas exportadas a CSV: {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al exportar: {str(e)}")

    # ─────────────────── HELPERS DE REPORTES ───────────────────

    def _create_stat_card(self, parent, titulo, valor, color, expand=True):
        """Crear tarjeta de estadística visual (columna vertical)"""
        card = ctk.CTkFrame(parent, fg_color=color, corner_radius=10, height=75)
        card.pack_propagate(False)
        card.pack(fill="x", pady=3, padx=3)
        ctk.CTkLabel(
            card, text=titulo,
            font=("Arial", 9, "bold"),
            text_color="#FFFFFF"
        ).pack(pady=(10, 0))
        ctk.CTkLabel(
            card, text=valor,
            font=("Arial", 15, "bold"),
            text_color="#FFFFFF"
        ).pack(pady=(2, 0))
        return card

    def _clear_stats(self):
        """Limpiar tarjetas de estadísticas anteriores"""
        for widget in self.stats_frame.winfo_children():
            widget.destroy()
        for widget in self.stats_row2.winfo_children():
            widget.destroy()

    def generate_report(self):
        """Generar reporte seleccionado"""
        report_type = self.report_var.get()
        if "Ventas por Día" in report_type:
            self.show_daily_sales_report()
        elif "Ventas por Mes" in report_type:
            self.show_monthly_sales_report()
        elif "Ventas por Cliente" in report_type:
            self.show_sales_by_client_report()
        elif "Productos Más Vendidos" in report_type:
            self.show_top_products_report()
        elif "Flujo de Caja" in report_type:
            self.show_cash_flow_report()
        elif "Desempeño General" in report_type:
            self.show_performance_report()

    def show_daily_sales_report(self):
        """Mostrar reporte de ventas por día con tarjetas"""
        if hasattr(self, 'report_title_label'):
            self.report_title_label.configure(text="📊 Ventas por Día")
        self._clear_stats()

        sales_dates = db.get_all_sales_dates()
        total_general = sum(db.get_daily_total(d) for d in sales_dates)
        total_facturas = sum(len(db.get_sales_by_date(d)) for d in sales_dates)
        promedio = total_general / len(sales_dates) if sales_dates else 0
        mejor_dia_total = max((db.get_daily_total(d) for d in sales_dates), default=0)

        # Fila 1 – 3 tarjetas
        self._create_stat_card(self.stats_row1, "💰 Total Ingresos", f"${total_general:.2f}", "#2E7D32")
        self._create_stat_card(self.stats_row1, "🧾 Total Facturas", str(total_facturas), "#5D4037")
        self._create_stat_card(self.stats_row1, "📅 Días con Ventas", str(len(sales_dates)), "#D84315")
        # Fila 2 – 2 tarjetas
        self._create_stat_card(self.stats_row2, "📊 Promedio por Día", f"${promedio:.2f}", "#3E2723")
        self._create_stat_card(self.stats_row2, "🏆 Mejor Día", f"${mejor_dia_total:.2f}", COLORS["primary"])

        # Detalle textual
        detail = ""
        if not sales_dates:
            detail = "No hay ventas registradas."
        else:
            for date in sales_dates[:30]:
                daily_sales = db.get_sales_by_date(date)
                daily_total = db.get_daily_total(date)
                detail += f"{'─'*60}\n"
                detail += f"📅 {date}   →   Total del día: ${daily_total:.2f}\n"
                detail += f"{'─'*60}\n"
                if daily_sales:
                    detail += f"  {'Hora':<8}  {'Cliente':<22}  {'Productos':<28}  {'Total':>9}\n"
                    for sale in daily_sales:
                        hora = sale['time'][:5]
                        cliente = sale['client_name'][:22]
                        prods = sale['products_detail'][:28]
                        detail += f"  {hora:<8}  {cliente:<22}  {prods:<28}  ${sale['total']:>8.2f}\n"
                detail += "\n"
            detail += f"{'='*60}\n"
            detail += f"TOTAL GENERAL: ${total_general:.2f}  |  Días: {len(sales_dates)}\n"
            detail += f"{'='*60}\n"

        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", detail)

    def show_monthly_sales_report(self):
        """Mostrar reporte de ventas por mes con tarjetas"""
        if hasattr(self, 'report_title_label'):
            self.report_title_label.configure(text="📈 Ventas por Mes")
        self._clear_stats()

        sales_by_month = {}
        for inv in self.invoices:
            if inv["status"] != "Cancelada":
                my = inv["date"].split()[0][3:]
                sales_by_month.setdefault(my, {"total": 0, "count": 0})
                sales_by_month[my]["total"] += inv["total"]
                sales_by_month[my]["count"] += 1

        total_general = sum(v["total"] for v in sales_by_month.values())
        total_fact    = sum(v["count"] for v in sales_by_month.values())
        promedio      = total_general / len(sales_by_month) if sales_by_month else 0
        mejor_mes     = max(sales_by_month.values(), key=lambda x: x["total"], default={"total": 0})

        self._create_stat_card(self.stats_row1, "💰 Total Ingresos",   f"${total_general:.2f}", "#2E7D32")
        self._create_stat_card(self.stats_row1, "🧾 Total Facturas",   str(total_fact),          "#5D4037")
        self._create_stat_card(self.stats_row1, "📅 Meses con Ventas", str(len(sales_by_month)), "#D84315")
        self._create_stat_card(self.stats_row2, "📊 Promedio Mensual", f"${promedio:.2f}",        "#3E2723")
        self._create_stat_card(self.stats_row2, "🏆 Mejor Mes",        f"${mejor_mes['total']:.2f}", COLORS["primary"])

        detail = f"{'─'*55}\n"
        detail += f"  {'Mes/Año':<15}  {'Total Ventas':>14}  {'N° Facturas':>12}\n"
        detail += f"{'─'*55}\n"
        for my in sorted(sales_by_month.keys(), reverse=True):
            detail += f"  {my:<15}  ${sales_by_month[my]['total']:>13.2f}  {sales_by_month[my]['count']:>11}\n"
        detail += f"{'─'*55}\n"
        detail += f"  {'TOTAL':<15}  ${total_general:>13.2f}  {total_fact:>11}\n" if sales_by_month else "No hay datos.\n"

        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", detail)

    def show_sales_by_client_report(self):
        """Mostrar reporte de ventas por cliente con tarjetas"""
        if hasattr(self, 'report_title_label'):
            self.report_title_label.configure(text="👥 Ventas por Cliente")
        self._clear_stats()

        sales_by_client = {}
        for inv in self.invoices:
            if inv["status"] != "Cancelada":
                c = inv["client"]
                sales_by_client.setdefault(c, {"total": 0, "count": 0})
                sales_by_client[c]["total"] += inv["total"]
                sales_by_client[c]["count"] += 1

        total_general = sum(v["total"] for v in sales_by_client.values())
        total_fact    = sum(v["count"] for v in sales_by_client.values())
        promedio      = total_general / len(sales_by_client) if sales_by_client else 0
        top_client    = max(sales_by_client.items(), key=lambda x: x[1]["total"], default=("—", {"total": 0}))

        self._create_stat_card(self.stats_row1, "💰 Total Ingresos",    f"${total_general:.2f}", "#2E7D32")
        self._create_stat_card(self.stats_row1, "👥 Clientes Activos",  str(len(sales_by_client)), "#5D4037")
        self._create_stat_card(self.stats_row1, "🧾 Total Facturas",    str(total_fact),          "#D84315")
        self._create_stat_card(self.stats_row2, "📊 Promedio/Cliente",  f"${promedio:.2f}",        "#3E2723")
        self._create_stat_card(self.stats_row2, "🏆 Mejor Cliente",     f"${top_client[1]['total']:.2f}", COLORS["primary"])

        sorted_clients = sorted(sales_by_client.items(), key=lambda x: x[1]["total"], reverse=True)
        detail = f"{'─'*55}\n"
        detail += f"  {'Cliente':<24}  {'Total':>13}  {'Facturas':>10}\n"
        detail += f"{'─'*55}\n"
        for client, data in sorted_clients:
            name = (client[:21] + "...") if len(client) > 22 else client
            detail += f"  {name:<24}  ${data['total']:>12.2f}  {data['count']:>9}\n"
        detail += f"{'─'*55}\n"
        if sorted_clients:
            detail += f"  {'TOTAL':<24}  ${total_general:>12.2f}  {total_fact:>9}\n"
        else:
            detail = "No hay datos de ventas disponibles."

        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", detail)

    def show_top_products_report(self):
        """Mostrar reporte de productos más vendidos con tarjetas"""
        if hasattr(self, 'report_title_label'):
            self.report_title_label.configure(text="📦 Productos Más Vendidos")
        self._clear_stats()

        product_sales = {}
        for inv in self.invoices:
            if inv["status"] != "Cancelada":
                for item in inv["items"]:
                    p = item["product"]
                    product_sales.setdefault(p, {"quantity": 0, "revenue": 0})
                    product_sales[p]["quantity"] += item["quantity"]
                    product_sales[p]["revenue"]  += item["total"]

        total_qty  = sum(v["quantity"] for v in product_sales.values())
        total_rev  = sum(v["revenue"]  for v in product_sales.values())
        top_prod   = max(product_sales.items(), key=lambda x: x[1]["quantity"], default=("—", {"quantity": 0}))
        top_rev    = max(product_sales.items(), key=lambda x: x[1]["revenue"],  default=("—", {"revenue": 0}))

        self._create_stat_card(self.stats_row1, "💰 Total Ingresos",     f"${total_rev:.2f}",       "#2E7D32")
        self._create_stat_card(self.stats_row1, "📦 Items Vendidos",     str(total_qty),             "#5D4037")
        self._create_stat_card(self.stats_row1, "🗂 Productos Únicos",   str(len(product_sales)),    "#D84315")
        self._create_stat_card(self.stats_row2, "🏆 Más Vendido",        top_prod[0][:18],           "#3E2723")
        self._create_stat_card(self.stats_row2, "💵 Mayor Ingreso",      top_rev[0][:18],            COLORS["primary"])

        sorted_products = sorted(product_sales.items(), key=lambda x: x[1]["quantity"], reverse=True)[:20]
        detail = f"{'─'*55}\n"
        detail += f"  {'Producto':<24}  {'Cant':>7}  {'Ingresos':>12}\n"
        detail += f"{'─'*55}\n"
        for prod, data in sorted_products:
            name = (prod[:21] + "...") if len(prod) > 22 else prod
            detail += f"  {name:<24}  {data['quantity']:>6}  ${data['revenue']:>11.2f}\n"
        detail += f"{'─'*55}\n"
        if sorted_products:
            detail += f"  {'TOTAL':<24}  {total_qty:>6}  ${total_rev:>11.2f}\n"
        else:
            detail = "No hay datos de ventas disponibles."

        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", detail)

    def show_cash_flow_report(self):
        """Mostrar reporte de flujo de caja con tarjetas"""
        if hasattr(self, 'report_title_label'):
            self.report_title_label.configure(text="💰 Flujo de Caja")
        self._clear_stats()

        total_income = sum(inv["total"] for inv in self.invoices if inv["status"] != "Cancelada")
        payment_methods = {}
        for inv in self.invoices:
            if inv["status"] != "Cancelada":
                m = inv["payment_method"]
                payment_methods[m] = payment_methods.get(m, 0) + inv["total"]

        today = datetime.now()
        current_month = today.strftime("%m/%Y")
        month_sales = sum(inv["total"] for inv in self.invoices
                         if inv["status"] != "Cancelada"
                         and inv["date"].split()[0][3:] == current_month)
        daily_avg   = month_sales / today.day if today.day > 1 else 0
        projection  = daily_avg * 30

        self._create_stat_card(self.stats_row1, "💰 Ingresos Totales",  f"${total_income:.2f}",  "#2E7D32")
        self._create_stat_card(self.stats_row1, "📅 Ventas Este Mes",   f"${month_sales:.2f}",   "#5D4037")
        self._create_stat_card(self.stats_row1, "📊 Promedio Diario",   f"${daily_avg:.2f}",     "#D84315")
        self._create_stat_card(self.stats_row2, "📈 Proyección Mensual",f"${projection:.2f}",    "#3E2723")
        self._create_stat_card(self.stats_row2, "💳 Métodos de Pago",   str(len(payment_methods)), COLORS["primary"])

        detail = "DISTRIBUCIÓN POR MÉTODO DE PAGO\n"
        detail += f"{'─'*45}\n"
        detail += f"  {'Método':<18}  {'Monto':>12}  {'%':>7}\n"
        detail += f"{'─'*45}\n"
        for method, amount in sorted(payment_methods.items(), key=lambda x: x[1], reverse=True):
            pct = (amount / total_income * 100) if total_income > 0 else 0
            detail += f"  {method:<18}  ${amount:>11.2f}  {pct:>6.1f}%\n"
        detail += f"{'─'*45}\n"
        detail += f"\n  PROYECCIONES DEL MES\n"
        detail += f"{'─'*45}\n"
        detail += f"  Ventas acumuladas:    ${month_sales:>12.2f}\n"
        detail += f"  Promedio diario:      ${daily_avg:>12.2f}\n"
        detail += f"  Proyección a 30 días: ${projection:>12.2f}\n"

        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", detail)

    def show_performance_report(self):
        """Mostrar reporte de desempeño general con tarjetas"""
        if hasattr(self, 'report_title_label'):
            self.report_title_label.configure(text="🏪 Desempeño General")
        self._clear_stats()

        total_products  = len(self.products)
        total_clients   = len(self.clients)
        total_invoices  = len([inv for inv in self.invoices if inv["status"] != "Cancelada"])
        cancelled       = len([inv for inv in self.invoices if inv["status"] == "Cancelada"])
        total_sales     = sum(inv["total"] for inv in self.invoices if inv["status"] != "Cancelada")
        avg_sale        = total_sales / total_invoices if total_invoices > 0 else 0

        product_counts = {}
        payment_counts = {}
        for inv in self.invoices:
            if inv["status"] != "Cancelada":
                m = inv["payment_method"]
                payment_counts[m] = payment_counts.get(m, 0) + 1
                for item in inv["items"]:
                    p = item["product"]
                    product_counts[p] = product_counts.get(p, 0) + item["quantity"]

        top_products = sorted(product_counts.items(), key=lambda x: x[1], reverse=True)[:5]

        # Tarjetas fila 1
        self._create_stat_card(self.stats_row1, "💰 Ingresos Totales",  f"${total_sales:.2f}",   "#2E7D32")
        self._create_stat_card(self.stats_row1, "🧾 Facturas Emitidas", str(total_invoices),      "#5D4037")
        self._create_stat_card(self.stats_row1, "❌ Canceladas",        str(cancelled),            "#C62828")
        # Tarjetas fila 2
        self._create_stat_card(self.stats_row2, "📦 Productos",         str(total_products),       "#D84315")
        self._create_stat_card(self.stats_row2, "👥 Clientes",          str(total_clients),        "#3E2723")
        self._create_stat_card(self.stats_row2, "📊 Venta Promedio",    f"${avg_sale:.2f}",        COLORS["primary"])

        detail = "TOP 5 PRODUCTOS MÁS VENDIDOS\n"
        detail += f"{'─'*45}\n"
        if top_products:
            for i, (prod, qty) in enumerate(top_products, 1):
                name = (prod[:28] + "...") if len(prod) > 30 else prod
                detail += f"  {i}. {name:<32} {qty:>5} uds\n"
        else:
            detail += "  Sin datos.\n"

        detail += f"\nPREFERENCIA DE PAGO\n"
        detail += f"{'─'*45}\n"
        for method, count in sorted(payment_counts.items(), key=lambda x: x[1], reverse=True):
            pct = (count / total_invoices * 100) if total_invoices > 0 else 0
            detail += f"  {method:<20} {count:>4} facturas  ({pct:.1f}%)\n"

        detail += f"\nRESUMEN GENERAL\n"
        detail += f"{'─'*45}\n"
        detail += f"  Productos en inventario:  {total_products}\n"
        detail += f"  Clientes registrados:     {total_clients}\n"
        detail += f"  Facturas emitidas:        {total_invoices}\n"
        detail += f"  Facturas canceladas:      {cancelled}\n"
        detail += f"  Ingresos totales:         ${total_sales:.2f}\n"
        detail += f"  Venta promedio:           ${avg_sale:.2f}\n"

        self.report_text.delete("1.0", "end")
        self.report_text.insert("1.0", detail)

    def on_pos_search(self, event):
        """Buscar productos en el POS"""
        query = self.pos_search_entry.get().lower()
        self.refresh_pos_products(query)

    def on_inventory_search(self, event):
        """Buscar productos en el inventario"""
        query = self.inventory_search_entry.get().lower()
        self.refresh_inventory(query)

    def refresh_pos_products(self, filter_text=""):
        """Refrescar lista de productos en el POS"""
        for item in self.pos_tree.get_children():
            self.pos_tree.delete(item)
        self.pos_tree.tag_configure("even", background="#FAF7F2")
        self.pos_tree.tag_configure("odd",  background="#EDE8DF")

        filtered_products = [p for p in self.products if p.get("stock", 0) > 0]
        if filter_text:
            filtered_products = [
                p for p in filtered_products
                if filter_text in p["name"].lower() or
                   filter_text in str(p.get("code", "")).lower()
            ]

        for i, product in enumerate(filtered_products):
            tag = "even" if i % 2 == 0 else "odd"
            self.pos_tree.insert("", "end", values=(
                product["id"],
                product["name"],
                f"${product['price']:.2f}",
                product["stock"]
            ), tags=(tag,))

    def refresh_inventory(self, filter_text=""):
        """Refrescar lista de inventario"""
        for item in self.inventory_tree.get_children():
            self.inventory_tree.delete(item)
        self.inventory_tree.tag_configure("even", background="#FAF7F2")
        self.inventory_tree.tag_configure("odd",  background="#EDE8DF")

        filtered_products = self.products
        if filter_text:
            filtered_products = [p for p in self.products if filter_text in p["name"].lower()]

        for i, product in enumerate(filtered_products):
            tag = "even" if i % 2 == 0 else "odd"
            self.inventory_tree.insert("", "end", values=(
                product["id"],
                product["name"],
                f"${product['price']:.2f}",
                product["stock"],
            ), tags=(tag,))

    def refresh_clients(self):
        """Refrescar lista de clientes"""
        for item in self.clients_tree.get_children():
            self.clients_tree.delete(item)
        self.clients_tree.tag_configure("even", background="#FAF7F2")
        self.clients_tree.tag_configure("odd",  background="#EDE8DF")

        for i, client in enumerate(self.clients):
            tag = "even" if i % 2 == 0 else "odd"
            self.clients_tree.insert("", "end", values=(
                client["id"],
                client["name"],
                client.get("rfc", ""),
                client.get("phone", "")
            ), tags=(tag,))

    def refresh_invoices(self):
        """Refrescar lista de facturas"""
        for item in self.invoices_tree.get_children():
            self.invoices_tree.delete(item)
        self.invoices_tree.tag_configure("even", background="#FAF7F2")
        self.invoices_tree.tag_configure("odd",  background="#EDE8DF")

        for i, invoice in enumerate(reversed(self.invoices)):
            tag = "even" if i % 2 == 0 else "odd"
            self.invoices_tree.insert("", "end", values=(
                invoice["number"],
                invoice["date"],
                invoice["client"],
                f"${invoice['total']:.2f}",
                invoice["status"],
                invoice["payment_method"]
            ), tags=(tag,))

    def update_counters(self):
        """Actualizar contadores en la barra superior"""
        from datetime import datetime
        today = datetime.now().strftime("%d/%m/%Y")
        
        # Contar solo facturas del día actual (no canceladas)
        invoices_today = [
            inv for inv in self.invoices 
            if inv.get('status') != 'Cancelada' and inv.get('date', '').startswith(today)
        ]
        
        self.product_count_label.configure(text=f"Productos: {len(self.products)}")
        self.client_count_label.configure(text=f"Clientes: {len(self.clients)}")
        self.invoice_count_label.configure(text=f"Facturas hoy: {len(invoices_today)}")

    def on_closing(self):
        """Guardar datos al cerrar la aplicación"""
        self.save_data()
        self.destroy()

    # ==================== SESIÓN Y USUARIOS ====================

    def _logout(self):
        """Cerrar sesión: destruir app actual, mostrar login, crear nueva app si hay login"""
        answer = messagebox.askyesno(
            "Cerrar Sesión",
            f"¿Desea cerrar la sesión de '{self.current_user}'?"
        )
        if not answer:
            return

        self.save_data()
        root = self._root

        # Destruir ventana actual limpiamente
        self.destroy()

        # Mostrar login
        login = LoginWindow(root)
        root.wait_window(login)

        if login.current_user:
            # Crear nueva instancia de BillingSystem fresca
            app = BillingSystem(
                root,
                current_user=login.current_user,
                current_role=login.current_role
            )
            root.wait_window(app)

        # Al salir del wait_window (app cerrada o login cancelado), destruir root
        try:
            root.destroy()
        except Exception:
            pass

    def _open_user_management(self):
        """Abrir panel de gestión de usuarios (solo admin)"""
        if self.current_role != "admin":
            messagebox.showerror("Acceso denegado", "Solo el administrador puede gestionar usuarios")
            return

        dialog = ctk.CTkToplevel(self)
        dialog.title("👥 Gestión de Usuarios")
        dialog.geometry("600x560")
        dialog.transient(self)
        dialog.grab_set()
        dialog.configure(fg_color=COLORS["bg_main"])
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (600 // 2)
        y = (dialog.winfo_screenheight() // 2) - (560 // 2)
        dialog.geometry(f"600x560+{x}+{y}")

        # Header
        header = ctk.CTkFrame(dialog, fg_color=COLORS["primary"], corner_radius=0, height=62)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(
            header, text="👥 Gestión de Usuarios",
            font=("Arial", 16, "bold"),
            text_color=COLORS["text_light"]
        ).pack(expand=True)

        # Tabla de usuarios
        tree_frame = ctk.CTkFrame(dialog, fg_color=COLORS["secondary_dark"], corner_radius=8)
        tree_frame.pack(fill="both", expand=True, padx=20, pady=(15, 8))

        columns = ("ID", "Usuario", "Rol")
        users_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=8)
        for col in columns:
            users_tree.heading(col, text=col, anchor="w")
        users_tree.column("ID",      width=50,  stretch=False, anchor="w")
        users_tree.column("Usuario", width=220, stretch=True,  anchor="w")
        users_tree.column("Rol",     width=150, stretch=True,  anchor="w")
        users_tree.pack(fill="both", expand=True, padx=2, pady=2)

        def refresh_users():
            for item in users_tree.get_children():
                users_tree.delete(item)
            for u in db.get_all_users():
                role_label = "👑 Administrador" if u["role"] == "admin" else "👤 Empleado"
                users_tree.insert("", "end", values=(u["id"], u["username"], role_label))

        refresh_users()

        # Separador
        ctk.CTkFrame(dialog, height=2, fg_color=COLORS["border"]).pack(fill="x", padx=20, pady=4)

        # Formulario para nuevo usuario
        form_frame = ctk.CTkFrame(dialog, fg_color=COLORS["bg_card"], corner_radius=10)
        form_frame.pack(fill="x", padx=20, pady=8)

        ctk.CTkLabel(
            form_frame, text="Agregar nuevo usuario:",
            font=("Arial", 12, "bold"),
            text_color=COLORS["text_primary"]
        ).pack(anchor="w", padx=15, pady=(12, 6))

        fields_row = ctk.CTkFrame(form_frame, fg_color="transparent")
        fields_row.pack(fill="x", padx=15, pady=(0, 6))

        entry_uname = ctk.CTkEntry(fields_row, placeholder_text="Usuario", width=140, height=34,
                                    border_color=COLORS["border"], fg_color=COLORS["bg_input"],
                                    text_color=COLORS["text_primary"])
        entry_uname.pack(side="left", padx=(0, 6))

        entry_pass = ctk.CTkEntry(fields_row, placeholder_text="Contraseña", show="●", width=140, height=34,
                                   border_color=COLORS["border"], fg_color=COLORS["bg_input"],
                                   text_color=COLORS["text_primary"])
        entry_pass.pack(side="left", padx=(0, 6))

        role_var = tk.StringVar(value="empleado")
        role_combo = ttk.Combobox(fields_row, textvariable=role_var,
                                   values=["empleado", "admin"],
                                   state="readonly", width=12, font=("Arial", 11))
        role_combo.pack(side="left", padx=(0, 6))

        def add_user():
            uname = entry_uname.get().strip()
            passwd = entry_pass.get().strip()
            role   = role_var.get()
            if not uname or not passwd:
                messagebox.showerror("Error", "Usuario y contraseña son obligatorios", parent=dialog)
                return
            if db.create_user(uname, passwd, role):
                messagebox.showinfo("Éxito", f"Usuario '{uname}' creado correctamente", parent=dialog)
                entry_uname.delete(0, "end")
                entry_pass.delete(0, "end")
                refresh_users()
            else:
                messagebox.showerror("Error", f"El usuario '{uname}' ya existe", parent=dialog)

        ctk.CTkButton(
            fields_row, text="Agregar",
            command=add_user, width=100, height=34,
            **BUTTON_SUCCESS
        ).pack(side="left")

        # Botones de acción sobre la tabla
        action_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        action_frame.pack(fill="x", padx=20, pady=(0, 15))

        def delete_selected_user():
            sel = users_tree.selection()
            if not sel:
                messagebox.showwarning("Sin selección", "Seleccione un usuario para eliminar", parent=dialog)
                return
            item = users_tree.item(sel[0])
            uname = item["values"][1]
            if uname == self.current_user:
                messagebox.showerror("Error", "No puedes eliminar tu propio usuario", parent=dialog)
                return
            if uname == "admin":
                messagebox.showerror("Error", "No se puede eliminar el usuario 'admin' principal", parent=dialog)
                return
            if messagebox.askyesno("Confirmar", f"¿Eliminar usuario '{uname}'?", parent=dialog):
                db.delete_user(uname)
                refresh_users()

        ctk.CTkButton(
            action_frame, text="🗑️ Eliminar Seleccionado",
            command=delete_selected_user,
            width=190, height=38,
            **BUTTON_DANGER
        ).pack(side="left", padx=(0, 8))

        ctk.CTkButton(
            action_frame, text="✖ Cerrar",
            command=dialog.destroy,
            width=120, height=38,
            **BUTTON_SECONDARY
        ).pack(side="right")

    def save_data(self):
        """Guardar datos en archivos JSON"""
        try:
            # Guardar en SQLite (principal) y mantener JSON de compatibilidad
            db.save_state(self.products, self.clients, self.invoices, self.invoice_counter, self.iva_rate, self.exchange_rate)

            data = {
                "products": self.products,
                "clients": self.clients,
                "invoices": self.invoices,
                "invoice_counter": self.invoice_counter,
                "iva_rate": self.iva_rate,
                "exchange_rate": self.exchange_rate
            }
            with open("billing_data.json", "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            messagebox.showerror("Error al guardar datos", f"Ocurrió un error al guardar los datos: {e}")
            print(f"Error al guardar datos: {e}")

    def load_data(self):
        """Cargar datos desde archivos JSON"""
        try:
            # Inicializar la base de datos y cargar estado persistente
            db.init_db()
            products, clients, invoices, invoice_counter, iva_rate, exchange_rate = db.load_state()

            if products or clients or invoices:
                self.products = products
                self.clients = clients
                self.invoices = invoices
                self.invoice_counter = invoice_counter
                self.iva_rate = iva_rate
                self.exchange_rate = exchange_rate
            else:
                # Si DB está vacía, intentar migrar desde JSON de compatibilidad
                if os.path.exists("billing_data.json"):
                    with open("billing_data.json", "r", encoding="utf-8") as f:
                        data = json.load(f)
                        self.products = data.get("products", [])
                        self.clients = data.get("clients", [])
                        self.invoices = data.get("invoices", [])
                        self.invoice_counter = data.get("invoice_counter", 1000)
                        self.iva_rate = data.get("iva_rate", 0.16)
                        self.exchange_rate = data.get("exchange_rate", 350.0)
                        # Persistir en DB
                        self.save_data()
                else:
                    # Base de datos limpia - sin productos de ejemplo
                    self.products = []

                    # Solo Cliente General
                    self.clients = [
                        {"id": 1, "name": "Cliente General", "type": "General"}
                    ]

                    self.invoices = []
                    self.invoice_counter = 1000
                    self.save_data()
            
            # Cargar ingredientes
            self.load_ingredients()
            
            # Actualizar ganancias diarias
            self.update_daily_earnings()

        except Exception as e:
            messagebox.showerror("Error al cargar datos", f"Ocurrió un error al cargar los datos: {e}")
            print(f"Error al cargar datos: {e}")
            # En caso de error, inicializar estructuras vacías
            self.products = []
            self.clients = []
            self.invoices = []
            self.invoice_counter = 1000

    # ==================== FUNCIONES PARA INGREDIENTES ====================
    
    def open_new_ingredient_dialog(self):
        """Abrir diálogo para crear nuevo ingrediente (unidad con Combobox)"""
        dialog = ctk.CTkToplevel(self)
        dialog.title("Nuevo Ingrediente")
        dialog.geometry("500x320")
        dialog.transient(self)
        dialog.grab_set()
        dialog.configure(fg_color=COLORS["bg_main"])
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (500 // 2)
        y = (dialog.winfo_screenheight() // 2) - (320 // 2)
        dialog.geometry(f"500x320+{x}+{y}")

        # Header
        header = ctk.CTkFrame(dialog, fg_color=COLORS["primary"], corner_radius=0, height=62)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text="🥕 Nuevo Ingrediente", font=("Arial", 16, "bold"), text_color=COLORS["text_light"]).pack(expand=True)

        # Campos directamente en el dialog con fondo de card
        fields_frame = ctk.CTkFrame(dialog, fg_color=COLORS["bg_card"], corner_radius=10)
        fields_frame.pack(fill="both", expand=True, padx=20, pady=12)

        row0 = ctk.CTkFrame(fields_frame, fg_color="transparent")
        row0.pack(fill="x", padx=15, pady=(15, 5))
        ctk.CTkLabel(row0, text="Nombre:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=140, anchor="w").pack(side="left")
        name_entry = ctk.CTkEntry(row0, width=280, height=36, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        name_entry.pack(side="left", padx=(0, 10))
        name_entry.focus()

        row1 = ctk.CTkFrame(fields_frame, fg_color="transparent")
        row1.pack(fill="x", padx=15, pady=5)
        ctk.CTkLabel(row1, text="Cantidad inicial:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=140, anchor="w").pack(side="left")
        quantity_entry = ctk.CTkEntry(row1, width=280, height=36, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        quantity_entry.insert(0, "0")
        quantity_entry.pack(side="left", padx=(0, 10))

        row2 = ctk.CTkFrame(fields_frame, fg_color="transparent")
        row2.pack(fill="x", padx=15, pady=(5, 15))
        ctk.CTkLabel(row2, text="Unidad:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=140, anchor="w").pack(side="left")
        UNIDADES = ["Unidades", "Kilogramos", "Gramos", "Litros", "Piezas", "Porciones"]
        unit_var = tk.StringVar()
        unit_combo = ttk.Combobox(row2, textvariable=unit_var, values=UNIDADES, state="readonly", width=28, font=("Arial", 11))
        unit_combo.set(UNIDADES[0])
        unit_combo.pack(side="left", ipady=4)

        def save_ingredient():
            name = name_entry.get().strip()
            if not name:
                messagebox.showerror("Error", "El nombre del ingrediente es obligatorio", parent=dialog)
                return
            try:
                quantity = float(quantity_entry.get())
            except ValueError:
                messagebox.showerror("Error", "La cantidad debe ser un número válido", parent=dialog)
                return

            unit = unit_var.get()
            db.add_ingredient(name, quantity, unit, "")
            self.load_ingredients()
            self.refresh_ingredients()
            messagebox.showinfo("Éxito", f"Ingrediente '{name}' agregado correctamente", parent=dialog)
            dialog.destroy()

        btn_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        btn_frame.pack(pady=10)
        ctk.CTkButton(btn_frame, text="💾 Guardar",  command=save_ingredient, height=40, font=("Arial", 12, "bold"), **BUTTON_SUCCESS,width=140).pack(side="left", padx=8)
        ctk.CTkButton(btn_frame, text="❌ Cancelar", command=dialog.destroy, height=36, font=("Arial", 11, "bold"), **BUTTON_SECONDARY,width=140).pack(side="left", padx=8)
    
    def open_add_ingredient_stock_dialog(self):
        """Abrir diálogo para agregar stock a un ingrediente"""
        selection = self.ingredients_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Por favor selecciona un ingrediente")
            return

        item = self.ingredients_tree.item(selection[0])
        ingredient_id = item["values"][0]
        ingredient_name = item["values"][1]
        current_qty = item["values"][2]
        unit = item["values"][3]

        dialog = ctk.CTkToplevel(self)
        dialog.title(f"Agregar Stock - {ingredient_name}")
        dialog.geometry("420x360")
        dialog.transient(self)
        dialog.grab_set()
        dialog.configure(fg_color=COLORS["bg_main"])
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (420 // 2)
        y = (dialog.winfo_screenheight() // 2) - (360 // 2)
        dialog.geometry(f"420x360+{x}+{y}")

        header = ctk.CTkFrame(dialog, fg_color=COLORS["success"], corner_radius=0, height=62)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text="📦 Agregar Stock", font=("Arial", 16, "bold"), text_color=COLORS["text_light"]).pack(expand=True)

        info_frame = ctk.CTkFrame(dialog, fg_color=COLORS["bg_card"], corner_radius=10)
        info_frame.pack(fill="x", padx=20, pady=12)
        ctk.CTkLabel(info_frame, text=f"Ingrediente: {ingredient_name}", font=("Arial", 12, "bold"), text_color=COLORS["text_primary"]).pack(pady=(12, 3))
        ctk.CTkLabel(info_frame, text=f"Cantidad actual: {current_qty} {unit}", font=("Arial", 11), text_color=COLORS["text_secondary"]).pack(pady=(0, 12))

        input_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        input_frame.pack(pady=10)
        ctk.CTkLabel(input_frame, text="Cantidad a agregar:", font=("Arial", 12, "bold"), text_color=COLORS["text_primary"]).pack()
        amount_entry = ctk.CTkEntry(input_frame, width=220, height=38, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        amount_entry.pack(pady=8)
        amount_entry.focus()

        def add_stock():
            try:
                amount = float(amount_entry.get())
                if amount <= 0:
                    messagebox.showerror("Error", "La cantidad debe ser mayor a 0")
                    return
                db.add_to_ingredient_quantity(ingredient_id, amount)
                self.load_ingredients()
                self.refresh_ingredients()
                new_total = float(str(current_qty)) + amount
                messagebox.showinfo("Éxito", f"Stock actualizado\nNueva cantidad: {new_total} {unit}")
                dialog.destroy()
            except ValueError:
                messagebox.showerror("Error", "Por favor ingresa un número válido")

        btn_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        btn_frame.pack(pady=20)
        ctk.CTkButton(btn_frame, text="Agregar Stock", command=add_stock, width=200, height=42, font=("Arial", 12, "bold"), **BUTTON_SUCCESS).pack()

    def open_edit_ingredient_dialog(self):
        """Abrir diálogo para editar un ingrediente (sin notas) — solo admin"""
        if self.current_role != "admin":
            messagebox.showerror("Acceso denegado", "Solo el administrador puede editar ingredientes")
            return
        selection = self.ingredients_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Por favor selecciona un ingrediente")
            return

        item = self.ingredients_tree.item(selection[0])
        ingredient_id = item["values"][0]

        ingredient = next((ing for ing in self.ingredients if ing["id"] == ingredient_id), None)
        if not ingredient:
            messagebox.showerror("Error", "No se encontró el ingrediente")
            return

        dialog = ctk.CTkToplevel(self)
        dialog.title("Editar Ingrediente")
        dialog.geometry("500x320")
        dialog.transient(self)
        dialog.grab_set()
        dialog.configure(fg_color=COLORS["bg_main"])
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (500 // 2)
        y = (dialog.winfo_screenheight() // 2) - (320 // 2)
        dialog.geometry(f"500x320+{x}+{y}")

        header = ctk.CTkFrame(dialog, fg_color=COLORS["primary"], corner_radius=0, height=62)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(header, text="✏️ Editar Ingrediente", font=("Arial", 16, "bold"), text_color=COLORS["text_light"]).pack(expand=True)

        fields_frame = ctk.CTkFrame(dialog, fg_color=COLORS["bg_card"], corner_radius=10)
        fields_frame.pack(fill="both", expand=True, padx=20, pady=12)

        row0 = ctk.CTkFrame(fields_frame, fg_color="transparent")
        row0.pack(fill="x", padx=15, pady=(15, 5))
        ctk.CTkLabel(row0, text="Nombre:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=140, anchor="w").pack(side="left")
        name_entry = ctk.CTkEntry(row0, width=280, height=36, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        name_entry.insert(0, ingredient["name"])
        name_entry.pack(side="left")

        row1 = ctk.CTkFrame(fields_frame, fg_color="transparent")
        row1.pack(fill="x", padx=15, pady=5)
        ctk.CTkLabel(row1, text="Cantidad:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=140, anchor="w").pack(side="left")
        quantity_entry = ctk.CTkEntry(row1, width=280, height=36, border_color=COLORS["border"], fg_color=COLORS["bg_input"], text_color=COLORS["text_primary"])
        quantity_entry.insert(0, str(ingredient["quantity"]))
        quantity_entry.pack(side="left")

        row2 = ctk.CTkFrame(fields_frame, fg_color="transparent")
        row2.pack(fill="x", padx=15, pady=(5, 15))
        ctk.CTkLabel(row2, text="Unidad:", font=("Arial", 11, "bold"), text_color=COLORS["text_primary"], width=140, anchor="w").pack(side="left")
        UNIDADES = ["Unidades", "Kilogramos", "Gramos", "Litros", "Piezas", "Porciones"]
        unit_var = tk.StringVar()
        unit_combo = ttk.Combobox(row2, textvariable=unit_var, values=UNIDADES, state="readonly", width=28, font=("Arial", 11))
        current_unit = ingredient.get("unit", "Kilogramos")
        unit_combo.set(current_unit if current_unit in UNIDADES else UNIDADES[0])
        unit_combo.pack(side="left", ipady=4)

        def save_changes():
            name = name_entry.get().strip()
            if not name:
                messagebox.showerror("Error", "El nombre es obligatorio", parent=dialog)
                return
            try:
                quantity = float(quantity_entry.get())
            except ValueError:
                messagebox.showerror("Error", "La cantidad debe ser un número válido", parent=dialog)
                return

            unit = unit_var.get()
            db.update_ingredient(ingredient_id, name, quantity, unit, "")
            self.load_ingredients()
            self.refresh_ingredients()
            messagebox.showinfo("Éxito", "Ingrediente actualizado correctamente", parent=dialog)
            dialog.destroy()

        btn_frame = ctk.CTkFrame(dialog, fg_color="transparent")
        btn_frame.pack(pady=10)
        ctk.CTkButton(btn_frame, text="💾 Guardar",  command=save_changes,    height=40, font=("Arial", 12, "bold"), **BUTTON_SUCCESS,width=140).pack(side="left", padx=8)
        ctk.CTkButton(btn_frame, text="❌ Cancelar", command=dialog.destroy,  height=36, font=("Arial", 11, "bold"), **BUTTON_SECONDARY,width=140).pack(side="left", padx=8)

    def delete_ingredient(self):
        """Eliminar un ingrediente — solo admin"""
        if self.current_role != "admin":
            messagebox.showerror("Acceso denegado", "Solo el administrador puede eliminar ingredientes")
            return
        selection = self.ingredients_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Por favor selecciona un ingrediente")
            return
        
        item = self.ingredients_tree.item(selection[0])
        ingredient_id = item["values"][0]
        ingredient_name = item["values"][1]
        
        confirm = messagebox.askyesno(
            "Confirmar eliminación",
            f"¿Estás seguro de que deseas eliminar el ingrediente '{ingredient_name}'?\n\nEsto también eliminará todas las recetas que lo usen."
        )
        
        if confirm:
            db.delete_ingredient(ingredient_id)
            self.load_ingredients()
            self.refresh_ingredients()
            messagebox.showinfo("Éxito", "Ingrediente eliminado correctamente")
    
    def refresh_ingredients(self):
        """Refrescar lista de ingredientes (sin columna Notas)"""
        for item in self.ingredients_tree.get_children():
            self.ingredients_tree.delete(item)
        self.ingredients_tree.tag_configure("even", background="#FAF7F2")
        self.ingredients_tree.tag_configure("odd",  background="#EDE8DF")

        for i, ing in enumerate(self.ingredients):
            qty = ing["quantity"]
            tag = "even" if i % 2 == 0 else "odd"
            self.ingredients_tree.insert("", "end", values=(
                ing["id"],
                ing["name"],
                f"{qty:.2f}",
                ing["unit"]
            ), tags=(tag,))
    
    def load_ingredients(self):
        """Cargar ingredientes desde la base de datos"""
        self.ingredients = db.get_all_ingredients()
    
    # ==================== MODIFICACIÓN DE FUNCIONES DE PRODUCTOS ====================
    
    def open_manage_recipe_dialog(self, product_id, product_name):
        """Abrir diálogo para gestionar la receta de un producto"""
        dialog = ctk.CTkToplevel(self)
        dialog.title(f"Receta - {product_name}")
        dialog.geometry("700x550")
        dialog.transient(self)
        dialog.grab_set()
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (700 // 2)
        y = (dialog.winfo_screenheight() // 2) - (550 // 2)
        dialog.geometry(f"700x550+{x}+{y}")
        
        # Título
        title_label = ctk.CTkLabel(
            dialog,
            text=f"Gestión de Receta: {product_name}",
            font=("Arial", 16, "bold")
        )
        title_label.pack(pady=10)
        
        # Frame para agregar ingredientes
        add_frame = ctk.CTkFrame(dialog)
        add_frame.pack(fill="x", padx=20, pady=10)
        
        ctk.CTkLabel(add_frame, text="Agregar Ingrediente:", font=("Arial", 12, "bold")).pack(pady=5)
        
        ingredient_frame = ctk.CTkFrame(add_frame)
        ingredient_frame.pack(fill="x", pady=5)
        
        ctk.CTkLabel(ingredient_frame, text="Ingrediente:").pack(side="left", padx=5)
        
        # Combobox de ingredientes
        ingredient_names = [ing["name"] for ing in self.ingredients]
        ingredient_combo = ctk.CTkComboBox(
            ingredient_frame,
            values=ingredient_names,
            width=250
        )
        ingredient_combo.pack(side="left", padx=5)
        
        if ingredient_names:
            ingredient_combo.set(ingredient_names[0])
        
        ctk.CTkLabel(ingredient_frame, text="Cantidad:").pack(side="left", padx=5)
        quantity_entry = ctk.CTkEntry(ingredient_frame, width=100)
        quantity_entry.pack(side="left", padx=5)
        
        def add_to_recipe():
            if not ingredient_names:
                messagebox.showwarning("Advertencia", "No hay ingredientes disponibles.\nPrimero debes registrar ingredientes.")
                return
            
            selected_name = ingredient_combo.get()
            try:
                quantity = float(quantity_entry.get())
                if quantity <= 0:
                    messagebox.showerror("Error", "La cantidad debe ser mayor a 0")
                    return
            except ValueError:
                messagebox.showerror("Error", "La cantidad debe ser un número")
                return
            
            # Buscar el ID del ingrediente
            ingredient_id = None
            for ing in self.ingredients:
                if ing["name"] == selected_name:
                    ingredient_id = ing["id"]
                    break
            
            if ingredient_id:
                db.add_recipe_item(product_id, ingredient_id, quantity)
                refresh_recipe_list()
                quantity_entry.delete(0, "end")
        
        ctk.CTkButton(
            ingredient_frame,
            text="Agregar",
            command=add_to_recipe,
            width=110,
            **BUTTON_SUCCESS
        ).pack(side="left", padx=5)
        
        # Lista de ingredientes en la receta
        list_label = ctk.CTkLabel(dialog, text="Ingredientes en la receta:", font=("Arial", 12, "bold"))
        list_label.pack(pady=10)
        
        tree_frame = ctk.CTkFrame(dialog)
        tree_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        columns = ("ID", "Ingrediente", "Cantidad", "Unidad")
        recipe_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=10)
        
        for col in columns:
            recipe_tree.heading(col, text=col)
            recipe_tree.column(col, width=150)
        
        recipe_tree.pack(side="left", fill="both", expand=True)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=recipe_tree.yview)
        scrollbar.pack(side="right", fill="y")
        recipe_tree.configure(yscrollcommand=scrollbar.set)
        
        def refresh_recipe_list():
            for item in recipe_tree.get_children():
                recipe_tree.delete(item)
            
            recipe = db.get_product_recipe(product_id)
            for item in recipe:
                recipe_tree.insert("", "end", values=(
                    item["id"],
                    item["ingredient_name"],
                    f"{item['quantity']:.2f}",
                    item["unit"]
                ))
        
        def delete_from_recipe():
            selection = recipe_tree.selection()
            if not selection:
                messagebox.showwarning("Advertencia", "Selecciona un ingrediente para eliminar")
                return
            
            item = recipe_tree.item(selection[0])
            recipe_id = item["values"][0]
            
            db.delete_recipe_item(recipe_id)
            refresh_recipe_list()
        
        # Botones de acción
        button_frame = ctk.CTkFrame(dialog)
        button_frame.pack(fill="x", padx=20, pady=10)
        
        ctk.CTkButton(
            button_frame,
            text="🗑️ Eliminar Seleccionado",
            command=delete_from_recipe,
            width=170,
            **BUTTON_DANGER
        ).pack(side="left", padx=5)
        
        ctk.CTkButton(
            button_frame,
            text="✅ Cerrar",
            command=dialog.destroy,
            width=150,
            **BUTTON_SECONDARY
        ).pack(side="right", padx=5)
        
        refresh_recipe_list()
    
    # ==================== MODIFICACIÓN DE REPORTES ====================
    
    def update_daily_earnings(self):
        """Actualizar contador de ganancias diarias"""
        current_date = datetime.now().strftime("%Y-%m-%d")
        
        # Si cambió el día, reiniciar el contador
        if current_date != self.today_date:
            self.today_date = current_date
            self.daily_earnings = 0.0
        
        # Calcular ganancias del día actual
        self.daily_earnings = db.get_daily_total(self.today_date)
        
        # Actualizar el label si existe
        if hasattr(self, 'daily_earnings_label'):
            self.daily_earnings_label.configure(text=f"${self.daily_earnings:.2f}")
    
    def register_daily_sale(self, client_name, products_detail, total, invoice_number=None):
        """Registrar una venta en el sistema de ventas diarias"""
        current_date = datetime.now().strftime("%Y-%m-%d")
        current_time = datetime.now().strftime("%H:%M:%S")
        
        db.add_daily_sale(current_date, current_time, client_name, products_detail, total, invoice_number)
        self.update_daily_earnings()

# --- Punto de entrada principal ---
if __name__ == "__main__":
    # Inicializar base de datos (crea tabla de usuarios si no existe)
    db.init_db()

    # Ventana raíz oculta que sirve de ancla para todo el ciclo de vida
    root = ctk.CTk()
    root.withdraw()  # Ocultar — nunca se muestra al usuario

    # Mostrar ventana de login
    login = LoginWindow(root)
    root.wait_window(login)

    # Si el login fue exitoso, abrir la app principal
    if login.current_user:
        app = BillingSystem(
            root,
            current_user=login.current_user,
            current_role=login.current_role
        )
        root.wait_window(app)

    try:
        root.destroy()
    except Exception:
        pass