import tkinter as tk
from tkinter import ttk

import customtkinter as ctk

from app.ui import tema


class UyumluCTkButon(ctk.CTkButton):
    def state(self, statespec=None):
        if statespec is None:
            return (self.cget("state"),)

        if isinstance(statespec, str):
            durumlar = [statespec]
        else:
            durumlar = list(statespec)

        if "disabled" in durumlar:
            self.configure(state="disabled")
        elif "!disabled" in durumlar or "normal" in durumlar:
            self.configure(state="normal")
        return (self.cget("state"),)


def stil_uygula(root: tk.Tk) -> ttk.Style:
    style = ttk.Style(root)
    style.theme_use("clam")

    root.configure(bg=tema.ARKA_PLAN)
    root.option_add("*Background", tema.IKINCIL_ARKA_PLAN)
    root.option_add("*Foreground", tema.METIN_RENGI)
    root.option_add("*TCombobox*Listbox.background", tema.ONIZLEME_ZEMIN)
    root.option_add("*TCombobox*Listbox.foreground", tema.METIN_RENGI)
    root.option_add("*TCombobox*Listbox.selectBackground", tema.VURGU_MOR)
    root.option_add("*TCombobox*Listbox.selectForeground", tema.METIN_RENGI)

    style.configure("Genel.TFrame", background=tema.ARKA_PLAN)
    style.configure("Kabuk.TFrame", background=tema.ARKA_PLAN_ALT)
    style.configure(
        "Panel.TFrame",
        background=tema.PANEL_ARKA_PLAN,
        borderwidth=0,
        relief="flat",
    )
    style.configure(
        "Durum.TFrame",
        background=tema.ZAMAN_CIZELGESI_ARKA_PLAN,
        borderwidth=0,
        relief="flat",
    )

    style.configure(
        "Genel.TLabel",
        background=tema.PANEL_ARKA_PLAN,
        foreground=tema.METIN_RENGI,
        font=tema.YAZI_TIPI,
    )
    style.configure(
        "Baslik.TLabel",
        background=tema.PANEL_ARKA_PLAN,
        foreground=tema.METIN_RENGI,
        font=tema.YAZI_TIPI_BASLIK,
    )
    style.configure(
        "Aciklama.TLabel",
        background=tema.PANEL_ARKA_PLAN,
        foreground=tema.SOLUK_METIN,
        font=tema.YAZI_TIPI,
    )
    style.configure(
        "Karanlik.TNotebook",
        background=tema.KART_ARKA_PLAN,
        borderwidth=0,
        tabmargins=(0, 0, 0, 0),
    )
    style.configure(
        "Karanlik.TNotebook.Tab",
        background=tema.IKINCIL_ARKA_PLAN,
        foreground=tema.SOLUK_METIN,
        padding=(18, 10),
        font=tema.YAZI_TIPI_BASLIK,
        borderwidth=0,
    )
    style.map(
        "Karanlik.TNotebook.Tab",
        background=[("selected", tema.VURGU_MOR_KOYU), ("active", tema.UCUNCUL_ARKA_PLAN)],
        foreground=[("selected", tema.METIN_RENGI), ("active", tema.METIN_RENGI)],
    )
    style.layout("Tabless.Karanlik.TNotebook.Tab", [])
    style.configure(
        "Tabless.Karanlik.TNotebook",
        background=tema.KART_ARKA_PLAN,
        borderwidth=0,
        tabmargins=(0, 0, 0, 0),
    )

    style.configure(
        "Panel.TLabelframe",
        background=tema.PANEL_ARKA_PLAN,
        foreground=tema.METIN_RENGI,
        borderwidth=1,
        relief="flat",
        bordercolor=tema.CERCEVE,
        lightcolor=tema.CERCEVE,
        darkcolor=tema.CERCEVE,
        padding=12,
    )
    style.configure(
        "Panel.TLabelframe.Label",
        background=tema.PANEL_ARKA_PLAN,
        foreground=tema.METIN_RENGI,
        font=tema.YAZI_TIPI_BASLIK,
    )

    style.configure(
        "Arac.TButton",
        background=tema.VURGU_MOR,
        foreground=tema.METIN_RENGI,
        borderwidth=0,
        focusthickness=0,
        focuscolor=tema.VURGU_MOR,
        padding=(12, 10),
        font=tema.YAZI_TIPI,
        anchor="center",
    )
    style.map(
        "Arac.TButton",
        background=[("active", tema.VURGU_MOR_AKTIF), ("pressed", tema.VURGU_MOR_KOYU)],
        foreground=[("disabled", tema.SOLUK_METIN)],
    )

    style.configure(
        "Karanlik.TEntry",
        fieldbackground=tema.ONIZLEME_ZEMIN,
        foreground=tema.METIN_RENGI,
        bordercolor=tema.CERCEVE,
        lightcolor=tema.CERCEVE,
        darkcolor=tema.CERCEVE,
        insertcolor=tema.METIN_RENGI,
        padding=8,
        font=("Segoe UI", 11),
    )
    style.map(
        "Karanlik.TEntry",
        bordercolor=[("focus", tema.CERCEVE_AKTIF)],
        lightcolor=[("focus", tema.CERCEVE_AKTIF)],
        darkcolor=[("focus", tema.CERCEVE_AKTIF)],
    )

    style.configure(
        "Karanlik.TCombobox",
        fieldbackground=tema.ONIZLEME_ZEMIN,
        background=tema.ONIZLEME_ZEMIN,
        foreground=tema.METIN_RENGI,
        arrowcolor=tema.METIN_RENGI,
        bordercolor=tema.CERCEVE,
        lightcolor=tema.CERCEVE,
        darkcolor=tema.CERCEVE,
        padding=7,
        font=("Segoe UI", 11),
    )
    style.map(
        "Karanlik.TCombobox",
        fieldbackground=[("readonly", tema.ONIZLEME_ZEMIN)],
        selectbackground=[("readonly", tema.VURGU_MOR)],
        selectforeground=[("readonly", tema.METIN_RENGI)],
        bordercolor=[("focus", tema.CERCEVE_AKTIF)],
    )

    style.configure(
        "Karanlik.Horizontal.TScale",
        background=tema.PANEL_ARKA_PLAN,
        troughcolor=tema.ONIZLEME_ZEMIN,
        bordercolor=tema.CERCEVE,
        lightcolor=tema.VURGU_MOR,
        darkcolor=tema.VURGU_MOR,
    )
    style.configure(
        "Switch.TCheckbutton",
        background=tema.PANEL_ARKA_PLAN,
        foreground=tema.METIN_RENGI,
        font=("Segoe UI", 11),
        indicatorcolor=tema.ONIZLEME_ZEMIN,
        indicatormargin=4,
        padding=2,
    )
    style.map(
        "Switch.TCheckbutton",
        background=[("active", tema.PANEL_ARKA_PLAN)],
        foreground=[("active", tema.METIN_RENGI)],
        indicatorcolor=[("selected", tema.VURGU_MOR)],
    )

    style.configure(
        "TScrollbar",
        troughcolor=tema.ARKA_PLAN_ALT,
        background=tema.CERCEVE_AKTIF,
        arrowcolor=tema.METIN_RENGI,
        bordercolor=tema.ARKA_PLAN_ALT,
        darkcolor=tema.CERCEVE_AKTIF,
        lightcolor=tema.CERCEVE_AKTIF,
    )
    return style


