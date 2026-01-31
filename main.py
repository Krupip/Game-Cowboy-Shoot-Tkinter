import tkinter as tk
from tkinter import ttk
from logic import MenampilkanHalaman, HitungMundur, GameLogic, SaveNama, baca_riwayat
from tkinter import PhotoImage

WIDTH_WINDOW=1200 #cnth konstanta
HEIGHT_WINDOW=780

class Game(tk.Tk):
    def __init__(self):
        super().__init__()

        # buat halaman
        self.halaman_menu=HalamanMenu(self)
        self.halaman_game=HalamanGame(self)
        self.halaman_loading=HalamanLoading(self)

        # memasukkan variabel ke logic.py
        self.htg_mndur=HitungMundur(canvas=self.halaman_loading, window=self, halaman_tujuan=self.halaman_game)
        
        # memasukkan variabel ke logic.py
        self.kasih_aba=GameLogic(self.halaman_game, self) # cnth objek
        
        # window
        width_screen=self.winfo_screenwidth() # cnth variabel
        x=int((width_screen/2)-(1200/2)) # cnth tipe data dan konversi data; cnth operator
        self.geometry(f"{WIDTH_WINDOW}x{HEIGHT_WINDOW}+{x}+0")
        self.resizable(False, False)
        self.title("Cowboy Shoot!")

        # menampilkan halaman menu
        MenampilkanHalaman.tampilkan(self, self.halaman_menu)

class HalamanMenu(tk.Canvas):
    def __init__(self, window):
        self.window=window
        super().__init__(window)

        # background halaman
        self.background_menu=PhotoImage(file="Image/background_menu.png")
        self.create_image(0,0,image=self.background_menu,anchor="nw")

        # judul game
        self.create_text(600, 240, text="COWBOY\nSHOOT!", font=("Trebuchet MS", 43, "bold"), fill="black", anchor="center", justify="center")
        self.create_text(600, 320, text="By: Krupip", font=("Segoe UI Light", 20), fill="black", anchor="center", justify="center")

        # tombol play
        button_play=tk.Button(self, text="Play", width=20, height=3, command= lambda: window.htg_mndur.mulai_game())
        button_play.place(relx=0.5, rely=0.5, anchor="center")

        # tombol ganti nama
        button_nama=tk.Button(self, text="Nama Player", width=20, height=3, command=self.window_nama)
        button_nama.place(relx=0.5, rely=0.6, anchor="center")

        # tombol riwayat game
        history_button=tk.Button(self, text="Riwayat Game", width=20, height=3, command=self.window_riwayat)
        history_button.place(relx=0.5, rely=0.7, anchor="center")
    
    def window_nama(self): # cnth method
        # mengatur window
        width_screen=self.winfo_screenwidth()
        height_screen=self.winfo_screenheight()
        y=int((height_screen/2)-(200/2))
        x=int((width_screen/2)-(300/2))

        # menampilkan window
        self.window_nplayer=tk.Toplevel(self)
        self.window_nplayer.title("Nama Player")
        self.window_nplayer.geometry(f"300x200+{x}+{y}")
        self.window_nplayer.resizable(False, False)

        # isi nama player 1
        label_1=tk.Label(self.window_nplayer, text="Nama Player 1")
        label_1.pack(pady=10)
        self.input_nama_1=tk.Entry(self.window_nplayer)
        self.input_nama_1.pack()

        # isi nama player 1
        label_2=tk.Label(self.window_nplayer, text="Nama Player 2")
        label_2.pack(pady=10)
        self.input_nama_2=tk.Entry(self.window_nplayer)
        self.input_nama_2.pack()

        # tombol save
        save_button=tk.Button(self.window_nplayer, text="Simpan", command=lambda:SaveNama.simpan_nama(self, self.window.halaman_game))
        save_button.pack(pady=10)

        # label info
        self.label_info=tk.Label(self.window_nplayer, text="")
        self.label_info.pack()
    
    def window_riwayat(self):
        # window
        window = tk.Toplevel(self)
        window.title("Riwayat Game")

        width_screen=self.winfo_screenwidth()
        height_screen=self.winfo_screenheight()
        y=int((height_screen/2)-(400/2))
        x=int((width_screen/2)-(800/2))
        window.geometry(f"800x400+{x}+{y}")
        window.resizable(False, False)

        # frame utama
        frame = tk.Frame(window)
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        # tabel
        kolom=("waktu", "p1", "p2", "s1", "s2")

        tree=ttk.Treeview(frame, columns=kolom, show="headings")

        # heading
        tree.heading("waktu", text="Waktu")
        tree.heading("p1", text="Player 1")
        tree.heading("p2", text="Player 2")
        tree.heading("s1", text="Skor Player 1")
        tree.heading("s2", text="Skor Player 2")

        # lebar kolom
        tree.column("waktu", width=150, anchor="center")
        tree.column("p1", width=120, anchor="center")
        tree.column("p2", width=120, anchor="center")
        tree.column("s1", width=80, anchor="center")
        tree.column("s2", width=80, anchor="center")

        tree.pack(expand=True)

        # scrollbar
        scrollbar=ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        tree.pack(side="left", fill="both", expand=True)

        # memasukan data ke tabel
        for d in baca_riwayat():
            tree.insert("", 0, values=(
                d["Waktu"],
                d["Player 1"],
                d["Player 2"],
                d["Skor Player 1"],
                d["Skor Player 2"]
            ))

