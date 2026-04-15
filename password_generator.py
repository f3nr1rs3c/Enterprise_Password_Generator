#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Enterprise Password Wordlist Generator
--------------------------------------
Bu script, siber güvenlik sızma testleri (Pentest) ve Kırmızı Takım (Red Team) operasyonlarında, 
Active Directory (AD) ortamlarındaki Parola Püskürtme (Password Spraying) veya Çevrimdışı (Offline) 
NTLM Hash kırma saldırılarında kullanılmak üzere "Kurumsal Zafiyetli Parola Listeleri" (Wordlist) üretir.

Oluşturulan şifre kuralları, şirket çalışanlarının ezberlemesi kolay ve AD "Complexity" (Karmaşıklık)
kurallarını kılpayı geçen alışkanlıklarını (Örn: Sirket2026!, Yaz2025., Ilkbahar_2024 vb.) hedefler.

YASAL UYARI: Bu araç yalnızca yasal izin alınmış (yetkili) sızma testleri ve güvenlik denetimleri için kullanılmalıdır.
"""

import itertools
import argparse
from datetime import datetime

def generate_enterprise_passwords(company_name, years, output_file="corporate_wordlist.txt"):
    """Kurumsal şirket bazlı yaygın ve tehlikeli parola kombinasyonlarını oluşturur."""
    
    # Kelime Havuzu (Şirket ismi, Mevsimler, Aylar, Yaygın kurumsal terimler vb.)
    base_words = [
        company_name.capitalize(),  # Sirket
        company_name.lower(),       # sirket
        company_name.upper(),       # SIRKET
        "Admin", "Administrator",
        "Test", "Destek", "Yonetim", "Bilgi", "IT",
        "Yaz", "Kis", "Bahar", "Sonbahar", "Ilkbahar", "Summer", "Winter", "Spring", "Autumn",
        "Ocak", "Subat", "Mart", "Nisan", "Mayis", "Haziran", "Temmuz", "Agustos", "Eylul", "Ekim", "Kasim", "Aralik",
        "Pazartesi", "Cuma", "Haftasonu", "Welcome", "Hosgeldin", "Merhaba", "Sifre", "Parola", "Password",
        company_name[:3].capitalize(), # Şirket isminin ilk 3 harfi (Örn: Sir)
    ]

    # Yıl Kombinasyonları (Şu anki yıl ve etrafı)
    # Argüman verilmezse son 3 yılı ve gelecek yılı otomatik alır
    if not years:
        current_year = datetime.now().year
        years = [str(current_year - 2), str(current_year - 1), str(current_year), str(current_year + 1)]
    
    # 2 Haneli Yıl Kısaltmaları (Örn: 2026 -> 26)
    short_years = [y[-2:] for y in years]
    all_years = years + short_years

    # Karakter Sembolleri (Büyük şirketlerin Password Complexity aşması için çalışanın eklediği yaygın semboller)
    symbols = ["!", ".", "*", "?", "-", "_", "+", "@", "#", "$", "%"]
    
    # Rakam Eklentileri (Yıllar dışında konulan klasik rakamlar)
    numbers = ["1", "12", "123", "1234", "12345", "01", "0", "00", "99", "666"]

    generated_passwords = set()

    print(f"[*] Wordlist üretimi başlatılıyor... Şirket: {company_name}")
    print(f"[*] Hedef Yıllar: {', '.join(years)}")

    # ÜRETİM MANTIĞI (COMBINATIONS)

    for word in base_words:
        added_count = 0
        
        # 1. Desen: Kelime + Yıl (Örn: Sirket2026, Yaz26)
        for year in all_years:
            generated_passwords.add(f"{word}{year}")
            added_count += 1
            
            # 2. Desen: Kelime + Yıl + Sembol (Örn: Sirket2026!, Bahar2025.) -- EN TEHLİKELİ DESEN
            for sym in symbols:
                generated_passwords.add(f"{word}{year}{sym}")
                # 3. Desen: Kelime + Sembol + Yıl (Örn: Sirket!2026)
                generated_passwords.add(f"{word}{sym}{year}")
                added_count += 3

        # 4. Desen: Kelime + Rakam (Örn: Destek123)
        for num in numbers:
            generated_passwords.add(f"{word}{num}")
            # 5. Desen: Kelime + Rakam + Sembol (Örn: Admin123!)
            for sym in symbols:
                generated_passwords.add(f"{word}{num}{sym}")
                generated_passwords.add(f"{word}{sym}{num}")

        # 6. Desen: Sadece Kelime + Sembol (Örn: Yonetim!)
        for sym in symbols:
            generated_passwords.add(f"{word}{sym}")
            generated_passwords.add(f"{word}{sym}{sym}")

    # 7. Desen (Leetspeak / Karakter Değiştirme) - Gelişmiş Şifreleri Kapsama
    # 'a' -> '@', 'e' -> '3', 'i' -> '1', 'o' -> '0', 's' -> '$'
    leet_replacements = {'a': '@', 'e': '3', 'i': '1', 'o': '0', 's': '$'}
    
    leet_passwords = set()
    for pwd in generated_passwords:
        leet_pwd = str(pwd)
        for old, new in leet_replacements.items():
            if old in leet_pwd.lower():
                 leet_pwd = leet_pwd.replace(old, new).replace(old.upper(), new)
        
        # Orijinal bozulmadan listeye Leetspeak verisiyonu eklenir (Örn: S1rk3t2026!)
        if leet_pwd != pwd:
           leet_passwords.add(leet_pwd)

    generated_passwords.update(leet_passwords)

    # Dosyaya Yazma
    print(f"[*] Toplam {len(generated_passwords)} adet benzersiz parola kombinasyonu üretildi.")
    
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            for password in sorted(generated_passwords):
                f.write(password + "\n")
        print(f"[+] Başarılı! Kurumsal Wordlist '{output_file}' konumuna kaydedildi.")
        print(f"[*] CrackMapExec (NetExec) veya Hydra ile Password Spraying'e hazırsınız.")
    except Exception as e:
        print(f"[-] Dosya yazma hatası oluştu: {str(e)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Active Directory Ortamları için Kurumsal Parola (Wordlist) Üretici")
    parser.add_argument("-c", "--company", required=True, help="Hedef Şirketin Adı (Örn: KaanHolding, ACME, SecGroupSigorta vb.)")
    parser.add_argument("-y", "--years", nargs='+', help="Hedef Yıllar (Örn: 2024 2025 2026). Boş bırakılırsa ototmatik son ve gelecek yıl alınır.")
    parser.add_argument("-o", "--output", default="corporate_wordlist.txt", help="Çıkartılacak wordlist dosyasının adı (Varsayılan: corporate_wordlist.txt)")
    
    args = parser.parse_args()
    
    generate_enterprise_passwords(args.company, args.years, args.output)
