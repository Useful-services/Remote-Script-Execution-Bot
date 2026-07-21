#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import time
import subprocess
import shlex
from pathlib import Path

# ------------------------------------------------------------
# 1. Чтение конфигурации
# ------------------------------------------------------------
CONFIG_FILE = Path(__file__).parent / "anydesk_config.txt"

def read_config():
    config = {}
    if not CONFIG_FILE.exists():
        print(f"Ошибка: файл конфигурации не найден: {CONFIG_FILE}")
        sys.exit(1)
    with open(CONFIG_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                key, value = line.split("=", 1)
                config[key.strip()] = value.strip()
    required = ["TARGET_ID", "RETRY_INTERVAL"]
    for r in required:
        if r not in config:
            print(f"Ошибка: в конфиге отсутствует параметр {r}")
            sys.exit(1)
    try:
        config["RETRY_INTERVAL"] = int(config["RETRY_INTERVAL"])
    except ValueError:
        print("Ошибка: RETRY_INTERVAL должно быть целым числом")
        sys.exit(1)
    return config

config = read_config()
TARGET_ID = config["TARGET_ID"]
RETRY_INTERVAL = config["RETRY_INTERVAL"]

# ------------------------------------------------------------
# 2. Поиск исполняемого файла AnyDesk
# ------------------------------------------------------------
def find_anydesk():
    # Проверяем стандартные пути для разных ОС
    if sys.platform.startswith("win"):
        candidates = [
            r"C:\Program Files\AnyDesk\AnyDesk.exe",
            r"C:\Program Files (x86)\AnyDesk\AnyDesk.exe",
        ]
        # Добавляем поиск в PATH
        for p in os.environ["PATH"].split(os.pathsep):
            candidates.append(os.path.join(p, "AnyDesk.exe"))
        try:
            which = subprocess.check_output(["which", "anydesk"], stderr=subprocess.DEVNULL).decode().strip()
            if which:
                candidates.insert(0, which)
        except:
            pass

    for candidate in candidates:
        if Path(candidate).exists():
            return candidate
    return None

ANYDESK_EXE = find_anydesk()
if ANYDESK_EXE is None:
    print("Ошибка: не удалось найти исполняемый файл AnyDesk.")
    print("Убедитесь, что он установлен и доступен в PATH.")
    sys.exit(1)

print(f"Найден AnyDesk: {ANYDESK_EXE}")
print(f"Целевой ID: {TARGET_ID}")
print(f"Интервал повторных попыток: {RETRY_INTERVAL} сек.")
print("Нажмите Ctrl+C для выхода из скрипта.\n")

# ------------------------------------------------------------
# 3. Основной цикл подключения
# ------------------------------------------------------------
def run_anydesk_session():
    """Запускает AnyDesk с целевым ID и ждёт завершения сессии."""
    cmd = [ANYDESK_EXE, TARGET_ID]
    # В Windows используем shell=False, чтобы избежать проблем с пробелами в путях
    try:
        # Запускаем процесс и ждём его завершения (пока окно сессии открыто)
        # Примечание: на некоторых системах AnyDesk может запускать дочерний процесс,
        # но основной процесс обычно завершается только после закрытия окна.
        proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Сессия запущена. Ожидание закрытия окна...")
        proc.wait()  # Блокируемся до завершения процесса
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Сессия завершена.")
    except Exception as e:
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Ошибка при запуске AnyDesk: {e}")

def main():
    try:
        # пока без повторных попыток
        # while True: 
        run_anydesk_session()
        print(f"Повторная попытка через {RETRY_INTERVAL} секунд...")
        time.sleep(RETRY_INTERVAL)
    except KeyboardInterrupt:
        print("\nСкрипт остановлен пользователем.")
        sys.exit(0)

if __name__ == "__main__":
    main()