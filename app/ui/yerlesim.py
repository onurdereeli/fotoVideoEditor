import tkinter as tk
from tkinter import ttk

from app.ui import tema


class SekmeDuzeni(ttk.Frame):
    def __init__(self, parent: ttk.Notebook, arac_baslik: str, onizleme_baslik: str) -> None:
        super().__init__(parent, style="Kabuk.TFrame", padding=(10, 8, 10, 10))
        self.columnconfigure(0, weight=0, minsize=244)
        self.columnconfigure(1, weight=7)
        self.rowconfigure(0, weight=1)

        self.arac_kapsayici = tk.Frame(
            self,
            bg=tema.PANEL_ARKA_PLAN,
            highlightthickness=0,
            bd=0,
        )
        self.arac_kapsayici.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        self.arac_kapsayici.grid_propagate(False)
        self.arac_kapsayici.configure(width=248)
        self.arac_kapsayici.columnconfigure(0, weight=1)
        self.arac_kapsayici.rowconfigure(1, weight=1)

        arac_ust = ttk.Frame(self.arac_kapsayici, style="Panel.TFrame", padding=(12, 10, 12, 6))
        arac_ust.grid(row=0, column=0, sticky="ew")
        arac_ust.columnconfigure(0, weight=1)
        ttk.Label(arac_ust, text=arac_baslik, style="Baslik.TLabel").grid(row=0, column=0, sticky="w")

        self.arac_tuvali = tk.Canvas(
            self.arac_kapsayici,
            bg=tema.PANEL_ARKA_PLAN,
            highlightthickness=0,
            bd=0,
        )
        self.arac_tuvali.grid(row=1, column=0, sticky="nsew", padx=(0, 4), pady=(0, 2))

        self.arac_kaydirma = ttk.Scrollbar(
            self.arac_kapsayici,
            orient="vertical",
            command=self.arac_tuvali.yview,
        )
        self.arac_kaydirma.place(relx=1.0, x=-5, rely=0.0, y=48, relheight=0.93, anchor="ne")
        self.arac_tuvali.configure(yscrollcommand=self.arac_kaydirma.set)

        self.arac_paneli = ttk.Frame(self.arac_tuvali, style="Panel.TFrame", padding=(12, 6, 12, 12))
        self.arac_paneli.columnconfigure(0, weight=1)
        self._arac_pencere = self.arac_tuvali.create_window((0, 0), window=self.arac_paneli, anchor="nw")
        self.arac_paneli.bind("<Configure>", self._arac_scroll_alani_guncelle)
        self.arac_tuvali.bind("<Configure>", self._arac_genislik_guncelle)

        self._kaydirma_bagla(self.arac_tuvali)
        self._kaydirma_bagla(self.arac_paneli)

        self.onizleme_paneli = tk.Frame(
            self,
            bg=tema.PANEL_ARKA_PLAN,
            highlightthickness=0,
            bd=0,
        )
        self.onizleme_paneli.grid(row=0, column=1, sticky="nsew")
        self.onizleme_paneli.columnconfigure(0, weight=1)
        self.onizleme_paneli.rowconfigure(1, weight=1, minsize=420)

        onizleme_ust = ttk.Frame(self.onizleme_paneli, style="Panel.TFrame", padding=(14, 10, 14, 6))
        onizleme_ust.grid(row=0, column=0, sticky="ew")
        onizleme_ust.columnconfigure(0, weight=1)
        ttk.Label(onizleme_ust, text=onizleme_baslik, style="Baslik.TLabel").grid(row=0, column=0, sticky="w")

        self.onizleme_tugla = tk.Frame(
            self.onizleme_paneli,
            bg=tema.ONIZLEME_ZEMIN,
            highlightthickness=0,
            bd=0,
        )
        self.onizleme_tugla.grid(row=1, column=0, sticky="nsew", padx=6, pady=(0, 6))
        self.onizleme_tugla.rowconfigure(0, weight=1)
        self.onizleme_tugla.columnconfigure(0, weight=1)

        self.onizleme_tuvali = tk.Canvas(
            self.onizleme_tugla,
            bg=tema.ONIZLEME_ZEMIN,
            highlightthickness=0,
            bd=0,
        )
        self.onizleme_tuvali.grid(row=0, column=0, sticky="nsew")

        self.onizleme_y_kaydirma = ttk.Scrollbar(
            self.onizleme_tugla,
            orient="vertical",
            command=self.onizleme_tuvali.yview,
        )
        self.onizleme_y_kaydirma.place(relx=1.0, x=-6, y=8, relheight=0.92, anchor="ne")

        self.onizleme_x_kaydirma = ttk.Scrollbar(
            self.onizleme_tugla,
            orient="horizontal",
            command=self.onizleme_tuvali.xview,
        )
        self.onizleme_x_kaydirma.place(relx=0.0, x=8, rely=1.0, y=-6, relwidth=0.93, anchor="sw")

        self.onizleme_tuvali.configure(
            yscrollcommand=self.onizleme_y_kaydirma.set,
            xscrollcommand=self.onizleme_x_kaydirma.set,
        )

        self.onizleme_etiketi = tk.Label(
            self.onizleme_tugla,
            text="Henüz medya yüklenmedi",
            bg=tema.ONIZLEME_ZEMIN,
            fg=tema.SOLUK_METIN,
            font=tema.YAZI_TIPI_BASLIK,
            justify="center",
        )
        self.onizleme_etiketi.place(relx=0.5, rely=0.5, anchor="center")

    def _arac_scroll_alani_guncelle(self, _event=None) -> None:
        self.arac_tuvali.configure(scrollregion=self.arac_tuvali.bbox("all"))

    def _arac_genislik_guncelle(self, event) -> None:
        self.arac_tuvali.itemconfigure(self._arac_pencere, width=max(event.width - 12, 0))

    def _kaydirma_bagla(self, widget) -> None:
        widget.bind("<MouseWheel>", self._fare_kaydi, add="+")
        widget.bind("<Button-4>", self._fare_kaydi_linux, add="+")
        widget.bind("<Button-5>", self._fare_kaydi_linux, add="+")

    def _fare_kaydi(self, event) -> None:
        self.arac_tuvali.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _fare_kaydi_linux(self, event) -> None:
        if event.num == 4:
            self.arac_tuvali.yview_scroll(-1, "units")
        elif event.num == 5:
            self.arac_tuvali.yview_scroll(1, "units")
