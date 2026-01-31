import random
import csv
from datetime import datetime
import os

class MenampilkanHalaman:
    def __init__(self):
        pass
    
    #function untuk menampilkan halaman/frame
    def tampilkan(self, frame):
        # menutup semua halaman yang terbuka sebelum membuka yang baru
        for f in (self.halaman_menu, self.halaman_game, self.halaman_loading):
            f.pack_forget()

        # membuka halaman baru
        frame.pack(fill="both", expand=True)

class HitungMundur:
    def __init__(self, canvas, window, halaman_tujuan):
        self.canvas=canvas
        self.window=window
        self.halaman_tujuan=halaman_tujuan
        self.angka_hitung=3

    def mulai_game(self): #fungsi untuk memulai game dengan countdown
        MenampilkanHalaman.tampilkan(self.window, self.canvas)
        self.hitung_mundur()

    def hitung_mundur(self): # fungsi untuk count down sebelum mulai
        if self.angka_hitung >= 1:
            self.canvas.itemconfig(self.canvas.label_angka, text=self.angka_hitung)
            self.angka_hitung -= 1
            self.canvas.after(1000, self.hitung_mundur)
        elif self.angka_hitung == 0:
            self.canvas.itemconfig(self.canvas.label_angka, text="MULAI")
            self.angka_hitung-=1
            self.canvas.after(1000, self.hitung_mundur)
        else:
            self.angka_hitung=3
            self.window.kasih_aba.prepare()

