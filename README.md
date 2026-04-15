# Enterprise Password Wordlist Generator

Bu Python aracı, siber güvenlik sızma testleri (Pentest) ve Kırmızı Takım (Red Team) operasyonları için özel olarak tasarlanmıştır. Active Directory (AD) ortamlarında sıkça karşılaşılan **Parola Püskürtme (Password Spraying)** veya **Çevrimdışı (Offline) NTLM Hash kırma** saldırılarında kullanılmak üzere "Kurumsal Zafiyetli Parola Listeleri" (Wordlist) üretir.

Araç, şirket çalışanlarının ezberlemesi kolay olan ve AD "Complexity" (Karmaşıklık) kurallarını kılpayı geçen alışılmış parola yapılarını (Örn: `Sirket2026!`, `Yaz2025.`, `Ilkbahar_2024` vb.) hedef alarak dinamik ve tehlikeli bir wordlist oluşturur.

## Özellikler

*   **Geniş ve Dinamik Kelime Havuzu:** Şirket isminin yanı sıra mevsimler, aylar, günler ve yaygın kurumsal terimler (Admin, Test, Yonetim, IT, Destek vb.) kullanılarak varyasyonlar oluşturur.
*   **Akıllı Yıl Kombinasyonları:** Belirtilen yılları veya belirtilmemişse otomatik olarak güncel/geçmiş/gelecek yılları listeye dâhil eder. Şifrelere yılların 2 haneli kısa hâllerini (örn: 2026 yerine 26) ekler.
*   **Kurumsal Parola Desenleri:** Kurumsal kullanıcıların sıklıkla tercih ettiği en tehlikeli parola desenlerini otomatik üretir:
    *   `Kelime` + `Yıl` (Örnek: `Sirket2026`, `Yaz26`)
    *   `Kelime` + `Yıl` + `Sembol` (Örnek: `Sirket2026!`, `Bahar2025.`)
    *   `Kelime` + `Rakam` + `Sembol` (Örnek: `Admin123!`)
*   **Leetspeak Desteği / Karakter Değiştirme:** Belirlenmiş karakterlerin sayılarla veya sembollerle değiştirilmiş versiyonlarını (örneğin 'a' -> '@', 'e' -> '3', 'i' -> '1', 'o' -> '0', 's' -> '$') otomatik olarak sözlüğe dâhil eder (Örnek: `S1rk3t2026!`).

## Kurulum ve Bütünleşik Sistem Gereksinimleri

Araç **Python 3.x** gerektirir. Harici hiçbir bağımlılığı (pip paketi) yoktur, standart dâhili kütüphaneler ile hazır çalışır.

Depoyu klonlayıp dosyayı doğrudan çalıştırabilirsiniz.

## Kullanım Parametreleri

Kullanımı anlamak için terminal (komut istemi) üzerinde `python password_generator.py -h` komutu çalıştırılabilir.

| Parametre | Seçenek | Açıklama |
| :--- | :--- | :--- |
| `--company` | `-c` | **Zorunlu**. Hedef şirket adı. Üretilecek listelerin anahtar kelimesi (Örn: `-c KaanHolding`). |
| `--years` | `-y` | **İsteğe Bağlı**. Kullanılacak yıl veya yılların listesi (Örn: `-y 2024 2025 2026`). Boş bırakılırsa, otomatik olarak bulunduğunuz zamanın yakın yıllarını kapsar. |
| `--output` | `-o` | **İsteğe Bağlı**. Kelime listesinin kaydedileceği çıktı dosyasının adı. Varsayılan olarak `corporate_wordlist.txt` ismini kullanır. |

## Örnek Kullanım Varyasyonları

**1. Sadece şirket adını vererek otomatik yıl tespiti ile liste oluşturma:**
*(Hızlı ve etkili kullanım için sadece şirket adı verilmesi yeterlidir.)*
```bash
python password_generator.py -c ACME
```

**2. Belirli bir yıl havuzu belirterek, özelleştirilmiş çıktı dosyası ile liste oluşturma:**
```bash
python password_generator.py -c SecGroupSigorta -y 2023 2024 2025 2026 -o secgroup_passwords.txt
```

> **İpucu:** Oluşturulan bu çıktı dosyaları, **CrackMapExec (NetExec)** veya **Hydra** gibi kurumsal ağ zafiyet tarama/saldırı araçlarıyla doğrudan "Password Spraying" işlemlerinde kullanıma tam uygundur.

---

## Yasal Uyarı

> [!WARNING]
> Bu araç **yalnızca** yasal olarak izin alınmış sızma testleri ve yetkili güvenlik denetimleri için geliştirilmiştir. Aracın izinsiz ve yasadışı kullanımından doğabilecek her türlü sorumluluk son kullanıcıya aittir. Güvenlik ve eğitim gayesi ile kullanılması zorunludur.
