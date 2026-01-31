import unittest
from unittest.mock import MagicMock, patch
from logic import GameLogic, baca_riwayat, SaveNama
import os

"""
UNIT TEST IN BERFUNGSI UNTUK MEMERIKSA APAKAH LOGIKA YANG DIGUNAKAN BERJALAN DENGAN SEMESTINYA ATAU TIDAK. TERDIRI DARI 8 TEST 
YAITU TEST UNTUK MEMASTIKAN SKOR PLAYER SELALU DIMULAI DARI NOL, MEMASTIKAN SKOR PLAYER 1 DAN PLAYER 2 BERTAMBAH KETIKA PLAYER 
MENANG SATU BABAK, MENGUJI VALIDASI TEMBAKAN SETELAH ABA ABA MUNCUL, MEMASTIKAN GAME OVER BERJALAN DENGAN LANCAR, MENGUJI FUNGSI 
BACA_RIWAYAT() TIDAK ERROR KETIKA FILE CSV BELUM ADA, MEMASTIKAN NAMA PLAYER BERHASIL DISIMPAN JIKA VALID, DAN MEMASTIKAN 
VALIDASI BERJALAN SAAT NAMA KOSONG
"""

class MockCanvas:
    # Mock Canvas untuk menggantikan Tkinter Canvas
    def __init__(self):
        self.after = MagicMock()
        self.after_cancel = MagicMock()
        self.itemconfig = MagicMock()
        self.itemcget = MagicMock(return_value="TestPlayer")
        self.bind = MagicMock()
        self.unbind = MagicMock()
        self.focus_set = MagicMock()

        # ID palsu
        self.karakter1_id = 1
        self.karakter2_id = 2
        self.karakter_1_nembak = "nembak1"
        self.karakter_2_nembak = "nembak2"
        self.karakter1_mati = "mati1"
        self.karakter2_mati = "mati2"

        self.nyawa1_id = 10
        self.nyawa2_id = 11
        self.nyawa0 = "nyawa0"
        self.nyawa1 = "nyawa1"
        self.nyawa2 = "nyawa2"
        self.nyawa3 = "nyawa3"

        self.aba_id = 20
        self.layar_gelap_id = 30
        self.winner_id = 40
        self.skor1_id = 50
        self.skor2_id = 60
        self.nama_player1 = 70
        self.nama_player2 = 71

class MockWindow:
    def __init__(self):
        self.halaman_menu = MagicMock()

class TestGameLogic(unittest.TestCase):

    def setUp(self):
        self.canvas = MockCanvas()
        self.window = MockWindow()
        self.game = GameLogic(self.canvas, self.window)
        self.game.timer_aba = MagicMock()

    def test_awal_skor_nol(self): # test untuk memastikan skor player dimulai dari nol setiap game dimulai
        self.assertEqual(self.game.skor_player1, 0)
        self.assertEqual(self.game.skor_player2, 0)

    def test_babak_game_tambah_skor_player1(self): # test untuk memastikan player yang memenangkan babak mendapatkan skor
        self.game.babak_game(1)
        self.assertEqual(self.game.skor_player1, 1)

    def test_babak_game_tambah_skor_player2(self):
        self.game.babak_game(2)
        self.assertEqual(self.game.skor_player2, 1)

    def test_game_over_saat_skor_3(self): # test untuk memastikan apakah game overnya berjalan dengan baik saat salah satu skor player = 3
        self.game.skor_player1 = 2

        # spy ke method simpan_riwayat
        self.game.simpan_riwayat = MagicMock()

        self.game.babak_game(1)

        # setelah game over skor di-reset
        self.assertEqual(self.game.skor_player1, 0)
        self.assertEqual(self.game.skor_player2, 0)

        # memastikan riwayat disimpan
        self.game.simpan_riwayat.assert_called_once()

        # memastikan text winner diset
        self.canvas.itemconfig.assert_any_call(
            self.canvas.winner_id,
            text="PLAYER 1\nWIN",
            state="normal"
        )


    def test_check_tembak_setelah_aba(self): # test untuk memastikan apakah tembakan yang dilakukan setalah aba aba muncul dianggap sah
        self.game.status_aba = True
        self.game.check_tembak(None, player=1)
        self.canvas.itemconfig.assert_called()

class TestRiwayat(unittest.TestCase):

    def setUp(self):
        if os.path.exists("riwayat_game.csv"):
            os.remove("riwayat_game.csv")

    def test_baca_riwayat_file_kosong(self): # test untuk memastikan method baca riwayat tidak error ketika file ynag dibaca berupa file kosong
        data = baca_riwayat()
        self.assertEqual(data, [])

class TestSaveNama(unittest.TestCase):

    def test_simpan_nama_valid(self): # test untuk memastikan method simpan nama bekerja
        mock = SaveNama()
        mock.input_nama_1 = MagicMock(get=MagicMock(return_value="A"))
        mock.input_nama_2 = MagicMock(get=MagicMock(return_value="B"))
        mock.window_nplayer = MagicMock()
        mock.label_info = MagicMock()

        hgame = MagicMock()
        mock.simpan_nama(hgame)

        hgame.itemconfig.assert_called()

    def test_simpan_nama_kosong(self): # test untuk memastikan apakah akan terjadi error ketika nama yang di input pengguna kosong
        mock = SaveNama()
        mock.input_nama_1 = MagicMock(get=MagicMock(return_value=""))
        mock.input_nama_2 = MagicMock(get=MagicMock(return_value=""))
        mock.label_info = MagicMock()

        hgame = MagicMock()
        mock.simpan_nama(hgame)

        mock.label_info.config.assert_called()

if __name__ == "__main__":
    unittest.main()