class GameLogic:
    def __init__(self, canvas, window):
        self.canvas=canvas # cnth atribut
        self.window=window
        self.skor_player1=0
        self.skor_player2=0
        self.timer_aba = None

    def prepare(self): #fungsi untuk persiapan game seperti tombol dan aba aba
        MenampilkanHalaman.tampilkan(self.window, self.canvas)
        
        self.canvas.bind('<a>', lambda event: self.check_tembak(event, player=1))
        self.canvas.bind('<l>', lambda event: self.check_tembak(event, player=2))
        self.canvas.focus_set()
        
        self.status_aba=False
        waktu_aba=random.randint(3000, 7000)
        self.timer_aba=self.canvas.after(waktu_aba, self.kasih_aba)
        
    def kasih_aba(self): #fungsi untuk memunculkan aba aba
        self.status_aba=True
        self.canvas.itemconfig(self.canvas.aba_id, state="normal")

    def ulang_game(self): #fungsi untuk membersihkan setelah dipakai
        self.canvas.after_cancel(self.timer_aba)
        self.canvas.itemconfig(self.canvas.aba_id, state="hidden")

        self.canvas.itemconfig(self.canvas.layar_gelap_id, state="hidden")
        self.canvas.itemconfig(self.canvas.winner_id, state="hidden")
        self.canvas.itemconfig(self.canvas.skor1_id, state="hidden")
        self.canvas.itemconfig(self.canvas.skor2_id, state="hidden")

        self.canvas.itemconfig(self.canvas.karakter1_id, image=self.canvas.karakter_1)
        self.canvas.itemconfig(self.canvas.karakter2_id, image=self.canvas.karakter_2)

    def check_tembak(self, event, player): #fungsi untuk cek siapa yang menembak duluan
        if player == 1: #cnth pengkondisian
            if self.status_aba == True:
                self.canvas.itemconfig(self.canvas.karakter1_id, image=self.canvas.karakter_1_nembak)
                self.player_mati(2)
                self.babak_game(1)
            elif self.status_aba == False:
                self.player_mati(1)
                self.babak_game(2)
        elif player == 2:
            if self.status_aba == True:
                self.canvas.itemconfig(self.canvas.karakter2_id, image=self.canvas.karakter_2_nembak)
                self.player_mati(1)
                self.babak_game(2)
            elif self.status_aba == False:
                self.player_mati(2)
                self.babak_game(1)

    def player_mati(self, player): #fungsi untuk membuat karakter mati
        if player == 1:
            self.canvas.itemconfig(self.canvas.karakter1_id, image=self.canvas.karakter1_mati)
            self.canvas.unbind('<a>')
            self.canvas.unbind('<l>')
        elif player == 2:
            self.canvas.itemconfig(self.canvas.karakter2_id, image=self.canvas.karakter2_mati)
            self.canvas.unbind('<a>')
            self.canvas.unbind('<l>')

    def babak_game(self, player):
        # menggelapkan layar
        self.canvas.itemconfig(self.canvas.layar_gelap_id, state="normal")

        # penambahan skor
        if player==1: self.skor_player1+=1
        elif player==2: self.skor_player2+=1

        # mengubah jumlah nyawa player 1
        if self.skor_player2 == 1:
            self.canvas.itemconfig(self.canvas.nyawa1_id, image=self.canvas.nyawa2)
        elif self.skor_player2 == 2:
            self.canvas.itemconfig(self.canvas.nyawa1_id, image=self.canvas.nyawa1)
        elif self.skor_player2 == 3:
            self.canvas.itemconfig(self.canvas.nyawa1_id, image=self.canvas.nyawa0)

        # mengubah jumlah nyawa player 2
        if self.skor_player1 == 1:
            self.canvas.itemconfig(self.canvas.nyawa2_id, image=self.canvas.nyawa2)
        elif self.skor_player1 == 2:
            self.canvas.itemconfig(self.canvas.nyawa2_id, image=self.canvas.nyawa1)
        elif self.skor_player1 == 3:
            self.canvas.itemconfig(self.canvas.nyawa2_id, image=self.canvas.nyawa0)

        #case untuk game over
        if self.skor_player1 == 3 or self.skor_player2 == 3: 
            self.canvas.itemconfig(self.canvas.winner_id, text=f"PLAYER {player}\nWIN", state="normal")
            self.canvas.itemconfig(self.canvas.skor1_id, text=f"{self.skor_player1}", state="normal")
            self.canvas.itemconfig(self.canvas.skor2_id, text=f"{self.skor_player2}", state="normal")

            self.simpan_riwayat() # menyimpan riwayat game

            self.canvas.after_cancel(self.timer_aba)
            self.canvas.after(3000, self.ulang_game)

            self.skor_player1=0
            self.skor_player2=0

            self.canvas.after(3000, lambda: [MenampilkanHalaman.tampilkan(self.window, self.window.halaman_menu), self.canvas.itemconfig(self.canvas.nyawa1_id, image=self.canvas.nyawa3), self.canvas.itemconfig(self.canvas.nyawa2_id, image= self.canvas.nyawa3)])
        
        #case untuk babak selanjutnya
        elif self.skor_player1 < 3 and self.skor_player2 < 3: 
                self.canvas.after_cancel(self.timer_aba)
                self.canvas.itemconfig(self.canvas.skor1_id, text=f"PLAYER 1\n{self.skor_player1}", state="normal")
                self.canvas.itemconfig(self.canvas.skor2_id, text=f"PLAYER 2\n{self.skor_player2}", state="normal")
                self.canvas.after(2000, self.ulang_game)
                self.canvas.after(2000, self.prepare)

    def simpan_riwayat(self): # fungsi untuk meynimpan riwayat game
        file_name="riwayat_game.csv"
        file_baru=not os.path.exists(file_name)

        with open(file_name, "a", newline="", encoding="utf-8") as file: # cnth file output(save)
            writer=csv.writer(file)

            # header jika file baru
            if file_baru:
                writer.writerow([
                    "Waktu",
                    "Player 1",
                    "Player 2",
                    "Skor Player 1",
                    "Skor Player 2"
                ])
            
            # memasukkan data ke dalam csv
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                self.canvas.itemcget(self.canvas.nama_player1, "text"),
                self.canvas.itemcget(self.canvas.nama_player2, "text"),
                self.skor_player1,
                self.skor_player2
            ])

class SaveNama: #memasukkan nama ke dalam game
    def __init__(self):
        pass

    def simpan_nama(self, hgame):
        self.nama_p1=self.input_nama_1.get()
        self.nama_p2=self.input_nama_2.get()

        try: # cnth exception
            if self.nama_p1 == "" or self.nama_p2 == "":
                raise ValueError("Nama tidak boleh kosong!")
            hgame.itemconfig(hgame.nama_player1, text=self.nama_p1)
            hgame.itemconfig(hgame.nama_player2, text=self.nama_p2)
            self.window_nplayer.destroy()
        except ValueError as e:
            self.label_info.config(text=e, fg="red")

def baca_riwayat(): # cnth fungsi
    data = [] # cnth struktur data
    try:
        with open("riwayat_game.csv", "r", encoding="utf-8") as file: #cnth file input (read)
            reader = csv.DictReader(file)
            for row in reader: # cnth perulangan
                data.append(row)
    except FileNotFoundError:
        pass
    return data