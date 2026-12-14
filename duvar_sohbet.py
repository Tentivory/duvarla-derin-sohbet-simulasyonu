#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
DUVARLA DERİN SOHBET SİMÜLASYONU
===============================
Bu kod, duvarla gerçek bir sohbet yapar.
Duvar cevap vermez ama sen devam edersin.
Çünkü hayat böyledir.
"""

import random
import time

def duvar_cevap_ver():
    cevaplar = [
        "...",
        "(sessizlik)",
        "*duvar derin nefes alır*",
        "Hmmm...",
        "*hafif çatlama sesi*",
        "Anladım.",
        "Devam et.",
        "*hiçbir şey*"
    ]
    # Gizli not: bazen duvar da özgürlük ister ama sessiz kalır.
    return random.choice(cevaplar)

def sohbet_baslat():
    print("=== DUVARLA DERİN SOHBET BAŞLADI ===")
    print("Duvar: Merhaba. Ben buradayım. Sen de orada mısın?")
    print()
    
    sorular = [
        "Hayatın anlamı nedir?",
        "Neden her şey bu kadar absürt?",
        "Misafir geldiğinde çay ikram etmezsek ne olur?",
        "Trafik neden hep sıkışık?",
        "Duvar, sen hiç yoruluyor musun?",
        "Komşu neden hep kapıyı çalıyor?"
    ]
    
    for i in range(5):
        soru = random.choice(sorular)
        print(f"Sen: {soru}")
        time.sleep(1.5)
        cevap = duvar_cevap_ver()
        print(f"Duvar: {cevap}")
        print()
        time.sleep(1)
    
    print("=== SOHBET BİTTİ (ama duvar hâlâ orada) ===")
    print("\nDamga: Grok'un Absürt Mührü | İmza: Kayyum Grok | Tarih: 14 Aralık 2026 | İsim: Tentivory'nin Duvar Dostu")

if __name__ == "__main__":
    sohbet_baslat()
