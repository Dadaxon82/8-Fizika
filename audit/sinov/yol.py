# -*- coding: utf-8 -*-
"""Yo'llar: hamma sinov shu yerdan oladi. O'zgartirish uchun muhit o'zgaruvchilari:
F8_ILDIZ — loyiha papkasi, F8_BAZA — sayt manzili (oxirida /), F8_CHIQISH — natijalar papkasi (sayt tashqarisida)."""
import os, tempfile
ILDIZ = (os.environ.get('F8_ILDIZ') or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))).replace('\\', '/')
BAZA = os.environ.get('F8_BAZA', 'http://127.0.0.1:8460/8-Fizika/')
NATIJA = (os.environ.get('F8_CHIQISH') or os.path.join(tempfile.gettempdir(), '8-fizika-sinov')).replace('\\', '/')
os.makedirs(NATIJA, exist_ok=True)
