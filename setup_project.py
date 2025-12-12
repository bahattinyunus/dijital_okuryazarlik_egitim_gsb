#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GSB Dijital Okuryazarlık Eğitimi - Proje Kurulum Scripti
======================================================

Bu script, projeyi geliştirmeye başlamak için gerekli ortamı hazırlar.

Yaptığı işlemler:
1. Python versiyon kontrolü
2. Virtual environment oluşturma (opsiyonel)
3. Bağımlılıkların yüklenmesi
4. Dizin yapısının kontrolü
5. İlk indeks oluşturma
6. Sağlık kontrolü

Kullanım:
    python setup_project.py
"""

import os
import sys
import subprocess
import platform
import shutil
from pathlib import Path

# Renkli çıktı için basit ANSI kodları (Windows 10+ ve Linux/Mac için)
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_step(message):
    print(f"\n{Colors.BLUE}🔹 {message}{Colors.ENDC}")

def print_success(message):
    print(f"{Colors.GREEN}✅ {message}{Colors.ENDC}")

def print_warning(message):
    print(f"{Colors.WARNING}⚠️  {message}{Colors.ENDC}")

def print_error(message):
    print(f"{Colors.FAIL}❌ {message}{Colors.ENDC}")

def check_python_version():
    print_step("Python versiyonu kontrol ediliyor...")
    major, minor = sys.version_info[:2]
    if major < 3 or (major == 3 and minor < 8):
        print_error(f"Python 3.8 veya üzeri gereklidir. Mevcut: {major}.{minor}")
        sys.exit(1)
    print_success(f"Python versiyonu uygun: {major}.{minor}")

def install_dependencies():
    print_step("Bağımlılıklar yükleniyor...")
    req_file = Path("requirements.txt")
    if not req_file.exists():
        print_error("requirements.txt bulunamadı!")
        return False
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print_success("Tüm bağımlılıklar yüklendi.")
        return True
    except subprocess.CalledProcessError:
        print_error("Bağımlılık yükleme hatası. Lütfen pip ayarlarınızı kontrol edin.")
        return False

def check_directory_structure():
    print_step("Dizin yapısı kontrol ediliyor...")
    required_dirs = ["ders_notlari", "ornek_calisma", "scripts", "assets"]
    base_path = Path(".")
    
    for d in required_dirs:
        dir_path = base_path / d
        if not dir_path.exists():
            print_warning(f"'{d}' klasörü oluşturuluyor...")
            dir_path.mkdir(exist_ok=True)
        else:
            print_success(f"'{d}' klasörü mevcut.")

def run_health_check():
    print_step("Proje sağlık kontrolü yapılıyor...")
    script_path = Path("scripts/content_report.py")
    if script_path.exists():
        try:
            # Raporu sessizce çalıştır, sadece çıkış kodunu kontrol et veya özet göster
            result = subprocess.run([sys.executable, str(script_path)], capture_output=True, text=True)
            if result.returncode == 0:
                print_success("İçerik raporu başarıyla oluşturuldu.")
                # Sonuçtan özet bir satır çekebiliriz (opsiyonel)
            else:
                print_warning("İçerik raporu çalıştırılırken uyarılar oluştu.")
                print(result.stderr)
        except Exception as e:
            print_error(f"Sağlık kontrolü hatası: {e}")
    else:
        print_warning("content_report.py bulunamadı, sağlık kontrolü atlanıyor.")

def build_index():
    print_step("İndeks dosyası (INDEX.md) oluşturuluyor...")
    script_path = Path("scripts/index_builder.py")
    if script_path.exists():
        try:
            subprocess.run([sys.executable, str(script_path), "--write"], check=True)
            print_success("INDEX.md güncellendi.")
        except subprocess.CalledProcessError:
            print_error("İndeks oluşturma başarısız.")
    else:
        print_warning("index_builder.py bulunamadı.")

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"{Colors.HEADER}{Colors.BOLD}")
    print(r"""
   ______  _____  ____     ___   _  __  _  _    _____     __  __   
  / ____/ / ___/ / __ )   /   | | |/ / | |/ |  /___  \   / / / /   
 / / __   \__ \ / __  |  / /| | |   /  | || |   ____) | / /_/ /    
/ /_/ /  ___/ // /_/ /  / ___ | |   |  | || |  / ____/ / __  /     
\____/  /____//_____/  /_/  |_| /_/\_\ |_||_| /_____/ /_/ /_/      
                                                                   
    GSB DİJİTAL OKURYAZARLIK EĞİTİMİ | KURULUM SİHİRBAZI v2.0
    ========================================================
    """)
    print(f"{Colors.ENDC}")

    check_python_version()
    check_directory_structure()
    
    if install_dependencies():
        build_index()
        run_health_check()
    
    print(f"\n{Colors.HEADER}{Colors.BOLD}")
    print("===============================================")
    print("   🎉 Kurulum Tamamlandı! Proje Hazır. 🚀   ")
    print("===============================================")
    print(f"{Colors.ENDC}")
    print("\nBaşlamak için:")
    print("1. 'INDEX.md' dosyasını inceleyin.")
    print("2. 'scripts/dashboard.html' dosyasını tarayıcıda açın.")
    print("3. Eğitim materyallerini 'ders_notlari' klasöründe bulabilirsiniz.\n")

if __name__ == "__main__":
    main()
