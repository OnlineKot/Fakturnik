"""Zwykłe powiadomienia wyłączone (zostają ważne ostrzeżenia); EndoDeck startuje po cichu."""
import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from fakturnik import baza as baza_mod
from fakturnik import windows


def test_domyslnie_zwykle_powiadomienia_wylaczone():
    assert baza_mod.DOMYSLNE_USTAWIENIA["powiadomienia_zwykle"] == "0"


def test_endodeck_pomija_gdy_brak_pliku(monkeypatch, tmp_path):
    # udajemy Windows, ale pliku EndoDeck nie ma -> pomijamy po cichu (False), bez wyjątku
    monkeypatch.setattr(windows, "na_windows", lambda: True)
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    assert windows.uruchom_endodeck() is False


def test_endodeck_nic_nie_robi_poza_windows(monkeypatch):
    monkeypatch.setattr(windows, "na_windows", lambda: False)
    assert windows.uruchom_endodeck() is False


def test_endodeck_uruchamia_gdy_plik_jest(monkeypatch, tmp_path):
    monkeypatch.setattr(windows, "na_windows", lambda: True)
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path))
    exe = tmp_path / "Programs" / "EndoDeck" / "EndoDeck.exe"
    exe.parent.mkdir(parents=True)
    exe.write_bytes(b"MZ")  # udawany plik wykonywalny
    wywolania = {}

    class FakePopen:
        def __init__(self, args, **kw):
            wywolania["args"] = args
            wywolania["kw"] = kw

    import subprocess
    monkeypatch.setattr(subprocess, "Popen", FakePopen)
    assert windows.uruchom_endodeck() is True
    assert wywolania["args"][0].endswith("EndoDeck.exe")
    assert wywolania["args"][1] == "--tray"