class HalamanGame(tk.Canvas):
    def __init__(self, window):
        super().__init__(window)

        # background halaman
        self.background_menu=PhotoImage(file="Image/background_game.png")
        self.create_image(0,0,image=self.background_menu,anchor="nw")

        # karakter diam
        self.karakter_1=PhotoImage(file="Image/cowboy_netral1.png")
        self.karakter_2=PhotoImage(file="Image/cowboy_netral.png")

        # karakter nembak
        self.karakter_1_nembak=PhotoImage(file="Image/cowboy_nembak1.png")
        self.karakter_2_nembak=PhotoImage(file="Image/cowboy_nembak.png")

        # karakter mati
        self.karakter1_mati=PhotoImage(file="Image/cowboy_mati1.png")
        self.karakter2_mati=PhotoImage(file="Image/cowboy_mati.png")

        # gambar nyawa
        self.nyawa3=PhotoImage(file="Image/3heart1.png")
        self.nyawa2=PhotoImage(file="Image/2heart1.png")
        self.nyawa1=PhotoImage(file="Image/1heart1.png")
        self.nyawa0=PhotoImage(file="Image/0heart1.png")
        self.nyawa1_id=self.create_image(10, 10, image=self.nyawa3, anchor="nw")
        self.nyawa2_id=self.create_image(1190, 10, image=self.nyawa3, anchor="ne")

        # logo aba aba
        self.aba_aba=PhotoImage(file="Image/aba_aba123.png")
        self.aba_id=self.create_image(600, 180, image=self.aba_aba, state="hidden", anchor="center")

        # gambar untuk menggelapkan layar saat game over
        self.game_over=PhotoImage(file="Image/game_over1.png")

        # memunculkan karakter
        self.karakter1_id=self.create_image(25, 250, image=self.karakter_1, anchor="nw")
        self.karakter2_id=self.create_image(800, 250, image=self.karakter_2, anchor="nw")

        # nama player
        self.nama_player1=self.create_text(215, 200, text="Player 1", font=("Trebuchet MS", 43, "bold"), fill="white", anchor="center")
        self.nama_player2=self.create_text(988, 200, text="Player 2", font=("Trebuchet MS", 43, "bold"), fill="white", anchor="center")

        # variabel untuk menyimpan layar gelap
        self.layar_gelap_id=self.create_image(0, 0, image=self.game_over, anchor="nw", state="hidden")

        # variabel untuk menyimpan text pemenang
        self.winner_id=self.create_text(600, 390, text="", font=("Trebuchet MS", 43, "bold"), fill="white", anchor="center", justify="center", state="hidden")

        # variabel untuk menyimpan teks skor
        self.skor1_id=self.create_text(300, 390, text="", font=("Trebuchet MS", 43, "bold"), fill="white", anchor="center", justify="center")
        self.skor2_id=self.create_text(900, 390, text="", font=("Trebuchet MS", 43, "bold"), fill="white", anchor="center", justify="center")

        # tombol back to menu
        button_menu=tk.Button(self, text="Back to menu", width=10, height=2, command= lambda: [window.kasih_aba.ulang_game(), MenampilkanHalaman.tampilkan(window, window.halaman_menu)])
        button_menu.place(relx=0, rely=0.99, anchor="sw", x=10)

class HalamanLoading(tk.Canvas):
    def __init__(self, window):
        super().__init__(window)

        # background halaman
        self.background_loading=PhotoImage(file="Image/background_loading.png")
        self.create_image(0,0,image=self.background_loading,anchor="nw")

        # label hitung mundur
        self.label_angka = self.create_text(600,390,text="", font=("Trebuchet MS", 43, "bold"), fill="white", anchor="center", justify="center")

if __name__ == "__main__":
    App=Game()
    App.mainloop()