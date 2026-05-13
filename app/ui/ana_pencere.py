import tkinter as tk
from tkinter import ttk

import customtkinter as ctk

from app.ui import tema
from app.ui.bilesenler import (
    ctk_ana_buton,
    ctk_ikon_butonu,
    ctk_ikincil_buton,
    ctk_segment_buton,
    stil_uygula,
)
from app.ui.fotograf_sekmesi import FotografSekmesi
from app.ui.video_sekmesi import VideoSekmesi


class MedyaDuzenleyiciUygulamasi:
    def __init__(self) -> None:
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.pencere = ctk.CTk(fg_color=tema.ARKA_PLAN)
        self.pencere.title("Karanlık Kare")
        self.pencere.geometry(f"{tema.PENCERE_GENISLIK}x{tema.PENCERE_YUKSEKLIK}")
        self.pencere.minsize(1320, 820)
        self.pencere.protocol("WM_DELETE_WINDOW", self._uygulamayi_kapat)

        stil_uygula(self.pencere)

        self.durum_metni = tk.StringVar(value="Uygulama hazır.")
        self.aktif_modul_metni = tk.StringVar(value="Fotoğraf modülü aktif")
        self.aktif_panel_metni = tk.StringVar(value="Fotoğraf Stüdyosu")
        self._ikon_dugmeleri: list[ctk.CTkButton] = []
        self._segment_dugmeleri: list[ctk.CTkButton] = []
        self._ana_yapiyi_kur()

    def _ana_yapiyi_kur(self) -> None:
        ana = ctk.CTkFrame(self.pencere, fg_color="transparent")
        ana.pack(fill="both", expand=True, padx=12, pady=12)
        ana.grid_columnconfigure(1, weight=1)
        ana.grid_rowconfigure(0, weight=1)

        self._ikon_sidebar_kur(ana)
        self._ana_icerik_kur(ana)

    def _ikon_sidebar_kur(self, parent) -> None:
        ikon_panel = ctk.CTkFrame(
            parent,
            width=tema.IKON_SIDEBAR_GENISLIK,
            fg_color=tema.SIDEBAR_ARKA_PLAN,
            corner_radius=tema.KART_KOSE_YARICAPI,
            border_width=1,
            border_color=tema.CERCEVE,
        )
        ikon_panel.grid(row=0, column=0, sticky="ns", padx=(0, 10))
        ikon_panel.grid_propagate(False)
        ikon_panel.grid_rowconfigure(6, weight=1)

        ctk.CTkLabel(
            ikon_panel,
            text="KK",
            text_color=tema.METIN_RENGI,
            font=("Segoe UI Semibold", 16),
        ).grid(row=0, column=0, padx=8, pady=(14, 12))

        self._ikon_dugmeleri = [
            ctk_ikon_butonu(ikon_panel, "🖼", lambda: self._sekme_sec(0), aktif=True),
            ctk_ikon_butonu(ikon_panel, "🎬", lambda: self._sekme_sec(1)),
            ctk_ikon_butonu(ikon_panel, "💾", self._projeyi_kaydet),
        ]
        for indeks, dugme in enumerate(self._ikon_dugmeleri, start=1):
            dugme.grid(row=indeks, column=0, padx=8, pady=7)

    def _ana_icerik_kur(self, parent) -> None:
        icerik = ctk.CTkFrame(parent, fg_color="transparent")
        icerik.grid(row=0, column=1, sticky="nsew")
        icerik.grid_columnconfigure(0, weight=1)
        icerik.grid_rowconfigure(0, weight=1)

        self._govde_kur(icerik)
        self._durum_cubugu_kur(icerik)

    def _govde_kur(self, parent) -> None:
        govde = ctk.CTkFrame(parent, fg_color="transparent")
        govde.grid(row=0, column=0, sticky="nsew")
        govde.grid_columnconfigure(0, weight=1)
        govde.grid_rowconfigure(0, weight=1)

        merkez = ctk.CTkFrame(
            govde,
            fg_color=tema.KART_ARKA_PLAN,
            corner_radius=tema.KART_KOSE_YARICAPI,
            border_width=1,
            border_color=tema.CERCEVE,
        )
        merkez.grid(row=0, column=0, sticky="nsew")
        merkez.grid_columnconfigure(0, weight=1)
        merkez.grid_rowconfigure(1, weight=1)

        merkez_ust = ctk.CTkFrame(merkez, fg_color="transparent")
        merkez_ust.grid(row=0, column=0, sticky="ew", padx=12, pady=(10, 4))
        merkez_ust.grid_columnconfigure(1, weight=1)

        segment_kapsayici = ctk.CTkFrame(
            merkez_ust,
            fg_color=tema.SEGMENT_ARKA_PLAN,
            corner_radius=tema.INCE_KOSE_YARICAPI,
            border_width=1,
            border_color=tema.CERCEVE,
        )
        segment_kapsayici.grid(row=0, column=0, sticky="w")
        self._segment_dugmeleri = [
            ctk_segment_buton(segment_kapsayici, "Fotoğraf", lambda: self._sekme_sec(0), aktif=True),
            ctk_segment_buton(segment_kapsayici, "Video", lambda: self._sekme_sec(1)),
        ]
        for indeks, dugme in enumerate(self._segment_dugmeleri):
            dugme.grid(row=0, column=indeks, padx=4, pady=4)

        ctk.CTkLabel(
            merkez_ust,
            textvariable=self.aktif_panel_metni,
            text_color=tema.SOLUK_METIN,
            font=("Segoe UI", 12),
        ).grid(row=0, column=1, sticky="w", padx=12)

        aksiyonlar = ctk.CTkFrame(merkez_ust, fg_color="transparent")
        aksiyonlar.grid(row=0, column=2, sticky="e")
        ctk_ikincil_buton(aksiyonlar, "Projeyi Kaydet", self._projeyi_kaydet, genislik=132).grid(
            row=0, column=0, padx=(0, 8)
        )
        ctk_ana_buton(aksiyonlar, "Dışa Aktar", self._disa_aktar, genislik=132).grid(row=0, column=1)

        notebook_kapsayici = tk.Frame(
            merkez,
            bg=tema.KART_ARKA_PLAN,
            highlightthickness=0,
            bd=0,
        )
        notebook_kapsayici.grid(row=1, column=0, sticky="nsew", padx=6, pady=(0, 4))
        notebook_kapsayici.grid_columnconfigure(0, weight=1)
        notebook_kapsayici.grid_rowconfigure(0, weight=1)

        self.sekme_alani = ttk.Notebook(notebook_kapsayici, style="Tabless.Karanlik.TNotebook")
        self.sekme_alani.grid(row=0, column=0, sticky="nsew")

        self.fotograf_sekmesi = FotografSekmesi(self.sekme_alani, self.durum_guncelle)
        self.video_sekmesi = VideoSekmesi(self.sekme_alani, self.durum_guncelle)
        self.sekme_alani.add(self.fotograf_sekmesi, text="Fotoğraf")
        self.sekme_alani.add(self.video_sekmesi, text="Video")
        self.sekme_alani.bind("<<NotebookTabChanged>>", self._sekme_degisti)

    def _durum_cubugu_kur(self, parent) -> None:
        durum = ctk.CTkFrame(parent, fg_color="transparent", height=24)
        durum.grid(row=1, column=0, sticky="ew", pady=(4, 0))
        ctk.CTkLabel(
            durum,
            textvariable=self.durum_metni,
            text_color=tema.SOLUK_METIN,
            font=("Segoe UI", 11),
        ).pack(anchor="w", padx=4)

    def _sekme_sec(self, indeks: int) -> None:
        self.sekme_alani.select(indeks)
        self._yan_menu_secimi_guncelle(indeks)

    def _yan_menu_secimi_guncelle(self, secili_indeks: int) -> None:
        for indeks, dugme in enumerate(self._ikon_dugmeleri[:2]):
            aktif = indeks == secili_indeks
            dugme.configure(
                fg_color=tema.VURGU_MOR if aktif else tema.IKINCIL_ARKA_PLAN,
                hover_color=tema.VURGU_MOR_AKTIF if aktif else tema.UCUNCUL_ARKA_PLAN,
                text_color=tema.METIN_RENGI if aktif else tema.SOLUK_METIN,
                border_width=0 if aktif else 1,
                border_color=tema.CERCEVE,
            )
        for indeks, dugme in enumerate(self._segment_dugmeleri):
            aktif = indeks == secili_indeks
            dugme.configure(
                fg_color=tema.VURGU_MOR if aktif else tema.SEGMENT_ARKA_PLAN,
                hover_color=tema.VURGU_MOR_AKTIF if aktif else tema.UCUNCUL_ARKA_PLAN,
                text_color=tema.METIN_RENGI if aktif else tema.SOLUK_METIN,
                border_width=0 if aktif else 1,
                border_color=tema.CERCEVE,
            )

    def _aktif_sekme_metni(self) -> str:
        return self.sekme_alani.tab(self.sekme_alani.select(), "text")

    def _sekme_degisti(self, _event=None) -> None:
        secili = self._aktif_sekme_metni()
        self.aktif_modul_metni.set(f"{secili} çalışma alanı açık")
        self.aktif_panel_metni.set(f"{secili} Stüdyosu" if secili == "Fotoğraf" else f"{secili} Kurgu")
        self._yan_menu_secimi_guncelle(self.sekme_alani.index(self.sekme_alani.select()))
        self.durum_guncelle(f"{secili} sekmesi görüntüleniyor.")

    def _projeyi_kaydet(self) -> None:
        secili = self._aktif_sekme_metni()
        self.durum_guncelle(
            f"{secili} için proje oturumu kaydetme altyapısı henüz eklenmedi. Mevcut kayıt akışları kullanılabilir."
        )

    def _disa_aktar(self) -> None:
        secili = self.sekme_alani.nametowidget(self.sekme_alani.select())
        if hasattr(secili, "disa_aktar"):
            secili.disa_aktar()
            return
        if hasattr(secili, "kaydet"):
            secili.kaydet()
            return
        self.durum_guncelle("Bu sekme için dışa aktarma işlemi bulunamadı.")

    def durum_guncelle(self, mesaj: str) -> None:
        self.durum_metni.set(mesaj)
        self.pencere.update_idletasks()

    def _uygulamayi_kapat(self) -> None:
        self.video_sekmesi.kapat()
        self.pencere.destroy()

    def calistir(self) -> None:
        self.pencere.mainloop()