def buton(parent, metin: str, komut=None, varyant: str = "secondary") -> UyumluCTkButon:
    birincil = varyant == "primary"
    return UyumluCTkButon(
        parent,
        text=metin,
        command=komut,
        width=148 if birincil else 136,
        height=40 if birincil else 38,
        fg_color=tema.VURGU_MOR if birincil else tema.BUTON_IKINCIL,
        hover_color=tema.VURGU_MOR_AKTIF if birincil else tema.UCUNCUL_ARKA_PLAN,
        text_color=tema.METIN_RENGI,
        border_width=1,
        border_color=tema.VURGU_MOR if birincil else tema.CERCEVE,
        corner_radius=9,
        font=("Segoe UI Semibold", 12),
        border_spacing=3,
        anchor="center",
    )


def ctk_ana_buton(parent, metin: str, komut=None, genislik: int | None = None) -> ctk.CTkButton:
    return ctk.CTkButton(
        parent,
        text=metin,
        command=komut,
        width=genislik or 0,
        height=40,
        fg_color=tema.VURGU_MOR,
        hover_color=tema.VURGU_MOR_AKTIF,
        text_color=tema.METIN_RENGI,
        corner_radius=14,
    )


def ctk_ikincil_buton(parent, metin: str, komut=None, genislik: int | None = None) -> ctk.CTkButton:
    return ctk.CTkButton(
        parent,
        text=metin,
        command=komut,
        width=genislik or 0,
        height=40,
        fg_color=tema.IKINCIL_ARKA_PLAN,
        hover_color=tema.UCUNCUL_ARKA_PLAN,
        text_color=tema.METIN_RENGI,
        border_width=1,
        border_color=tema.CERCEVE,
        corner_radius=14,
    )


