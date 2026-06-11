import sys
import os

# Python'a ana proje klasörünün yerini gösteriyoruz
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.calculator import add

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(5, 5) == 10

# PR ve Code Review simülasyonu için eklenen yorum satırı