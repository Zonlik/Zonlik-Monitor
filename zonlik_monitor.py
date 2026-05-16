#!/usr/bin/env python3
"""
Zonlik Monitor — забота о слабых ноутах
"""

import os
import sys

try:
    import psutil
except ImportError:
    print("Zonlik Monitor: Установка psutil...")
    os.system("pip install --user psutil")
    import psutil

def show_header():
    print("\n" + "="*50)
    print("   Zonlik Monitor — твой системный глаз")
    print("="*50)

def main():
    os.system('clear')
    show_header()
    
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    
    print(f"\n📊 Загрузка CPU: {cpu}%")
    print(f"📊 Загрузка RAM: {ram}%")
    
    # Графическая полоска
    bar_len = 30
    cpu_bar = int(cpu / 100 * bar_len)
    ram_bar = int(ram / 100 * bar_len)
    print(f"   [{'█' * cpu_bar}{'░' * (bar_len - cpu_bar)}]")
    print(f"   [{'█' * ram_bar}{'░' * (bar_len - ram_bar)}]")
    
    if cpu > 80 or ram > 80:
        print("\n⚠️ Ноут тяжело. Найти и убить самый жирный процесс?")
        answer = input("y/n: ").lower()
        if answer == 'y':
            procs = sorted(psutil.process_iter(['pid', 'name', 'cpu_percent']),
                           key=lambda p: p.info['cpu_percent'] or 0, reverse=True)
            top = procs[0]
            name = top.info['name']
            pid = top.info['pid']
            cpu_proc = top.info['cpu_percent'] or 0
            print(f"\n🔥 Самый жирный: {name} (PID {pid}, CPU {cpu_proc}%)")
            answer2 = input(f"Убить {name}? y/n: ").lower()
            if answer2 == 'y':
                os.system(f"kill -9 {pid}")
                print(f"✅ {name} убит.")
    else:
        print("\n✅ Всё нормально. Твой ноут ещё поживёт.")
    
    print("\n🗑️ Очистить кэш (~/.cache)?")
    answer3 = input("y/n: ").lower()
    if answer3 == 'y':
        os.system("rm -rf ~/.cache/* 2>/dev/null")
        print("✅ Кэш очищен.")
    
    print("\n💡 Совет: не держи открытыми 50 вкладок в браузере.\n")

if __name__ == "__main__":
    main()