def ctk_ikon_butonu(parent, metin: str, komut=None, aktif: bool = False) -> ctk.CTkButton:
    return ctk.CTkButton(
        parent,
        text=metin,
        command=komut,
        width=52,
        height=52,
        fg_color=tema.VURGU_MOR if aktif else tema.IKINCIL_ARKA_PLAN,
        hover_color=tema.VURGU_MOR_AKTIF if aktif else tema.UCUNCUL_ARKA_PLAN,
        text_color=tema.METIN_RENGI if aktif else tema.SOLUK_METIN,
        corner_radius=18,
        border_width=0 if aktif else 1,
        border_color=tema.CERCEVE,
    )


def ctk_segment_buton(parent, metin: str, komut=None, aktif: bool = False, genislik: int = 108) -> ctk.CTkButton:
    return ctk.CTkButton(
        parent,
        text=metin,
        command=komut,
        width=genislik,
        height=34,
        fg_color=tema.VURGU_MOR if aktif else tema.SEGMENT_ARKA_PLAN,
        hover_color=tema.VURGU_MOR_AKTIF if aktif else tema.UCUNCUL_ARKA_PLAN,
        text_color=tema.METIN_RENGI if aktif else tema.SOLUK_METIN,
        corner_radius=tema.INCE_KOSE_YARICAPI,
        border_width=0 if aktif else 1,
        border_color=tema.CERCEVE,
    )


def ctk_deger_kaydi(parent, baslik: str, deger: str, baslangic: float) -> tuple[ctk.CTkFrame, ctk.CTkSlider]:
    kapsayici = ctk.CTkFrame(
        parent,
        fg_color=tema.YUMUSAK_KART_ARKA_PLAN,
        corner_radius=tema.INCE_KOSE_YARICAPI,
        border_width=1,
        border_color=tema.CERCEVE,
    )
    ust = ctk.CTkFrame(kapsayici, fg_color="transparent")
    ust.pack(fill="x", padx=12, pady=(10, 4))
    ctk.CTkLabel(ust, text=baslik, text_color=tema.METIN_RENGI, font=("Segoe UI", 12)).pack(side="left")
    ctk.CTkLabel(ust, text=deger, text_color=tema.SOLUK_METIN, font=("Segoe UI", 11)).pack(side="right")
    kaydirici = ctk.CTkSlider(
        kapsayici,
        from_=0,
        to=100,
        number_of_steps=100,
        progress_color=tema.VURGU_MOR,
        button_color=tema.VURGU_MOR_AKTIF,
        button_hover_color=tema.VURGU_MOR,
        fg_color=tema.SEGMENT_ARKA_PLAN,
    )
    kaydirici.pack(fill="x", padx=12, pady=(0, 12))
    kaydirici.set(baslangic)
    return kapsayici, kaydirici
