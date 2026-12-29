"""
FastFirst Universal (FasyFio / ФэсиФё)
Единая модульная утилита поверх окон (Windows, WinAPI / winreg / tkinter, без внешних зависимостей).

Журнал всех улучшений и обновлений (от малых до крупных):

1. Интерфейс, навигация и общие настройки:
   - Светлая тема FsF по умолчанию (серебристый фон, глубокий графит, мятный акцент) + тёмная тема
   - Настройка прозрачности, режим «поверх окон», фирменная иконка fsf_icon_v2.ico
   - Меню (≡) с разделёнными заголовком и подзаголовком (устранено наложение текста) и прокруткой колесом мыши
   - Живой поиск модулей (🔍) по русским и английским названиям
   - Переключатель языка интерфейса RU / EN без перезапуска (⚙ Настройки): меню, шапка, поиск,
     настройки, FastAI, Быстрый браузер и Быстрый блокер
   - Единый файл настроек fasyfio_config.json

2. Быстрый переводчик (Fast Translater):
   - 16 языков + живой поиск языка с клавиатуры (двойной клик или кнопка 🔎)
   - Автоперевод при вводе (с задержкой), определение языка оригинала, обмен текстами (⇄)
   - История последних 50 переводов с живым поиском
   - Глобальные горячие клавиши: Ctrl+Alt+T (окно), Ctrl+Alt+C (перевод выделенного), Ctrl+Alt+V

3. Быстрый кликер (Fast Clicker):
   - Старт в режиме OFF, включение/выключение по RAlt, отдельный тумблер ON/OFF для каждой клавиши
   - Профили кликера (+ создание, ✎ переименование любого профиля включая «Основной», ✕ с подтверждением)
   - Экспорт и импорт профилей в JSON
   - Добавление, редактирование и удаление горячих клавиш
   - Быстрая запись серии кликов (⏺ Запись → прокликать → Esc/⏹ Стоп → привязать к клавише)

4. FastAI (встроенный мини-ИИ, Ctrl+Alt+A, иконка ✦ в шапке):
   - Двуязычный экран активации (RU + EN) со встроенными кнопками выбора языка до ввода ключа
   - Автоматический показ списка возможностей (RU + EN) сразу после активации API-ключа
   - Поддержка нескольких провайдеров с автоопределением по префиксу ключа:
     Gemini (gemini-3.5-flash-lite), Groq, OpenAI, DeepSeek (deepseek-flash с vision), OpenRouter
   - Два режима: «Облако (API)» и «Локальный (Ollama, qwen2.5:1.5b)» с полностью раздельными историями чатов
   - Кнопки «Стоп» и «Очистить», восстановление зелёной подсветки активного режима при старте
   - Поддержка фото и скриншотов (vision): кнопки «📎 Фото», «📋 Скрин», вставка Ctrl+V, команда /img
     (чистый Python + 64-битный буфер обмена Windows без Pillow; работает в облачных API включая DeepSeek)
   - Природные команды-действия:
     * запуск программ и папок ([OPEN_APP]) с приоритетом ярлыков .lnk/.url над папками и точным
       совпадением названий (исправлены запуск Telegram и выбор Transformice вместо Demo)
     * создание файлов и папок на Рабочем столе или в ai_files/ ([SAVE_FILE], [CREATE_FOLDER])
     * перемещение файлов с Рабочего стола / Загрузок / ai_files ([MOVE_FILE])
     * закрытие одного или нескольких окон с подтверждением ([CLOSE_APP])
     * поиск в интернете и открытие сайтов в мини-окне Быстрого браузера ([SEARCH], [OPEN_URL])
     * запуск локальной музыки и видео из music/ и video/ ([PLAY_MUSIC], [PLAY_VIDEO])
     * отключение/включение уведомлений Windows без подтверждения ([SILENCE: all|off|discord|telegram [мин]])
   - Слэш-команды: /help, /tr, /def, /simple, /tip, /fix, /copy, /keys, /use, /key, /getkey,
     /code, /steps, /explain, /pass, /ram, /disk, /battery, /ip, /find, /timer, /remind, /minall,
     /log, /img, /mode, /model, /silence (с живыми кликабельными подсказками программ), /clear
   - Обновлённый системный промпт: при вопросе «Что ты умеешь делать?» перечисляет все актуальные
     функции, включая отключение уведомлений, скриншоты, мини-браузер, файлы и окна

5. Быстрый браузер (Fast Browser):
   - Единая строка адреса/поиска (Google / Яндекс / DuckDuckGo)
   - Галочка открытия сайтов в отдельном мини-окне (Edge --app=<url>)
   - Закладки (+ / ✕) и история последних 15 посещений

6. Быстрый блокер (Fast Blocker):
   - Отключение и включение всплывающих баннеров Windows (программы продолжают работать в фоне)
   - Компактная верхняя панель без наложения текста («Уведомления: ВКЛ» / «Отключить все»)
   - Таймер тишины: пресеты 15m, 30m, 1h, 2h + свой ввод времени в минутах/часах с кнопкой OK,
     живой обратный отсчёт и кнопка отмены ✕
   - Очищенный список отдельных программ (Discord, Telegram, Opera, Muse Hub и др.): исправлен баг
     «App | App | App», скрыт системный шум (GUID, Defender, InputSwitch, immersivecontrolpanel)
   - Короткие понятные подписи переключателей: ON / OFF
   - Полный перевод RU / EN

7. Другие модули:
   - Быстрые заметки (Fast Notes), Быстрый буфер (Fast Clipboard), Быстрый плеер (Fast Media)

8. Сборка и публикация:
   - Настроен GitHub Actions workflow (.github/workflows/build-exe.yml) для сборки FastFirstUniversal.exe
     в облаке без локальной настройки Python/PyInstaller
   - Опубликован релиз v1.0-beta на GitHub

9. Быстрый чат (Fast Chat) — локальный Telegram (2 личных аккаунта):
   - Переименован из «Быстрое общение» в «Быстрый чат» (Fast Chat)
   - Отдельный локальный модуль fastchatlocal.py (не загружается на GitHub) с сохранением сессий
     tg_acc1.session и tg_acc2.session (Telethon / MTProto)
   - Команды в FastAI: /send <1|2> <кому> | <текст> и /tgsetup, плюс запросы обычным текстом
     с обязательным окном подтверждения перед отправкой
   - Исправлено наследование FastChatModule(tk.Frame) для корректного открытия вкладки

10. Крупное обновление FastAI (удобство, чаты и изображения):
    - FastAI расположен в самом верху списка утилит (выше Быстрого переводчика): белая карточка
      внутри слегка затемнённой полосы фона (без подписи «Закреплён»)
    - До 5 чатов отдельно для «Облако (API)» и «Локальный (Ollama)» с переключением, созданием (+),
      переименованием (✎) и очисткой каждого слота отдельно; своя память диалога в каждом чате
    - Экспорт любого чата 1..5 в .txt / .md: кнопка «Экспорт», команда /export [1..5] [txt|md]
      и голосовой/текстовый запрос ИИ ([EXPORT_CHAT: txt|md])
    - Стрелка ↑ в поле ввода возвращает последний отправленный вопрос
    - Кнопка «Копировать» рядом с «Фото» и «Скрин» копирует последний ответ ИИ в 1 клик
    - Отправка до 5 скриншотов / фото одновременно с полоской живых миниатюр и крестиками ✕
    - Автосжатие тяжёлых фото и скринов перед отправкой (> 220 КБ, при наличии Pillow)

11. Исправления интерфейса и логики (28.12.2026):
    - Быстрый кликер: строка профилей разделена на 2 компактных ряда (список + +/✎/✕ сверху,
      «Экспорт»/«Импорт» снизу справа), кнопки больше не накладываются на узком окне
    - Быстрый блокер: программы показывают зелёный ON только когда включены и общие уведомления
      Windows, и сама программа; при общих ВЫКЛ все строки отображают OFF
    - Меню FastAI: убрано слово «Закреплён» / «Pinned», карточка белая как остальные, а область
      фона вокруг неё слегка затемнена
    - Быстрый переводчик: код португальского языка изменён на «br» (для API MyMemory, Lingva и
      DeepL сохранено внутреннее сопоставление br -> pt, чтобы перевод оставался корректным)
    - FastAI (исправление ошибки экспорта): добавлен недостающий импорт from pathlib import Path,
      а для необязательного Pillow добавлен # type: ignore[import-not-found] (чистый вывод Pylance)
    - Быстрый блокер (сброс кэша и исправление повторного включения): при включении уведомлений
      приложения параметр реестра Enabled теперь удаляется (как требует Windows 10/11), а не
      перезаписывается в 1; также добавлен системный сигнал WM_SETTINGCHANGE
"""

import ctypes
from ctypes import wintypes
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import threading
import time
import tkinter as tk
import difflib
import fnmatch
import html
import secrets
import shutil
import socket
import string
from tkinter import filedialog, messagebox, simpledialog, ttk
import urllib.error
import urllib.parse
import urllib.request
import webbrowser
try:
    import winreg
except ImportError:
    winreg = None
import base64
import mimetypes
import struct
import zlib
import io
import math
import random
import wave
try:
    import winsound
except ImportError:
    winsound = None


# Windows: точные координаты DPI и отдельный ID приложения для иконки на панели задач
if sys.platform == "win32":
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass
    try:
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
            "FastFirstUniversal.FasyFio.1"
        )
    except Exception:
        pass

# ---------- Общие пути и константы ----------

APP_FULL_NAME = "FastFirst Universal"
APP_SHORT_NAME = "FasyFio"
if getattr(sys, "frozen", False):
    APP_DIR = os.path.dirname(os.path.abspath(sys.executable))
else:
    APP_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(APP_DIR, "fasyfio_config.json")
LEGACY_CLICKER_CONFIG = os.path.join(APP_DIR, "hotkeys_config.json")
LOCAL_ICON_PATH = os.path.join(APP_DIR, "fsf_icon_v2.ico")
FALLBACK_ICON_PATH = os.path.join(tempfile.gettempdir(), "fsf_calligraphy_icon.ico")

LANGUAGES = {
    "Русский": "ru",
    "Английский": "en",
    "Немецкий": "de",
    "Польский": "pl",
    "Украинский": "uk",
    "Испанский": "es",
    "Французский": "fr",
    "Итальянский": "it",
    "Португальский": "br",
    "Турецкий": "tr",
    "Арабский": "ar",
    "Китайский": "zh",
    "Японский": "ja",
    "Корейский": "ko",
    "Нидерландский": "nl",
    "Чешский": "cs",
}

CODE_TO_LANG = {code: name for name, code in LANGUAGES.items()}
CODE_TO_LANG.setdefault("pt", "Португальский")
LANG_API_CODES = {"br": "pt"}
ALL_LANG_NAMES = list(LANGUAGES.keys())
MAX_HISTORY_ITEMS = 50

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

# WinAPI: глобальные хоткеи переводчика
MOD_ALT = 0x0001
MOD_CONTROL = 0x0002
WM_HOTKEY = 0x0312
WM_CLOSE = 0x0010
HOTKEY_TRANSLATE_ID = 1     # Ctrl + Alt + T (открыть переводчик)
HOTKEY_TRANSLATE_SEL_ID = 2 # Ctrl + Alt + C (перевести выделенный текст)
HOTKEY_FASTAI_ID = 3        # Ctrl + Alt + A (открыть FastAI)
HOTKEY_TRANSLATE_CLIP_ID = 4 # Ctrl + Alt + V (перевести буфер обмена)
AI_FILES_DIR = os.path.join(APP_DIR, "ai_files")
MUSIC_DIR = os.path.join(APP_DIR, "music")
VIDEO_DIR = os.path.join(APP_DIR, "video")

# WinAPI: хуки клавиатуры и мыши
WH_KEYBOARD_LL = 13
WH_MOUSE_LL = 14
WM_KEYDOWN = 0x0100
WM_KEYUP = 0x0101
WM_SYSKEYDOWN = 0x0104
WM_SYSKEYUP = 0x0105
WM_LBUTTONDOWN = 0x0201

MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004
MOUSEEVENTF_WHEEL = 0x0800
WHEEL_DELTA = 120

KEYEVENTF_KEYUP = 0x0002
INPUT_MOUSE = 0
INPUT_KEYBOARD = 1

VK_CONTROL = 0x11
VK_MENU = 0x12  # Alt
VK_C = 0x43
VK_ESC = 0x1B
VK_RALT = 0xA5


def format_lang_name(code: str) -> str:
    if not code:
        return ""
    clean = code.strip().lower()
    if clean in ("авто", "auto", "autodetect"):
        return ""
    base = clean.split("-")[0].split("_")[0]
    return CODE_TO_LANG.get(base, clean.upper())


# ---------- Таблица имён клавиш ----------

SPECIAL_VK_NAMES = {
    0x08: "Backspace",
    0x09: "Tab",
    0x0D: "Enter",
    0x10: "Shift",
    0x11: "Ctrl",
    0x12: "Alt",
    0x1B: "Esc",
    0x20: "Space",
    0x21: "PgUp",
    0x22: "PgDn",
    0x23: "End",
    0x24: "Home",
    0x25: "Left",
    0x26: "Up",
    0x27: "Right",
    0x28: "Down",
    0x2D: "Ins",
    0x2E: "Del",
    0xA5: "RAlt",
}
for _i in range(1, 13):
    SPECIAL_VK_NAMES[0x6F + _i] = f"F{_i}"

NAME_TO_VK = {v.upper(): k for k, v in SPECIAL_VK_NAMES.items()}
for _ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789":
    NAME_TO_VK[_ch] = ord(_ch)


def vk_to_name(vk: int) -> str:
    vk = int(vk)
    if vk in SPECIAL_VK_NAMES:
        return SPECIAL_VK_NAMES[vk]
    if 0x30 <= vk <= 0x39 or 0x41 <= vk <= 0x5A:
        return chr(vk)
    return f"VK_{vk}"


def parse_combo_str(combo_str: str) -> list[int]:
    vks = []
    for part in combo_str.replace(",", "+").split("+"):
        token = part.strip().upper()
        if token and token in NAME_TO_VK:
            vks.append(NAME_TO_VK[token])
    return vks


# ---------- Темы (палитра с иконки FsF: серебро + графит + мята) ----------

THEMES = {
    "light": {
        "name": "Светлая (FsF)",
        "bg": "#EDF1F5",
        "header": "#E1E7EE",
        "surface": "#FFFFFF",
        "surface_alt": "#F7FAF9",
        "border": "#CBD4DE",
        "fg": "#14181D",
        "muted": "#5E6B78",
        "accent": "#1EAA76",
        "accent_hover": "#189467",
        "accent_soft": "#D9F5EA",
        "result_fg": "#0F6B49",
        "off_bg": "#C7635B",
        "off_fg": "#FFFFFF",
        "danger": "#B8473E",
        "info": "#2563A8",
        "btn_fg": "#FFFFFF",
    },
    "dark": {
        "name": "Тёмная (FsF)",
        "bg": "#12161B",
        "header": "#0D1014",
        "surface": "#191F26",
        "surface_alt": "#151A20",
        "border": "#2A333E",
        "fg": "#E6ECF2",
        "muted": "#8C9AA8",
        "accent": "#2CB882",
        "accent_hover": "#38CE94",
        "accent_soft": "#19382C",
        "result_fg": "#7AE6BA",
        "off_bg": "#8E433D",
        "off_fg": "#FFFFFF",
        "danger": "#D9665E",
        "info": "#82BDF2",
        "btn_fg": "#FFFFFF",
    },
}


# ---------- Windows API структуры ----------

if sys.platform == "win32":
    user32 = ctypes.windll.user32
    kernel32 = ctypes.windll.kernel32
    ULONG_PTR = wintypes.WPARAM

    class MOUSEINPUT(ctypes.Structure):
        _fields_ = [
            ("dx", wintypes.LONG),
            ("dy", wintypes.LONG),
            ("mouseData", wintypes.DWORD),
            ("dwFlags", wintypes.DWORD),
            ("time", wintypes.DWORD),
            ("dwExtraInfo", ULONG_PTR),
        ]

    class KEYBDINPUT(ctypes.Structure):
        _fields_ = [
            ("wVk", wintypes.WORD),
            ("wScan", wintypes.WORD),
            ("dwFlags", wintypes.DWORD),
            ("time", wintypes.DWORD),
            ("dwExtraInfo", ULONG_PTR),
        ]

    class _INPUT_UNION(ctypes.Union):
        _fields_ = [("mi", MOUSEINPUT), ("ki", KEYBDINPUT)]

    class INPUT(ctypes.Structure):
        _fields_ = [("type", wintypes.DWORD), ("union", _INPUT_UNION)]

    class KBDLLHOOKSTRUCT(ctypes.Structure):
        _fields_ = [
            ("vkCode", wintypes.DWORD),
            ("scanCode", wintypes.DWORD),
            ("flags", wintypes.DWORD),
            ("time", wintypes.DWORD),
            ("dwExtraInfo", ULONG_PTR),
        ]

    class MSLLHOOKSTRUCT(ctypes.Structure):
        _fields_ = [
            ("pt", wintypes.POINT),
            ("mouseData", wintypes.DWORD),
            ("flags", wintypes.DWORD),
            ("time", wintypes.DWORD),
            ("dwExtraInfo", ULONG_PTR),
        ]

    HOOKPROC = ctypes.WINFUNCTYPE(ctypes.c_ssize_t, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM)
    user32.SetWindowsHookExW.argtypes = [ctypes.c_int, HOOKPROC, wintypes.HINSTANCE, wintypes.DWORD]
    user32.SetWindowsHookExW.restype = ctypes.c_void_p
    user32.CallNextHookEx.argtypes = [ctypes.c_void_p, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM]
    user32.CallNextHookEx.restype = ctypes.c_ssize_t
    user32.UnhookWindowsHookEx.argtypes = [ctypes.c_void_p]
    user32.UnhookWindowsHookEx.restype = wintypes.BOOL
    user32.SendInput.argtypes = [wintypes.UINT, ctypes.POINTER(INPUT), ctypes.c_int]
    user32.SendInput.restype = wintypes.UINT
else:
    user32 = None
    kernel32 = None


def get_cursor_pos() -> tuple[int, int]:
    if not user32:
        return 0, 0
    pt = wintypes.POINT()
    user32.GetCursorPos(ctypes.byref(pt))
    return int(pt.x), int(pt.y)


def send_mouse(flags: int, data: int = 0):
    if not user32:
        return
    inp = INPUT(type=INPUT_MOUSE)
    inp.union.mi = MOUSEINPUT(dx=0, dy=0, mouseData=data, dwFlags=flags, time=0, dwExtraInfo=0)
    user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


def send_key(vk: int, key_up: bool = False):
    if not user32:
        return
    scan = user32.MapVirtualKeyW(int(vk), 0)
    flags = KEYEVENTF_KEYUP if key_up else 0
    inp = INPUT(type=INPUT_KEYBOARD)
    inp.union.ki = KEYBDINPUT(wVk=int(vk), wScan=scan, dwFlags=flags, time=0, dwExtraInfo=0)
    user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


def get_app_icon_path() -> str | None:
    if os.path.exists(LOCAL_ICON_PATH):
        return LOCAL_ICON_PATH
    if os.path.exists(FALLBACK_ICON_PATH):
        return FALLBACK_ICON_PATH
    return None


# ---------- Конфигурация (с профилями кликера и историей переводов) ----------

DEFAULT_BINDINGS = [
    {
        "id": "b_q",
        "key_vk": ord("Q"),
        "label": "Комбо 2 + Space",
        "type": "combo",
        "combo": "2 + Space",
        "capture_vk": None,
        "x": 0,
        "y": 0,
        "scroll_clicks": 0,
        "enabled": True,
    },
    {
        "id": "b_z",
        "key_vk": ord("Z"),
        "label": "Ядро вправо",
        "type": "click",
        "combo": "",
        "capture_vk": 0x77,  # F8
        "x": 1364,
        "y": 834,
        "scroll_clicks": 0,
        "enabled": True,
    },
    {
        "id": "b_x",
        "key_vk": ord("X"),
        "label": "Ядро влево",
        "type": "click",
        "combo": "",
        "capture_vk": 0x78,  # F9
        "x": 1271,
        "y": 816,
        "scroll_clicks": 1,
        "enabled": True,
    },
    {
        "id": "b_v",
        "key_vk": ord("V"),
        "label": "Ядро вниз",
        "type": "click",
        "combo": "",
        "capture_vk": 0x79,  # F10
        "x": 1319,
        "y": 833,
        "scroll_clicks": 0,
        "enabled": True,
    },
]

DEFAULT_CONFIG = {
    "translator": {
        "target_lang": "Русский",
        "auto_translate": True,
        "history": [],
    },
    "clicker": {
        "auto_pause_on_focus": True,
        "toggle_vk": VK_RALT,
        "active_profile": "Основной",
        "profiles": {
            "Основной": DEFAULT_BINDINGS,
        },
    },
    "fastai": {
        "mode": "api",
        "local_model": "qwen2.5:1.5b",
        "local_url": "http://127.0.0.1:11434",
        "api_key": "",
        "model": "gemini-3.5-flash-lite",
        "active_key_id": "",
        "keys": [],
        "chat_log_api": [],
        "chat_log_local": [],
    },
    "notes": [],
    "clipboard_history": [],
    "browser": {
        "engine": "Google",
        "mini_window": True,
        "bookmarks": [
            {"name": "Google", "url": "https://www.google.com"},
            {"name": "Яндекс", "url": "https://ya.ru"},
            {"name": "YouTube", "url": "https://www.youtube.com"},
            {"name": "GitHub", "url": "https://github.com"},
        ],
        "history": [],
    },
    "window": {
        "geometry": "510x380+240+180",
        "topmost": True,
        "alpha": 0.98,
        "theme": "light",
        "lang": "ru",
        "last_tool": "fastai",
    },
}


def _normalize_bindings(bindings: list[dict]) -> list[dict]:
    out = []
    for b in bindings:
        item = dict(b)
        item.setdefault("enabled", True)
        item.setdefault("scroll_clicks", 0)
        item.setdefault("combo", "")
        item.setdefault("x", 0)
        item.setdefault("y", 0)
        item.setdefault("capture_vk", None)
        out.append(item)
    return out


def load_config() -> dict:
    cfg = json.loads(json.dumps(DEFAULT_CONFIG))
    if os.path.exists(CONFIG_PATH):
        try:
            with open(CONFIG_PATH, "r", encoding="utf-8") as f:
                raw = json.load(f)
            if isinstance(raw.get("translator"), dict):
                cfg["translator"].update(raw["translator"])
                if not isinstance(cfg["translator"].get("history"), list):
                    cfg["translator"]["history"] = []
            if isinstance(raw.get("fastai"), dict):
                cfg["fastai"].update(raw["fastai"])
                if cfg["fastai"].get("model") in ("", None, "gemini-2.5-flash"):
                    cfg["fastai"]["model"] = "gemini-3.5-flash-lite"
                if not isinstance(cfg["fastai"].get("keys"), list):
                    cfg["fastai"]["keys"] = []
                if not isinstance(cfg["fastai"].get("chat_log_api"), list):
                    cfg["fastai"]["chat_log_api"] = []
                if not isinstance(cfg["fastai"].get("chat_log_local"), list):
                    cfg["fastai"]["chat_log_local"] = []
                # Миграция старой общей истории в облачный чат
                if isinstance(raw["fastai"].get("chat_log"), list) and raw["fastai"]["chat_log"] and not cfg["fastai"]["chat_log_api"]:
                    cfg["fastai"]["chat_log_api"] = list(raw["fastai"]["chat_log"])
                # Миграция старого одиночного ключа в список ключей
                legacy_k = (cfg["fastai"].get("api_key") or "").strip()
                if legacy_k and not cfg["fastai"]["keys"]:
                    kid = "k_legacy"
                    cfg["fastai"]["keys"].append({
                        "id": kid,
                        "provider": "gemini",
                        "label": "Gemini",
                        "key": legacy_k,
                        "model": cfg["fastai"].get("model") or "gemini-3.5-flash-lite",
                    })
                    cfg["fastai"]["active_key_id"] = kid
                # Миграция устаревшей модели внутри сохранённых ключей Gemini
                for kitem in cfg["fastai"]["keys"]:
                    if kitem.get("provider") == "gemini" and kitem.get("model") in ("", None, "gemini-2.5-flash"):
                        kitem["model"] = "gemini-3.5-flash-lite"
                if cfg["fastai"]["keys"] and not any(
                    k.get("id") == cfg["fastai"].get("active_key_id") for k in cfg["fastai"]["keys"]
                ):
                    cfg["fastai"]["active_key_id"] = cfg["fastai"]["keys"][0].get("id", "")
            if isinstance(raw.get("notes"), list):
                cfg["notes"] = raw["notes"]
            if isinstance(raw.get("clipboard_history"), list):
                cfg["clipboard_history"] = raw["clipboard_history"]
            if isinstance(raw.get("browser"), dict):
                cfg["browser"].update(raw["browser"])
            if isinstance(raw.get("window"), dict):
                cfg["window"].update(raw["window"])
            if isinstance(raw.get("clicker"), dict):
                rc = raw["clicker"]
                if "auto_pause_on_focus" in rc:
                    cfg["clicker"]["auto_pause_on_focus"] = bool(rc["auto_pause_on_focus"])
                if "toggle_vk" in rc:
                    cfg["clicker"]["toggle_vk"] = int(rc["toggle_vk"])
                if isinstance(rc.get("profiles"), dict) and rc["profiles"]:
                    cfg["clicker"]["profiles"] = {
                        name: _normalize_bindings(blist)
                        for name, blist in rc["profiles"].items()
                        if isinstance(blist, list)
                    }
                    active_p = rc.get("active_profile", "")
                    if active_p in cfg["clicker"]["profiles"]:
                        cfg["clicker"]["active_profile"] = active_p
                    else:
                        cfg["clicker"]["active_profile"] = next(iter(cfg["clicker"]["profiles"]))
                elif isinstance(rc.get("bindings"), list) and rc["bindings"]:
                    cfg["clicker"]["profiles"] = {"Основной": _normalize_bindings(rc["bindings"])}
                    cfg["clicker"]["active_profile"] = "Основной"
                else:
                    blist = cfg["clicker"]["profiles"]["Основной"]
                    for b in blist:
                        if b["id"] == "b_z" and "z_x" in rc:
                            b["x"], b["y"] = int(rc["z_x"]), int(rc["z_y"])
                        elif b["id"] == "b_x" and "x_x" in rc:
                            b["x"], b["y"] = int(rc["x_x"]), int(rc["x_y"])
                            b["scroll_clicks"] = max(0, int(rc.get("x_scroll_clicks", 1)))
                        elif b["id"] == "b_v" and "v_x" in rc:
                            b["x"], b["y"] = int(rc["v_x"]), int(rc["v_y"])
        except Exception:
            pass
    elif os.path.exists(LEGACY_CLICKER_CONFIG):
        try:
            with open(LEGACY_CLICKER_CONFIG, "r", encoding="utf-8") as f:
                old = json.load(f)
            for b in cfg["clicker"]["profiles"]["Основной"]:
                if b["id"] == "b_z" and "z_x" in old:
                    b["x"], b["y"] = int(old["z_x"]), int(old["z_y"])
                elif b["id"] == "b_x" and "x_x" in old:
                    b["x"], b["y"] = int(old["x_x"]), int(old["x_y"])
                    b["scroll_clicks"] = max(0, int(old.get("x_scroll_clicks", 1)))
                elif b["id"] == "b_v" and "v_x" in old:
                    b["x"], b["y"] = int(old["v_x"]), int(old["v_y"])
        except Exception:
            pass
    if cfg["window"].get("theme") not in THEMES:
        cfg["window"]["theme"] = "light"
    return cfg


def save_config(cfg: dict):
    try:
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2, ensure_ascii=False)
    except Exception:
        pass


# ---------- Логика переводчика ----------

def _http_get_json(url: str, timeout: float = 4.5):
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            return resp.status, json.loads(raw), ""
    except urllib.error.HTTPError as e:
        return e.code, None, f"HTTP {e.code}: {e.reason}"
    except Exception as e:
        return None, None, str(e)


def translate_with_fallbacks(text: str, target_code: str):
    target_code = LANG_API_CODES.get(target_code, target_code)
    errors = []

    for source_code in ("autodetect", "en"):
        if source_code == target_code:
            continue
        params = urllib.parse.urlencode({"q": text, "langpair": f"{source_code}|{target_code}"})
        status, data, err = _http_get_json(f"https://api.mymemory.translated.net/get?{params}")
        if data:
            resp_data = data.get("responseData") or {}
            translated = (resp_data.get("translatedText") or "").strip()
            lower = translated.lower()
            bad = (
                "mymemory warning",
                "query length limit",
                "invalid language pair",
                "please select two distinct languages",
            )
            if translated and not any(m in lower for m in bad):
                detected = (resp_data.get("detectedLanguage") or "").strip()
                if not detected or detected.lower() == "autodetect":
                    detected = "" if source_code == "autodetect" else source_code
                return translated, detected
        errors.append(f"MyMemory({source_code}): {err or status}")
        if status == 429:
            break

    quoted = urllib.parse.quote(text, safe="")
    status, data, err = _http_get_json(f"https://lingva.ml/api/v1/auto/{target_code}/{quoted}")
    if data and (data.get("translation") or "").strip():
        detected = ((data.get("info") or {}).get("detectedSource") or "").strip()
        return data["translation"].strip(), detected
    errors.append(f"Lingva: {err or status}")

    raise RuntimeError(" / ".join(errors))


def _is_descendant(widget, ancestor) -> bool:
    cur = widget
    while cur is not None:
        if cur is ancestor:
            return True
        cur = getattr(cur, "master", None)
    return False


# ---------- Модуль 1: Быстрый переводчик (Fast Translater) ----------

class TranslatorModule(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self._request_id = 0
        self._compact_mode = None
        self._debounce_job = None
        self._detected_code = ""
        self._history_open = False
        self._last_valid_lang = self.app.config["translator"].get("target_lang", "Русский")
        if self._last_valid_lang not in LANGUAGES:
            self._last_valid_lang = "Русский"
        self.history: list[dict] = list(self.app.config["translator"].get("history", []))
        self._build_ui()

    def _build_ui(self):
        t = self.app.theme

        # Верхняя строка: [Язык:] [поиск/список] [⇄] [История]     [статус]
        self.top_frame = tk.Frame(self, padx=10, pady=4)
        self.top_frame.pack(side="top", fill="x")

        self.lang_label = tk.Label(
            self.top_frame, text="Язык:", font=("Segoe UI", 9, "bold"), anchor="w"
        )

        self.lang_var = tk.StringVar(value=self._last_valid_lang)
        self.lang_combo = ttk.Combobox(
            self.top_frame,
            textvariable=self.lang_var,
            values=ALL_LANG_NAMES,
            state="normal",  # можно набирать название языка прямо с клавиатуры!
            style="FsF.TCombobox",
            width=12,
            font=("Segoe UI", 9),
        )
        self.lang_combo.bind("<<ComboboxSelected>>", self._on_lang_selected)
        self.lang_combo.bind("<Double-Button-1>", self._on_lang_dblclick)
        self.lang_combo.bind("<KeyRelease>", self._on_lang_typing)
        self.lang_combo.bind("<Return>", self._on_lang_enter)
        self.lang_combo.bind("<FocusOut>", self._on_lang_focus_out)

        self.btn_swap = tk.Button(
            self.top_frame,
            text="⇄",
            command=self.swap_texts,
            relief="flat",
            width=3,
            pady=1,
            font=("Segoe UI Symbol", 10, "bold"),
            cursor="hand2",
        )

        self.btn_lang_find = tk.Button(
            self.top_frame,
            text="🔎",
            command=self._focus_lang_search,
            relief="flat",
            width=3,
            pady=1,
            font=("Segoe UI Symbol", 8),
            cursor="hand2",
        )

        self.btn_history = tk.Button(
            self.top_frame,
            text="История",
            command=self.toggle_history,
            relief="flat",
            padx=6,
            pady=1,
            font=("Segoe UI", 8),
            cursor="hand2",
        )

        self.detected_var = tk.StringVar(value="Авто · Ctrl+Alt+T/C")
        self.status_label = tk.Label(
            self.top_frame, textvariable=self.detected_var, font=("Segoe UI", 8), anchor="e"
        )

        # Панель истории переводов (полностью заменяет поля при открытии)
        self.history_panel = tk.Frame(self, padx=10, pady=6)

        # Основной контейнер переводчика (скрывается, когда открыта История)
        self.work_area = tk.Frame(self)
        self.work_area.pack(side="top", fill="both", expand=True)

        # Нижняя панель кнопок
        self.btns_container = tk.Frame(self.work_area, padx=10, pady=5)
        self.btns_container.pack(side="bottom", fill="x")

        self.btn_translate = tk.Button(
            self.btns_container,
            text="Перевести",
            command=self.trigger_translate,
            relief="flat",
            padx=8,
            pady=3,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
        )
        self.btn_copy = tk.Button(
            self.btns_container,
            text="Копировать",
            command=self.copy_result,
            relief="flat",
            padx=8,
            pady=3,
            font=("Segoe UI", 9, "bold"),
            cursor="hand2",
        )
        self.btn_paste = self._make_secondary_btn("Вставить", self.paste_input)
        self.btn_clear = self._make_secondary_btn("Очистить", self.clear_all)
        self.btn_browser = self._make_secondary_btn("Браузер", self.open_in_browser)
        self.btn_min = self._make_secondary_btn("Свернуть", self.app.minimize_window)

        # Тонкие поля ввода/вывода (height=1, min_full_height=108)
        self.scroll_canvas = tk.Canvas(self.work_area, highlightthickness=0, bd=0)
        self.scroll_canvas.pack(side="top", fill="both", expand=True, padx=10)

        self.content_frame = tk.Frame(self.scroll_canvas)
        self.canvas_win = self.scroll_canvas.create_window(
            (0, 0), window=self.content_frame, anchor="nw"
        )

        self.in_header = tk.Label(
            self.content_frame, text="Исходный текст", font=("Segoe UI", 9), anchor="w"
        )
        self.in_header.pack(fill="x", pady=(0, 2))

        self.in_wrap = tk.Frame(self.content_frame, padx=1, pady=1)
        self.in_wrap.pack(fill="both", expand=True)
        self.input_box = tk.Text(
            self.in_wrap,
            height=1,
            relief="flat",
            font=("Segoe UI", 10),
            wrap="word",
            padx=8,
            pady=4,
            undo=True,
        )
        self.input_box.pack(fill="both", expand=True)
        self._bind_text_shortcuts(self.input_box, allow_paste=True)
        self.input_box.bind("<KeyRelease>", self._on_input_change)

        self.out_header = tk.Label(
            self.content_frame, text="Перевод", font=("Segoe UI", 9), anchor="w"
        )
        self.out_header.pack(fill="x", pady=(5, 2))

        self.out_wrap = tk.Frame(self.content_frame, padx=1, pady=1)
        self.out_wrap.pack(fill="both", expand=True)
        self.output_box = tk.Text(
            self.out_wrap,
            height=1,
            relief="flat",
            font=("Segoe UI", 10),
            wrap="word",
            padx=8,
            pady=4,
            state="disabled",
        )
        self.output_box.pack(fill="both", expand=True)
        self._bind_text_shortcuts(self.output_box, allow_paste=False)

        self.scroll_canvas.bind("<Configure>", self._update_scroll_region)
        self.apply_theme(t)
        self.update_layout(compact=False)

    def _make_secondary_btn(self, label, cmd):
        return tk.Button(
            self.btns_container,
            text=label,
            command=cmd,
            relief="flat",
            padx=4,
            pady=3,
            font=("Segoe UI", 8),
            cursor="hand2",
        )

    def apply_theme(self, t: dict):
        self.configure(bg=t["bg"])
        self.top_frame.configure(bg=t["bg"])
        self.work_area.configure(bg=t["bg"])
        self.history_panel.configure(bg=t["bg"])
        self.lang_label.configure(bg=t["bg"], fg=t["muted"])
        self.status_label.configure(bg=t["bg"], fg=t["muted"])
        self.btns_container.configure(bg=t["bg"])

        self.btn_swap.configure(
            bg=t["surface"], fg=t["accent"],
            activebackground=t["accent_soft"], activeforeground=t["fg"],
            highlightthickness=1, highlightbackground=t["border"],
        )
        self.btn_lang_find.configure(
            bg=t["surface"], fg=t["fg"],
            activebackground=t["accent_soft"], activeforeground=t["fg"],
            highlightthickness=1, highlightbackground=t["border"],
        )
        self.btn_history.configure(
            bg=t["accent_soft"] if self._history_open else t["surface"],
            fg=t["accent"] if self._history_open else t["fg"],
            activebackground=t["border"], activeforeground=t["fg"],
            highlightthickness=1, highlightbackground=t["border"],
        )
        self.btn_translate.configure(
            bg=t["accent"], fg=t["btn_fg"],
            activebackground=t["accent_hover"], activeforeground=t["btn_fg"],
        )
        self.btn_copy.configure(
            bg=t["accent_soft"], fg=t["fg"],
            activebackground=t["border"], activeforeground=t["fg"],
        )
        for btn in (self.btn_paste, self.btn_clear, self.btn_browser, self.btn_min):
            btn.configure(
                bg=t["surface"], fg=t["fg"],
                activebackground=t["border"], activeforeground=t["fg"],
                highlightthickness=1, highlightbackground=t["border"],
            )

        self.scroll_canvas.configure(bg=t["bg"])
        self.content_frame.configure(bg=t["bg"])
        self.in_header.configure(bg=t["bg"], fg=t["muted"])
        self.out_header.configure(bg=t["bg"], fg=t["muted"])
        self.in_wrap.configure(bg=t["border"])
        self.out_wrap.configure(bg=t["border"])
        self.input_box.configure(bg=t["surface"], fg=t["fg"], insertbackground=t["fg"])
        self.output_box.configure(bg=t["surface_alt"], fg=t["result_fg"])
        for menu in getattr(self, "_ctx_menus", ()):
            menu.configure(bg=t["surface"], fg=t["fg"])
        if self._history_open:
            self._render_history()

    # --- Поиск языка с клавиатуры ---

    def _focus_lang_search(self):
        self.lang_combo.focus_set()
        self.lang_combo.selection_range(0, "end")
        self.lang_combo.configure(values=ALL_LANG_NAMES)
        self.after(30, lambda: self.lang_combo.event_generate("<Down>"))

    def _on_lang_dblclick(self, _event=None):
        self.after(10, lambda: self.lang_combo.selection_range(0, "end"))
        self.lang_combo.configure(values=ALL_LANG_NAMES)

    def _on_lang_typing(self, event=None):
        if event and event.keysym in ("Up", "Down", "Left", "Right", "Return", "Escape", "Tab"):
            return
        typed = self.lang_var.get().strip().lower()
        if not typed:
            self.lang_combo.configure(values=ALL_LANG_NAMES)
            return
        matches = [name for name in ALL_LANG_NAMES if typed in name.lower()]
        self.lang_combo.configure(values=matches or ALL_LANG_NAMES)

    def _on_lang_enter(self, _event=None):
        typed = self.lang_var.get().strip().lower()
        matches = [name for name in ALL_LANG_NAMES if typed in name.lower()]
        chosen = matches[0] if matches else self._last_valid_lang
        self._apply_target_lang(chosen)
        self.input_box.focus_set()

    def _on_lang_selected(self, _event=None):
        chosen = self.lang_var.get().strip()
        if chosen in LANGUAGES:
            self._apply_target_lang(chosen)

    def _on_lang_focus_out(self, _event=None):
        typed = self.lang_var.get().strip()
        if typed in LANGUAGES:
            self._last_valid_lang = typed
        else:
            matches = [n for n in ALL_LANG_NAMES if typed.lower() in n.lower()] if typed else []
            self.lang_var.set(matches[0] if matches else self._last_valid_lang)
        self.lang_combo.configure(values=ALL_LANG_NAMES)

    def _apply_target_lang(self, lang_name: str):
        self._last_valid_lang = lang_name
        self.lang_var.set(lang_name)
        self.lang_combo.configure(values=ALL_LANG_NAMES)
        self.app.config["translator"]["target_lang"] = lang_name
        save_config(self.app.config)
        self.trigger_translate()

    # --- История переводов ---

    def _push_history(self, src: str, out: str, from_name: str, to_name: str):
        entry = {
            "src": src[:300],
            "out": out[:300],
            "from": from_name or "Авто",
            "to": to_name,
        }
        # Убираем точный дубликат, если он уже есть сверху
        self.history = [h for h in self.history if not (h["src"] == entry["src"] and h["to"] == entry["to"])]
        self.history.insert(0, entry)
        self.history = self.history[:MAX_HISTORY_ITEMS]
        self.app.config["translator"]["history"] = self.history
        save_config(self.app.config)

    def toggle_history(self):
        self._history_open = not self._history_open
        if self._history_open:
            self.work_area.pack_forget()
            self._render_history()
            self.history_panel.pack(side="top", fill="both", expand=True)
        else:
            self.history_panel.pack_forget()
            self.work_area.pack(side="top", fill="both", expand=True)
        self.apply_theme(self.app.theme)

    def _render_history(self):
        for child in self.history_panel.winfo_children():
            child.destroy()
        t = self.app.theme

        hdr = tk.Frame(self.history_panel, bg=t["bg"])
        hdr.pack(fill="x", pady=(0, 6))
        tk.Label(
            hdr, text=f"История ({len(self.history)}/{MAX_HISTORY_ITEMS})",
            bg=t["bg"], fg=t["fg"], font=("Segoe UI", 9, "bold"),
        ).pack(side="left")
        if self.history:
            tk.Button(
                hdr, text="Очистить", command=self._clear_history,
                bg=t["surface"], fg=t["danger"], relief="flat",
                padx=6, pady=1, font=("Segoe UI", 7, "bold"), cursor="hand2",
            ).pack(side="right")

        srow = tk.Frame(self.history_panel, bg=t["bg"])
        srow.pack(fill="x", pady=(0, 6))
        if not hasattr(self, "_hist_query_var"):
            self._hist_query_var = tk.StringVar()
        sentry = tk.Entry(
            srow, textvariable=self._hist_query_var, bg=t["surface"], fg=t["fg"],
            insertbackground=t["fg"], relief="flat", highlightthickness=1,
            highlightbackground=t["border"], font=("Segoe UI", 8),
        )
        sentry.pack(fill="x", ipady=2)
        sentry.bind("<KeyRelease>", lambda _e: self._render_history())
        q_hist = self._hist_query_var.get().strip().lower()
        visible_hist = [
            it for it in self.history
            if not q_hist or q_hist in it.get("src", "").lower() or q_hist in it.get("out", "").lower()
        ]

        if not self.history:
            tk.Label(
                self.history_panel, text="Пока пусто — сделайте первый перевод",
                bg=t["bg"], fg=t["muted"], font=("Segoe UI", 9), pady=20,
            ).pack(fill="x")
            return

        hcanvas = tk.Canvas(self.history_panel, bg=t["bg"], highlightthickness=0, bd=0)
        hcanvas.pack(fill="both", expand=True)
        hinner = tk.Frame(hcanvas, bg=t["bg"])
        hwin = hcanvas.create_window((0, 0), window=hinner, anchor="nw")
        hcanvas.bind("<Configure>", lambda e: hcanvas.itemconfigure(hwin, width=e.width))
        hinner.bind("<Configure>", lambda _e: hcanvas.configure(scrollregion=hcanvas.bbox("all")))
        self._history_canvas = hcanvas

        for item in visible_hist:
            row = tk.Frame(
                hinner, bg=t["surface"], padx=8, pady=5, cursor="hand2",
                highlightthickness=1, highlightbackground=t["border"],
            )
            row.pack(fill="x", pady=(0, 4))

            top = tk.Frame(row, bg=t["surface"])
            top.pack(fill="x")
            tk.Label(
                top, text=f"{item.get('from', 'Авто')} → {item.get('to', '')}",
                bg=t["surface"], fg=t["muted"], font=("Segoe UI", 7),
            ).pack(side="left")
            tk.Button(
                top, text="Коп.",
                command=lambda txt=item["out"]: self._copy_text(txt),
                bg=t["accent_soft"], fg=t["fg"], relief="flat",
                padx=5, pady=0, font=("Segoe UI", 7, "bold"), cursor="hand2",
            ).pack(side="right")

            short_src = item["src"].replace("\n", " ")[:48]
            short_out = item["out"].replace("\n", " ")[:52]
            lbl1 = tk.Label(row, text=short_src, bg=t["surface"], fg=t["fg"], font=("Segoe UI", 8), anchor="w")
            lbl1.pack(fill="x")
            lbl2 = tk.Label(row, text=short_out, bg=t["surface"], fg=t["result_fg"], font=("Segoe UI", 8, "bold"), anchor="w")
            lbl2.pack(fill="x")

            for w in (row, lbl1, lbl2):
                w.bind("<Button-1>", lambda _e, it=item: self._restore_history_item(it))

    def _copy_text(self, txt: str):
        self.app.root.clipboard_clear()
        self.app.root.clipboard_append(txt)
        self.detected_var.set("Скопировано")

    def _restore_history_item(self, item: dict):
        self._history_open = False
        self.history_panel.pack_forget()
        self.work_area.pack(side="top", fill="both", expand=True)
        self.apply_theme(self.app.theme)

        self.input_box.delete("1.0", "end")
        self.input_box.insert("1.0", item["src"])
        self._set_output(item["out"])
        to_name = item.get("to", "")
        if to_name in LANGUAGES:
            self._last_valid_lang = to_name
            self.lang_var.set(to_name)
        from_name = item.get("from", "")
        self._detected_code = LANGUAGES.get(from_name, "")
        self._update_in_header()
        self.detected_var.set(f"{from_name} → {to_name}" if from_name else "Из истории")

    def _clear_history(self):
        self.history = []
        self.app.config["translator"]["history"] = []
        save_config(self.app.config)
        self._render_history()

    # --- Основная логика переводчика ---

    def _update_in_header(self):
        lang_name = format_lang_name(self._detected_code)
        self.in_header.config(text=f"Исходный текст · {lang_name}" if lang_name else "Исходный текст")

    def _on_input_change(self, event=None):
        if event and event.keysym in (
            "Shift_L", "Shift_R", "Control_L", "Control_R", "Alt_L", "Alt_R",
            "Left", "Right", "Up", "Down", "Home", "End", "Prior", "Next",
            "Escape", "Caps_Lock",
        ):
            return
        if not self.app.config["translator"].get("auto_translate", True):
            return
        self._schedule_auto_translate()

    def _schedule_auto_translate(self, delay_ms: int = 550):
        if self._debounce_job is not None:
            try:
                self.after_cancel(self._debounce_job)
            except Exception:
                pass
            self._debounce_job = None
        text = self.input_box.get("1.0", "end-1c").strip()
        if not text:
            self._request_id += 1
            self._detected_code = ""
            self._update_in_header()
            self._set_output("")
            self.detected_var.set("Авто · Ctrl+Alt+T/C")
            return
        self._debounce_job = self.after(delay_ms, self.trigger_translate)

    def translate_external_text(self, text: str):
        if self._history_open:
            self.toggle_history()
        self.input_box.delete("1.0", "end")
        self.input_box.insert("1.0", text)
        self.trigger_translate()

    def swap_texts(self):
        src = self.input_box.get("1.0", "end-1c").strip()
        out = self.output_box.get("1.0", "end-1c").strip()
        if not src and not out:
            return
        detected_name = format_lang_name(self._detected_code)
        old_target = self.lang_var.get()

        self.input_box.delete("1.0", "end")
        if out:
            self.input_box.insert("1.0", out)
        self._set_output(src)

        if detected_name and detected_name in LANGUAGES and detected_name != old_target:
            self._last_valid_lang = detected_name
            self.lang_var.set(detected_name)
            self.app.config["translator"]["target_lang"] = detected_name
            save_config(self.app.config)
            self._detected_code = LANGUAGES.get(old_target, "")
        else:
            self._detected_code = ""
        self._update_in_header()

        if out:
            self._schedule_auto_translate(120)

    def _update_scroll_region(self, _event=None):
        w = self.scroll_canvas.winfo_width()
        h = self.scroll_canvas.winfo_height()
        if w <= 1 or h <= 1:
            return
        min_full_height = 108
        target_h = max(h, min_full_height)
        self.scroll_canvas.itemconfigure(self.canvas_win, width=w, height=target_h)
        self.scroll_canvas.configure(scrollregion=(0, 0, w, target_h))
        if target_h <= h:
            self.scroll_canvas.yview_moveto(0.0)

    def handle_mousewheel(self, event) -> bool:
        if not event.delta:
            return False
        if str(event.widget).endswith("popdown.f.l"):
            return False
        step = -1 if event.delta > 0 else 1

        if self._history_open and hasattr(self, "_history_canvas"):
            top_f, bot_f = self._history_canvas.yview()
            if (bot_f - top_f) < 0.999:
                self._history_canvas.yview_scroll(step * 2, "units")
                return True
            return False

        try:
            hovered = self.winfo_containing(event.x_root, event.y_root)
        except Exception:
            hovered = event.widget

        for box in (self.input_box, self.output_box):
            if hovered is box or _is_descendant(hovered, box):
                t_top, t_bot = box.yview()
                if (t_bot - t_top) < 0.999:
                    if (step < 0 and t_top > 0.0) or (step > 0 and t_bot < 1.0):
                        box.yview_scroll(step * 2, "units")
                        return True

        top_frac, bot_frac = self.scroll_canvas.yview()
        if (bot_frac - top_frac) < 0.999:
            self.scroll_canvas.yview_scroll(step * 2, "units")
            return True
        return False

    def update_layout(self, compact: bool):
        if self._compact_mode == compact:
            return
        self._compact_mode = compact

        for w in (self.lang_label, self.lang_combo, self.btn_swap, self.btn_lang_find, self.btn_history, self.status_label):
            w.grid_forget()
        for c in range(6):
            self.top_frame.grid_columnconfigure(c, weight=0)

        if not compact:
            self.top_frame.grid_columnconfigure(5, weight=1)
            self.lang_label.config(text="Язык:")
            self.lang_combo.config(width=13)
            self.lang_label.grid(row=0, column=0, sticky="w", padx=(0, 4))
            self.lang_combo.grid(row=0, column=1, sticky="w")
            self.btn_swap.grid(row=0, column=2, sticky="w", padx=(4, 0))
            self.btn_lang_find.grid(row=0, column=3, sticky="w", padx=(3, 0))
            self.btn_history.grid(row=0, column=4, sticky="w", padx=(5, 0))
            self.status_label.grid(row=0, column=5, sticky="e", padx=(4, 0))
            self.btn_browser.config(text="В браузер")
        else:
            self.top_frame.grid_columnconfigure(4, weight=1)
            self.lang_combo.config(width=10)
            self.lang_combo.grid(row=0, column=0, sticky="w")
            self.btn_swap.grid(row=0, column=1, sticky="w", padx=(3, 0))
            self.btn_lang_find.grid(row=0, column=2, sticky="w", padx=(2, 0))
            self.btn_history.grid(row=0, column=3, sticky="w", padx=(3, 0))
            self.status_label.grid(row=0, column=4, sticky="e", padx=(3, 0))
            self.btn_browser.config(text="Браузер")

        all_btns = (
            self.btn_translate, self.btn_paste, self.btn_clear,
            self.btn_browser, self.btn_min, self.btn_copy,
        )
        for btn in all_btns:
            btn.grid_forget()
        for c in range(6):
            self.btns_container.grid_columnconfigure(c, weight=0, uniform="")

        if not compact:
            self.btn_translate.config(font=("Segoe UI", 9, "bold"), pady=4)
            self.btn_copy.config(font=("Segoe UI", 9, "bold"), pady=4)
            for b in (self.btn_paste, self.btn_clear, self.btn_browser, self.btn_min):
                b.config(font=("Segoe UI", 9), pady=4, padx=6)
            for c in range(6):
                self.btns_container.grid_columnconfigure(c, weight=1)
            self.btn_translate.grid(row=0, column=0, sticky="ew", padx=(0, 3))
            self.btn_paste.grid(row=0, column=1, sticky="ew", padx=(0, 3))
            self.btn_clear.grid(row=0, column=2, sticky="ew", padx=(0, 3))
            self.btn_browser.grid(row=0, column=3, sticky="ew", padx=(0, 3))
            self.btn_min.grid(row=0, column=4, sticky="ew", padx=(0, 3))
            self.btn_copy.grid(row=0, column=5, sticky="ew")
        else:
            self.btn_translate.config(font=("Segoe UI", 8, "bold"), pady=2)
            self.btn_copy.config(font=("Segoe UI", 8, "bold"), pady=2)
            for b in (self.btn_paste, self.btn_clear, self.btn_browser, self.btn_min):
                b.config(font=("Segoe UI", 8), pady=2, padx=2)
            for c in range(4):
                self.btns_container.grid_columnconfigure(c, weight=1, uniform="cbtn")
            self.btn_translate.grid(row=0, column=0, columnspan=2, sticky="ew", padx=(0, 2), pady=(0, 3))
            self.btn_copy.grid(row=0, column=2, columnspan=2, sticky="ew", padx=(2, 0), pady=(0, 3))
            self.btn_paste.grid(row=1, column=0, sticky="ew", padx=(0, 2))
            self.btn_clear.grid(row=1, column=1, sticky="ew", padx=(0, 2))
            self.btn_browser.grid(row=1, column=2, sticky="ew", padx=(0, 2))
            self.btn_min.grid(row=1, column=3, sticky="ew")

        self.after_idle(self._update_scroll_region)

    def focus_input(self):
        self.input_box.focus_set()

    def _bind_text_shortcuts(self, widget: tk.Text, allow_paste: bool):
        if not hasattr(self, "_ctx_menus"):
            self._ctx_menus = []

        def _copy(_event=None):
            try:
                selected = widget.get("sel.first", "sel.last")
            except tk.TclError:
                selected = widget.get("1.0", "end-1c").strip()
            if selected:
                self.app.root.clipboard_clear()
                self.app.root.clipboard_append(selected)
            return "break"

        def _cut(_event=None):
            if not allow_paste:
                return "break"
            _copy()
            try:
                widget.delete("sel.first", "sel.last")
            except tk.TclError:
                pass
            self._schedule_auto_translate()
            return "break"

        def _paste(_event=None):
            if not allow_paste:
                return "break"
            self.paste_input()
            return "break"

        def _select_all(_event=None):
            widget.tag_add("sel", "1.0", "end-1c")
            widget.mark_set("insert", "end-1c")
            return "break"

        def _on_key_press(event):
            ctrl_pressed = bool(event.state & 0x4)
            if not ctrl_pressed:
                return None
            if event.keysym in ("Return", "KP_Enter") or event.keycode == 13:
                if allow_paste:
                    self.trigger_translate()
                return "break"
            if event.keycode == 67:
                return _copy()
            if event.keycode == 86 and allow_paste:
                return _paste()
            if event.keycode == 88 and allow_paste:
                return _cut()
            if event.keycode == 65:
                return _select_all()
            if event.keycode == 90 and allow_paste:
                try:
                    widget.edit_undo()
                except tk.TclError:
                    pass
                self._schedule_auto_translate()
                return "break"
            return None

        widget.bind("<KeyPress>", _on_key_press)
        widget.bind("<Control-Insert>", _copy)
        if allow_paste:
            widget.bind("<Shift-Insert>", _paste)

        t = self.app.theme
        menu = tk.Menu(widget, tearoff=0, bg=t["surface"], fg=t["fg"])
        if allow_paste:
            menu.add_command(label="Вырезать", command=_cut)
        menu.add_command(label="Вставить", command=self.paste_input)
        menu.add_command(label="Копировать", command=_copy)
        menu.add_command(label="Выделить всё", command=_select_all)
        self._ctx_menus.append(menu)
        widget.bind("<Button-3>", lambda e: menu.tk_popup(e.x_root, e.y_root))

    def paste_input(self):
        try:
            clip = self.app.root.clipboard_get()
        except tk.TclError:
            return
        if not clip:
            return
        self.input_box.focus_set()
        try:
            self.input_box.delete("sel.first", "sel.last")
        except tk.TclError:
            pass
        self.input_box.insert("insert", clip)
        if self.app.config["translator"].get("auto_translate", True):
            self._schedule_auto_translate(200)

    def _set_output(self, text: str):
        def _update():
            self.output_box.config(state="normal")
            self.output_box.delete("1.0", "end")
            self.output_box.insert("1.0", text)
            self.output_box.config(state="disabled")

        self.after(0, _update)

    def trigger_translate(self):
        if self._debounce_job is not None:
            try:
                self.after_cancel(self._debounce_job)
            except Exception:
                pass
            self._debounce_job = None

        text = self.input_box.get("1.0", "end-1c").strip()
        if not text:
            self._detected_code = ""
            self._update_in_header()
            self._set_output("")
            self.detected_var.set("Авто · Ctrl+Alt+T/C")
            return

        target_name = self.lang_var.get().strip()
        if target_name not in LANGUAGES:
            target_name = self._last_valid_lang
            self.lang_var.set(target_name)
        target_code = LANGUAGES.get(target_name, "ru")

        self._request_id += 1
        current_id = self._request_id
        self.detected_var.set("Перевожу...")
        threading.Thread(
            target=self._worker, args=(current_id, text, target_code, target_name), daemon=True
        ).start()

    def _worker(self, req_id: int, text: str, target_code: str, target_name: str):
        try:
            translated, detected_code = translate_with_fallbacks(text, target_code)
            if req_id != self._request_id:
                return
            self._detected_code = detected_code
            lang_name = format_lang_name(detected_code)
            status = f"{lang_name} → {target_name}" if lang_name else target_name
            self.after(0, self._update_in_header)
            self.after(0, lambda s=status: self.detected_var.set(s))
            self.after(0, lambda: self._push_history(text, translated, lang_name, target_name))
            self._set_output(translated)
        except Exception as e:
            if req_id != self._request_id:
                return
            self.after(0, lambda: self.detected_var.set("Ошибка"))
            self._set_output(f"Не удалось перевести: {e}")

    def open_in_browser(self):
        text = self.input_box.get("1.0", "end-1c").strip()
        if not text:
            return
        self.app.root.clipboard_clear()
        self.app.root.clipboard_append(text)
        target_code = LANGUAGES.get(self._last_valid_lang, "ru")
        target_code = LANG_API_CODES.get(target_code, target_code)
        q = urllib.parse.quote(text)
        webbrowser.open(f"https://www.deepl.com/translator#auto/{target_code}/{q}")

    def clear_all(self):
        if self._debounce_job is not None:
            try:
                self.after_cancel(self._debounce_job)
            except Exception:
                pass
            self._debounce_job = None
        self._request_id += 1
        self._detected_code = ""
        self._update_in_header()
        self.input_box.delete("1.0", "end")
        self._set_output("")
        self.detected_var.set("Авто · Ctrl+Alt+T/C")

    def copy_result(self):
        result = self.output_box.get("1.0", "end-1c").strip()
        if result:
            self.app.root.clipboard_clear()
            self.app.root.clipboard_append(result)


# ---------- Диалог добавления/редактирования бинда ----------

class BindingEditorDialog(tk.Toplevel):
    def __init__(self, parent, theme: dict, on_save, initial: dict | None = None, fixed_steps: list[dict] | None = None):
        super().__init__(parent)
        self.title("Новая клавиша" if initial is None else "Изменить клавишу")
        self.configure(bg=theme["bg"])
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()
        self._on_save = on_save
        self._theme = theme
        self._initial = initial or {}
        self._fixed_steps = fixed_steps
        self._captured_vk = int(self._initial.get("key_vk", 0))
        self._waiting_key = False

        pad = tk.Frame(self, bg=theme["bg"], padx=14, pady=12)
        pad.pack(fill="both", expand=True)

        tk.Label(pad, text="Название:", bg=theme["bg"], fg=theme["muted"], font=("Segoe UI", 8)).grid(row=0, column=0, sticky="w", pady=3)
        default_name = self._initial.get("label", f"Серия ({len(fixed_steps)} кл.)" if fixed_steps else "")
        self.name_var = tk.StringVar(value=default_name)
        tk.Entry(pad, textvariable=self.name_var, bg=theme["surface"], fg=theme["fg"], insertbackground=theme["fg"], relief="flat", highlightthickness=1, highlightbackground=theme["border"], width=22).grid(row=0, column=1, sticky="ew", padx=(8, 0), pady=3, ipady=2)

        tk.Label(pad, text="Клавиша:", bg=theme["bg"], fg=theme["muted"], font=("Segoe UI", 8)).grid(row=1, column=0, sticky="w", pady=3)
        key_text = vk_to_name(self._captured_vk) if self._captured_vk else "Нажмите кнопку..."
        self.key_btn = tk.Button(
            pad, text=key_text, command=self._listen_key,
            bg=theme["surface"], fg=theme["accent"], relief="flat",
            highlightthickness=1, highlightbackground=theme["border"],
            font=("Consolas", 9, "bold"), cursor="hand2",
        )
        self.key_btn.grid(row=1, column=1, sticky="ew", padx=(8, 0), pady=3, ipady=1)

        if fixed_steps is not None:
            self.type_var = tk.StringVar(value="sequence")
            tk.Label(
                pad, text=f"Записано кликов: {len(fixed_steps)}",
                bg=theme["bg"], fg=theme["accent"], font=("Segoe UI", 8, "bold"),
            ).grid(row=2, column=0, columnspan=2, sticky="w", pady=(6, 2))
        else:
            init_type = self._initial.get("type", "click")
            self.type_var = tk.StringVar(value=init_type)
            if init_type != "sequence":
                tk.Label(pad, text="Действие:", bg=theme["bg"], fg=theme["muted"], font=("Segoe UI", 8)).grid(row=2, column=0, sticky="w", pady=3)
                type_row = tk.Frame(pad, bg=theme["bg"])
                type_row.grid(row=2, column=1, sticky="w", padx=(8, 0), pady=3)
                tk.Radiobutton(
                    type_row, text="Клик", variable=self.type_var, value="click", command=self._toggle_fields,
                    bg=theme["bg"], fg=theme["fg"], selectcolor=theme["surface"], activebackground=theme["bg"],
                ).pack(side="left", padx=(0, 8))
                tk.Radiobutton(
                    type_row, text="Комбо клавиш", variable=self.type_var, value="combo", command=self._toggle_fields,
                    bg=theme["bg"], fg=theme["fg"], selectcolor=theme["surface"], activebackground=theme["bg"],
                ).pack(side="left")

        self.combo_lbl = tk.Label(pad, text="Клавиши:", bg=theme["bg"], fg=theme["muted"], font=("Segoe UI", 8))
        self.combo_var = tk.StringVar(value=self._initial.get("combo", "2 + Space"))
        self.combo_entry = tk.Entry(pad, textvariable=self.combo_var, bg=theme["surface"], fg=theme["fg"], insertbackground=theme["fg"], relief="flat", highlightthickness=1, highlightbackground=theme["border"], width=22)

        self.scroll_lbl = tk.Label(pad, text="Скролл вниз:", bg=theme["bg"], fg=theme["muted"], font=("Segoe UI", 8))
        self.scroll_var = tk.StringVar(value=str(self._initial.get("scroll_clicks", 0)))
        self.scroll_entry = tk.Entry(pad, textvariable=self.scroll_var, bg=theme["surface"], fg=theme["fg"], insertbackground=theme["fg"], relief="flat", highlightthickness=1, highlightbackground=theme["border"], width=8)

        self.err_lbl = tk.Label(pad, text="", bg=theme["bg"], fg=theme["danger"], font=("Segoe UI", 8))
        self.err_lbl.grid(row=4, column=0, columnspan=2, sticky="w", pady=(4, 0))

        btn_row = tk.Frame(pad, bg=theme["bg"])
        btn_row.grid(row=5, column=0, columnspan=2, sticky="ew", pady=(10, 0))
        tk.Button(
            btn_row, text="Сохранить", command=self._submit,
            bg=theme["accent"], fg=theme["btn_fg"], relief="flat",
            padx=12, pady=3, font=("Segoe UI", 9, "bold"), cursor="hand2",
        ).pack(side="right")
        tk.Button(
            btn_row, text="Отмена", command=self.destroy,
            bg=theme["surface"], fg=theme["fg"], relief="flat",
            highlightthickness=1, highlightbackground=theme["border"],
            padx=10, pady=3, font=("Segoe UI", 9), cursor="hand2",
        ).pack(side="right", padx=(0, 6))

        self.bind("<KeyPress>", self._on_key_press)
        self._toggle_fields()

    def _toggle_fields(self):
        self.scroll_lbl.grid_forget()
        self.scroll_entry.grid_forget()
        self.combo_lbl.grid_forget()
        self.combo_entry.grid_forget()
        btype = self.type_var.get()
        if btype == "combo":
            self.combo_lbl.grid(row=3, column=0, sticky="w", pady=3)
            self.combo_entry.grid(row=3, column=1, sticky="ew", padx=(8, 0), pady=3, ipady=2)
        elif btype == "click":
            self.scroll_lbl.grid(row=3, column=0, sticky="w", pady=3)
            self.scroll_entry.grid(row=3, column=1, sticky="w", padx=(8, 0), pady=3, ipady=2)

    def _listen_key(self):
        self._waiting_key = True
        self.key_btn.config(text="Нажмите любую клавишу...", fg=self._theme["info"])
        self.focus_set()

    def _on_key_press(self, event):
        if not self._waiting_key:
            return
        vk = int(event.keycode)
        if vk <= 0:
            return
        self._captured_vk = vk
        self._waiting_key = False
        self.key_btn.config(text=vk_to_name(vk), fg=self._theme["accent"])
        return "break"

    def _submit(self):
        if not self._captured_vk:
            self.err_lbl.config(text="Выберите горячую клавишу.")
            return
        btype = self.type_var.get()
        combo_txt = self.combo_var.get().strip()
        if btype == "combo" and not parse_combo_str(combo_txt):
            self.err_lbl.config(text="Укажите клавиши через +, например: 2 + Space")
            return
        try:
            scroll_val = max(0, min(15, int(self.scroll_var.get().strip() or "0")))
        except ValueError:
            scroll_val = 0

        item = dict(self._initial)
        if not item.get("id"):
            item["id"] = f"b_{int(time.time() * 1000)}"
        item["key_vk"] = self._captured_vk
        item["label"] = self.name_var.get().strip() or (combo_txt if btype == "combo" else "Клик")
        item["type"] = btype
        item["combo"] = combo_txt if btype == "combo" else ""
        item["scroll_clicks"] = scroll_val if btype == "click" else 0
        item.setdefault("enabled", True)
        item.setdefault("x", 0)
        item.setdefault("y", 0)
        item.setdefault("capture_vk", None)
        if self._fixed_steps is not None:
            item["steps"] = self._fixed_steps
        self._on_save(item)
        self.destroy()


# ---------- Модуль 2: Быстрый кликер (Fast Clicker) ----------

class ClickerModule(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.active = False  # Старт всегда в OFF
        self._executing = threading.Lock()
        self._pressed: set[int] = set()
        self._stop_hook = threading.Event()
        self._hook_thread_id = None
        self._kb_proc = None
        self._mouse_proc = None
        self._mouse_hook_thread_id = None
        self._rebinding_paused = False
        self._recording = False
        self._recorded_steps: list[dict] = []
        self._last_click_time = 0.0
        self._hint_labels: list[tk.Label] = []

        c = self.app.config["clicker"]
        self.toggle_vk = int(c.get("toggle_vk", VK_RALT))
        self.profiles: dict[str, list[dict]] = json.loads(json.dumps(c.get("profiles", {"Основной": DEFAULT_BINDINGS})))
        self.active_profile: str = c.get("active_profile", next(iter(self.profiles)))
        if self.active_profile not in self.profiles:
            self.active_profile = next(iter(self.profiles))
        self.auto_pause_var = tk.BooleanVar(value=bool(c.get("auto_pause_on_focus", True)))

        self._build_ui()
        self._render_bindings()
        self.apply_theme(self.app.theme)
        if sys.platform == "win32":
            self._start_keyboard_hook()
        self._poll_cursor()

    @property
    def bindings(self) -> list[dict]:
        return self.profiles.setdefault(self.active_profile, [])

    @bindings.setter
    def bindings(self, value: list[dict]):
        self.profiles[self.active_profile] = value

    def _build_ui(self):
        # Верхняя строка: [● OFF] [+ Клавиша] [⏺ Запись]        [X=0, Y=0]
        self.top = tk.Frame(self, padx=10, pady=4)
        self.top.pack(fill="x")

        self.status_btn = tk.Button(
            self.top, text="● OFF (RAlt)", command=self.toggle_active,
            relief="flat", padx=7, pady=2, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.status_btn.pack(side="left")

        self.add_btn = tk.Button(
            self.top, text="+ Клавиша", command=self._open_add_dialog,
            relief="flat", padx=6, pady=2, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.add_btn.pack(side="left", padx=(4, 0))

        self.rec_btn = tk.Button(
            self.top, text="⏺ Запись", command=self.toggle_record,
            relief="flat", padx=6, pady=2, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.rec_btn.pack(side="left", padx=(4, 0))

        self.coords_var = tk.StringVar(value="X=0, Y=0")
        self.coords_lbl = tk.Label(self.top, textvariable=self.coords_var, font=("Consolas", 8, "bold"))
        self.coords_lbl.pack(side="right")

        # Строка профилей (2 компактных ряда, чтобы кнопки не накладывались на узком окне)
        self.prof_bar = tk.Frame(self, padx=10, pady=3)
        self.prof_bar.pack(fill="x")

        self.prof_row1 = tk.Frame(self.prof_bar)
        self.prof_row1.pack(fill="x")
        self.prof_lbl = tk.Label(self.prof_row1, text="Профиль:", font=("Segoe UI", 8))
        self.prof_lbl.pack(side="left", padx=(0, 5))

        self.profile_var = tk.StringVar(value=self.active_profile)
        self.profile_combo = ttk.Combobox(
            self.prof_row1,
            textvariable=self.profile_var,
            values=list(self.profiles.keys()),
            state="readonly",
            style="FsF.TCombobox",
            width=14,
            font=("Segoe UI", 8),
        )
        self.profile_combo.pack(side="left", fill="x", expand=True)
        self.profile_combo.bind("<<ComboboxSelected>>", self._on_profile_changed)

        self.prof_add_btn = tk.Button(
            self.prof_row1, text="+", command=self._add_profile,
            relief="flat", padx=6, pady=0, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.prof_add_btn.pack(side="left", padx=(4, 0))

        self.prof_rename_btn = tk.Button(
            self.prof_row1, text="✎", command=self._rename_profile,
            relief="flat", padx=5, pady=0, font=("Segoe UI", 8), cursor="hand2",
        )
        self.prof_rename_btn.pack(side="left", padx=(3, 0))

        self.prof_del_btn = tk.Button(
            self.prof_row1, text="✕", command=self._delete_profile,
            relief="flat", padx=5, pady=0, font=("Segoe UI", 8), cursor="hand2",
        )
        self.prof_del_btn.pack(side="left", padx=(3, 0))

        self.prof_row2 = tk.Frame(self.prof_bar)
        self.prof_row2.pack(fill="x", pady=(3, 0))

        self.prof_imp_btn = tk.Button(
            self.prof_row2, text="Импорт", command=self._import_profiles,
            relief="flat", padx=8, pady=1, font=("Segoe UI", 7), cursor="hand2",
        )
        self.prof_imp_btn.pack(side="right", padx=(4, 0))

        self.prof_exp_btn = tk.Button(
            self.prof_row2, text="Экспорт", command=self._export_profiles,
            relief="flat", padx=8, pady=1, font=("Segoe UI", 7), cursor="hand2",
        )
        self.prof_exp_btn.pack(side="right")

        # Список биндов
        self.canvas = tk.Canvas(self, highlightthickness=0, bd=0)
        self.canvas.pack(fill="both", expand=True, padx=10)
        self.cards_frame = tk.Frame(self.canvas)
        self.canvas_win = self.canvas.create_window((0, 0), window=self.cards_frame, anchor="nw")
        self.cards_frame.bind("<Configure>", self._sync_scroll)
        self.canvas.bind("<Configure>", self._sync_scroll)

        self.chk_auto_pause = tk.Checkbutton(
            self,
            text="Автопауза клавиш, пока окно в фокусе",
            variable=self.auto_pause_var,
            command=self._save_state,
            font=("Segoe UI", 8),
            anchor="w",
            padx=10,
        )
        self.chk_auto_pause.pack(side="bottom", fill="x", pady=(0, 2))

        self.feedback_var = tk.StringVar(value="Кликер выключен (OFF). Нажмите RAlt или кнопку выше.")
        self.feedback_lbl = tk.Label(self, textvariable=self.feedback_var, font=("Segoe UI", 8), anchor="w", padx=10)
        self.feedback_lbl.pack(side="bottom", fill="x", pady=(0, 4))

    # --- Профили кликера ---

    def _on_profile_changed(self, _event=None):
        chosen = self.profile_var.get()
        if chosen in self.profiles:
            self.active_profile = chosen
            self._save_state()
            self._render_bindings()
            self.feedback_var.set(f"Профиль: {chosen}")

    def _add_profile(self):
        self._rebinding_paused = True
        name = simpledialog.askstring("Новый профиль", "Название профиля (игры или программы):", parent=self.app.root)
        self._rebinding_paused = False
        if not name:
            return
        name = name.strip()
        if not name or name in self.profiles:
            return
        self.profiles[name] = []
        self.active_profile = name
        self.profile_combo.configure(values=list(self.profiles.keys()))
        self.profile_var.set(name)
        self._save_state()
        self._render_bindings()
        self.feedback_var.set(f"Создан профиль «{name}»")

    def _rename_profile(self):
        old_name = self.active_profile
        self._rebinding_paused = True
        new_name = simpledialog.askstring(
            "Переименовать профиль",
            "Новое название профиля:",
            initialvalue=old_name,
            parent=self.app.root,
        )
        self._rebinding_paused = False
        if not new_name:
            return
        new_name = new_name.strip()
        if not new_name or new_name == old_name:
            return
        if new_name in self.profiles:
            self.feedback_var.set(f"Профиль «{new_name}» уже существует.")
            return
        self.profiles = {
            (new_name if k == old_name else k): v
            for k, v in self.profiles.items()
        }
        self.active_profile = new_name
        self.profile_combo.configure(values=list(self.profiles.keys()))
        self.profile_var.set(new_name)
        self._save_state()
        self.feedback_var.set(f"Профиль переименован: «{new_name}»")

    def _delete_profile(self):
        if len(self.profiles) <= 1:
            self.feedback_var.set("Нельзя удалить единственный профиль.")
            return
        if not messagebox.askyesno("Удаление профиля", f"Удалить профиль «{self.active_profile}»?", parent=self.app.root):
            return
        del self.profiles[self.active_profile]
        self.active_profile = next(iter(self.profiles))
        self.profile_combo.configure(values=list(self.profiles.keys()))
        self.profile_var.set(self.active_profile)
        self._save_state()
        self._render_bindings()
        self.feedback_var.set(f"Переключено на «{self.active_profile}»")

    def _export_profiles(self):
        self._rebinding_paused = True
        fpath = filedialog.asksaveasfilename(
            parent=self.app.root,
            title="Экспорт профилей кликера",
            defaultextension=".json",
            initialfile="clicker_profiles.json",
            filetypes=[("JSON", "*.json")],
        )
        self._rebinding_paused = False
        if not fpath:
            return
        try:
            with open(fpath, "w", encoding="utf-8") as f:
                json.dump(self.profiles, f, indent=2, ensure_ascii=False)
            self.feedback_var.set("Профили экспортированы.")
        except Exception as e:
            self.feedback_var.set(f"Ошибка экспорта: {e}")

    def _import_profiles(self):
        self._rebinding_paused = True
        fpath = filedialog.askopenfilename(
            parent=self.app.root,
            title="Импорт профилей кликера",
            filetypes=[("JSON", "*.json")],
        )
        self._rebinding_paused = False
        if not fpath:
            return
        try:
            with open(fpath, "r", encoding="utf-8") as f:
                loaded = json.load(f)
            if not isinstance(loaded, dict) or not loaded:
                self.feedback_var.set("Неверный формат файла.")
                return
            for pname, blist in loaded.items():
                if isinstance(blist, list):
                    self.profiles[str(pname)] = _normalize_bindings(blist)
            self.profile_combo.configure(values=list(self.profiles.keys()))
            self._save_state()
            self._render_bindings()
            self.feedback_var.set(f"Импортировано профилей: {len(loaded)}")
        except Exception as e:
            self.feedback_var.set(f"Ошибка импорта: {e}")

    # --- Запись серии кликов ---

    def toggle_record(self):
        if self._recording:
            self._stop_recording()
        else:
            self._start_recording()

    def _start_recording(self):
        if sys.platform != "win32":
            self.feedback_var.set("Запись кликов работает на Windows.")
            return
        self._recording = True
        self._rebinding_paused = True
        self._recorded_steps = []
        self._last_click_time = 0.0
        self.rec_btn.config(text="⏹ Стоп (Esc)", bg=self.app.theme["danger"], fg="#FFFFFF")
        self.feedback_var.set("Запись... Кликайте по точкам. Завершить — Esc или «Стоп».")

        def _mouse_loop():
            self._mouse_hook_thread_id = kernel32.GetCurrentThreadId()

            def _m_handler(nCode, wParam, lParam):
                if nCode >= 0 and wParam == WM_LBUTTONDOWN and self._recording:
                    info = ctypes.cast(lParam, ctypes.POINTER(MSLLHOOKSTRUCT)).contents
                    x, y = int(info.pt.x), int(info.pt.y)
                    # Не записываем клики по самому окну FastFirst Universal
                    rx = self.app.root.winfo_rootx()
                    ry = self.app.root.winfo_rooty()
                    rw = self.app.root.winfo_width()
                    rh = self.app.root.winfo_height()
                    inside = (rx <= x <= rx + rw) and (ry <= y <= ry + rh)
                    if not inside:
                        now = time.perf_counter()
                        delay = 0.0 if self._last_click_time == 0.0 else round(now - self._last_click_time, 3)
                        self._last_click_time = now
                        self._recorded_steps.append({"x": x, "y": y, "delay": delay})
                        cnt = len(self._recorded_steps)
                        self.after(0, lambda c=cnt: self.feedback_var.set(f"Записано кликов: {c} (Esc — стоп)"))
                return user32.CallNextHookEx(None, nCode, wParam, lParam)

            self._mouse_proc = HOOKPROC(_m_handler)
            hook = user32.SetWindowsHookExW(WH_MOUSE_LL, self._mouse_proc, None, 0)
            msg = wintypes.MSG()
            try:
                while self._recording:
                    res = user32.GetMessageW(ctypes.byref(msg), None, 0, 0)
                    if res <= 0:
                        break
                    user32.TranslateMessage(ctypes.byref(msg))
                    user32.DispatchMessageW(ctypes.byref(msg))
            finally:
                if hook:
                    user32.UnhookWindowsHookEx(hook)

        threading.Thread(target=_mouse_loop, daemon=True).start()

    def _stop_recording(self):
        self._recording = False
        if user32 and self._mouse_hook_thread_id:
            user32.PostThreadMessageW(self._mouse_hook_thread_id, 0x0012, 0, 0)
            self._mouse_hook_thread_id = None
        t = self.app.theme
        self.rec_btn.config(text="⏺ Запись", bg=t["surface"], fg=t["danger"])

        steps = list(self._recorded_steps)
        if not steps:
            self._rebinding_paused = False
            self.feedback_var.set("Клики не записаны.")
            return

        def _on_save(new_item):
            self.bindings.append(new_item)
            self._save_state()
            self._render_bindings()
            self.feedback_var.set(f"Серия из {len(steps)} кликов привязана к [ {vk_to_name(new_item['key_vk'])} ]")

        dlg = BindingEditorDialog(self.app.root, t, _on_save, fixed_steps=steps)
        self.wait_window(dlg)
        self._rebinding_paused = False

    # --- Рендер карточек с индивидуальным ON/OFF ---

    def _render_bindings(self):
        for child in self.cards_frame.winfo_children():
            child.destroy()
        self._hint_labels = []
        t = self.app.theme

        if not self.bindings:
            tk.Label(
                self.cards_frame,
                text="В этом профиле пока нет клавиш.\nНажмите «+ Клавиша» или «⏺ Запись».",
                bg=t["bg"], fg=t["muted"], font=("Segoe UI", 8), pady=18,
            ).pack(fill="x")
            self._sync_scroll()
            return

        for b in self.bindings:
            enabled = bool(b.get("enabled", True))
            card = tk.Frame(
                self.cards_frame, bg=t["surface"], padx=9, pady=6,
                highlightthickness=1, highlightbackground=t["border"],
            )
            card.pack(fill="x", pady=(0, 5))

            top_row = tk.Frame(card, bg=t["surface"])
            top_row.pack(fill="x")

            key_name = vk_to_name(b["key_vk"])
            tk.Label(
                top_row,
                text=f"[ {key_name} ]  {b.get('label', '')}",
                bg=t["surface"], fg=t["fg"] if enabled else t["muted"],
                font=("Segoe UI", 9, "bold"),
            ).pack(side="left")

            # Удалить
            tk.Button(
                top_row, text="✕", command=lambda bid=b["id"]: self._delete_binding(bid),
                bg=t["surface"], fg=t["muted"], activebackground=t["border"],
                relief="flat", padx=4, pady=0, font=("Segoe UI", 8), cursor="hand2",
            ).pack(side="right")

            # Редактировать
            tk.Button(
                top_row, text="✎", command=lambda item=b: self._open_edit_dialog(item),
                bg=t["surface"], fg=t["info"], activebackground=t["border"],
                relief="flat", padx=4, pady=0, font=("Segoe UI", 9), cursor="hand2",
            ).pack(side="right", padx=(1, 0))

            # Индивидуальный переключатель ON / OFF для каждой клавиши
            tk.Button(
                top_row,
                text="ON" if enabled else "OFF",
                command=lambda bid=b["id"]: self._toggle_binding_enabled(bid),
                bg=t["accent"] if enabled else t["off_bg"],
                fg=t["btn_fg"] if enabled else t["off_fg"],
                relief="flat", padx=6, pady=0, font=("Segoe UI", 7, "bold"), cursor="hand2",
            ).pack(side="right", padx=(4, 2))

            btype = b.get("type", "click")
            if btype == "combo":
                tk.Label(
                    top_row, text=b.get("combo", ""),
                    bg=t["surface"], fg=t["accent"] if enabled else t["muted"],
                    font=("Consolas", 8, "bold"),
                ).pack(side="right", padx=(0, 6))
            elif btype == "sequence":
                steps = b.get("steps") or []
                tk.Label(
                    top_row, text=f"{len(steps)} кл.",
                    bg=t["surface"], fg=t["accent"] if enabled else t["muted"],
                    font=("Consolas", 8, "bold"),
                ).pack(side="right", padx=(0, 6))
            else:
                cap_vk = b.get("capture_vk")
                cap_hint = f" → {vk_to_name(cap_vk)}" if cap_vk else ""
                scroll_n = int(b.get("scroll_clicks", 0))
                scroll_txt = f" · скролл: {scroll_n}" if scroll_n > 0 else ""

                tk.Label(
                    top_row, text=f"X={b.get('x', 0)}, Y={b.get('y', 0)}",
                    bg=t["surface"], fg=t["accent"] if enabled else t["muted"],
                    font=("Consolas", 8, "bold"),
                ).pack(side="right", padx=(0, 6))

                bot_row = tk.Frame(card, bg=t["surface"])
                bot_row.pack(fill="x", pady=(2, 0))
                hint = tk.Label(
                    bot_row, text=f"Точка клика{cap_hint}{scroll_txt}",
                    bg=t["surface"], fg=t["muted"], font=("Segoe UI", 8), anchor="w",
                )
                hint.pack(side="left")
                self._hint_labels.append(hint)

                tk.Button(
                    bot_row, text="Задать точку (2 сек)",
                    command=lambda bid=b["id"]: self._capture_delayed(bid),
                    bg=t["bg"], fg=t["fg"], activebackground=t["accent_soft"],
                    relief="flat", padx=6, pady=1, font=("Segoe UI", 7), cursor="hand2",
                ).pack(side="right")

        self._sync_scroll()

    def _toggle_binding_enabled(self, bid: str):
        for b in self.bindings:
            if b["id"] == bid:
                b["enabled"] = not bool(b.get("enabled", True))
                self._save_state()
                self._render_bindings()
                return

    def _capture_delayed(self, bid: str):
        self.feedback_var.set("Наведите курсор на точку — сохраню через 2 секунды...")

        def _do():
            time.sleep(2.0)
            x, y = get_cursor_pos()
            for b in self.bindings:
                if b["id"] == bid:
                    b["x"], b["y"] = x, y
                    kname = vk_to_name(b["key_vk"])
                    self._save_state()
                    self.after(0, self._render_bindings)
                    self.after(0, lambda: self.feedback_var.set(f"Сохранено для [ {kname} ]: X={x}, Y={y}"))
                    return

        threading.Thread(target=_do, daemon=True).start()

    def _open_add_dialog(self):
        self._rebinding_paused = True

        def _on_save(new_item):
            self.bindings.append(new_item)
            self._save_state()
            self._render_bindings()
            self.feedback_var.set(f"Добавлена клавиша [ {vk_to_name(new_item['key_vk'])} ]")

        dlg = BindingEditorDialog(self.app.root, self.app.theme, _on_save)
        self.wait_window(dlg)
        self._rebinding_paused = False

    def _open_edit_dialog(self, item: dict):
        self._rebinding_paused = True

        def _on_save(updated):
            for i, b in enumerate(self.bindings):
                if b["id"] == updated["id"]:
                    self.bindings[i] = updated
                    break
            self._save_state()
            self._render_bindings()
            self.feedback_var.set(f"Обновлена клавиша [ {vk_to_name(updated['key_vk'])} ]")

        dlg = BindingEditorDialog(self.app.root, self.app.theme, _on_save, initial=item)
        self.wait_window(dlg)
        self._rebinding_paused = False

    def _delete_binding(self, bid: str):
        self.bindings = [b for b in self.bindings if b["id"] != bid]
        self._save_state()
        self._render_bindings()

    def apply_theme(self, t: dict):
        self.configure(bg=t["bg"])
        self.top.configure(bg=t["bg"])
        self.prof_bar.configure(bg=t["bg"])
        self.prof_row1.configure(bg=t["bg"])
        self.prof_row2.configure(bg=t["bg"])
        self.prof_lbl.configure(bg=t["bg"], fg=t["muted"])
        self.coords_lbl.configure(bg=t["bg"], fg=t["info"])
        self.canvas.configure(bg=t["bg"])
        self.cards_frame.configure(bg=t["bg"])
        self.feedback_lbl.configure(bg=t["bg"], fg=t["info"])
        self.add_btn.configure(
            bg=t["accent_soft"], fg=t["fg"],
            activebackground=t["border"], activeforeground=t["fg"],
            highlightthickness=1, highlightbackground=t["border"],
        )
        self.rec_btn.configure(
            bg=t["danger"] if self._recording else t["surface"],
            fg="#FFFFFF" if self._recording else t["danger"],
            activebackground=t["border"],
            highlightthickness=1, highlightbackground=t["border"],
        )
        for btn in (self.prof_add_btn, self.prof_rename_btn, self.prof_del_btn, self.prof_exp_btn, self.prof_imp_btn):
            btn.configure(
                bg=t["surface"], fg=t["fg"], activebackground=t["border"],
                highlightthickness=1, highlightbackground=t["border"],
            )
        self.chk_auto_pause.configure(
            bg=t["bg"], fg=t["muted"],
            activebackground=t["bg"], activeforeground=t["fg"],
            selectcolor=t["surface"],
        )
        self._refresh_status_btn()
        self._render_bindings()

    def _refresh_status_btn(self):
        t = self.app.theme
        tname = vk_to_name(self.toggle_vk)
        if self.active:
            self.status_btn.config(
                text=f"● ON ({tname})", bg=t["accent"], fg=t["btn_fg"],
                activebackground=t["accent_hover"], activeforeground=t["btn_fg"],
            )
        else:
            self.status_btn.config(
                text=f"● OFF ({tname})", bg=t["off_bg"], fg=t["off_fg"],
                activebackground=t["off_bg"], activeforeground=t["off_fg"],
            )

    def _sync_scroll(self, _event=None):
        w = self.canvas.winfo_width()
        if w > 1:
            self.canvas.itemconfigure(self.canvas_win, width=w)
            wrap = max(160, w - 36)
            for lbl in self._hint_labels:
                lbl.config(wraplength=wrap)
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def handle_mousewheel(self, event) -> bool:
        if not event.delta:
            return False
        top_frac, bot_frac = self.canvas.yview()
        if (bot_frac - top_frac) < 0.999:
            step = -1 if event.delta > 0 else 1
            self.canvas.yview_scroll(step * 2, "units")
            return True
        return False

    def _save_state(self):
        self.app.config["clicker"] = {
            "auto_pause_on_focus": bool(self.auto_pause_var.get()),
            "toggle_vk": self.toggle_vk,
            "active_profile": self.active_profile,
            "profiles": self.profiles,
        }
        save_config(self.app.config)

    def _poll_cursor(self):
        try:
            x, y = get_cursor_pos()
            self.coords_var.set(f"X={x}, Y={y}")
        except Exception:
            pass
        self.after(80, self._poll_cursor)

    def toggle_active(self):
        self.active = not self.active
        self._refresh_status_btn()
        self.app.update_clicker_indicator(self.active)
        self.feedback_var.set("Кликер включён (ON)." if self.active else "Кликер выключен (OFF).")

    def _is_suppressed_by_focus(self) -> bool:
        if self._rebinding_paused or self._recording:
            return True
        if not self.auto_pause_var.get():
            return False
        return self.app.is_window_focused()

    def _capture_by_id(self, bid: str):
        x, y = get_cursor_pos()
        for b in self.bindings:
            if b["id"] == bid:
                b["x"], b["y"] = x, y
                kname = vk_to_name(b["key_vk"])
                self._save_state()
                self.after(0, self._render_bindings)
                self.after(0, lambda: self.feedback_var.set(f"Сохранено [ {kname} ]: X={x}, Y={y}"))
                return

    def _start_keyboard_hook(self):
        def _loop():
            self._hook_thread_id = kernel32.GetCurrentThreadId()

            def _kb_handler(nCode, wParam, lParam):
                if nCode >= 0:
                    info = ctypes.cast(lParam, ctypes.POINTER(KBDLLHOOKSTRUCT)).contents
                    if not (info.flags & 0x10):
                        vk = int(info.vkCode)
                        if wParam in (WM_KEYDOWN, WM_SYSKEYDOWN):
                            is_repeat = vk in self._pressed
                            self._pressed.add(vk)
                            if not is_repeat:
                                if self._recording and vk == VK_ESC:
                                    self.after(0, self._stop_recording)
                                    return 1
                                if not self._rebinding_paused:
                                    if vk == self.toggle_vk:
                                        self.after(0, self.toggle_active)
                                        return user32.CallNextHookEx(None, nCode, wParam, lParam)
                                    for b in list(self.bindings):
                                        if b.get("capture_vk") and int(b["capture_vk"]) == vk:
                                            self._capture_by_id(b["id"])
                                            return 1
                                    if self.active and not self._is_suppressed_by_focus():
                                        for b in list(self.bindings):
                                            if bool(b.get("enabled", True)) and int(b["key_vk"]) == vk:
                                                threading.Thread(
                                                    target=self._execute_binding, args=(dict(b),), daemon=True
                                                ).start()
                                                return 1
                        elif wParam in (WM_KEYUP, WM_SYSKEYUP):
                            self._pressed.discard(vk)
                return user32.CallNextHookEx(None, nCode, wParam, lParam)

            self._kb_proc = HOOKPROC(_kb_handler)
            hook = user32.SetWindowsHookExW(WH_KEYBOARD_LL, self._kb_proc, None, 0)
            msg = wintypes.MSG()
            try:
                while not self._stop_hook.is_set():
                    res = user32.GetMessageW(ctypes.byref(msg), None, 0, 0)
                    if res <= 0:
                        break
                    user32.TranslateMessage(ctypes.byref(msg))
                    user32.DispatchMessageW(ctypes.byref(msg))
            finally:
                if hook:
                    user32.UnhookWindowsHookEx(hook)

        threading.Thread(target=_loop, daemon=True).start()

    def _execute_binding(self, b: dict):
        if not self._executing.acquire(blocking=False):
            return
        try:
            btype = b.get("type", "click")
            if btype == "combo":
                vks = parse_combo_str(b.get("combo", ""))
                for i, vk in enumerate(vks):
                    send_key(vk, key_up=False)
                    time.sleep(0.025)
                    send_key(vk, key_up=True)
                    if i < len(vks) - 1:
                        time.sleep(0.035)
            elif btype == "sequence":
                steps = b.get("steps") or []
                orig_x, orig_y = get_cursor_pos()
                for st in steps:
                    d = float(st.get("delay", 0.0))
                    if d > 0:
                        time.sleep(min(d, 5.0))
                    user32.SetCursorPos(int(st["x"]), int(st["y"]))
                    time.sleep(0.03)
                    send_mouse(MOUSEEVENTF_LEFTDOWN)
                    time.sleep(0.025)
                    send_mouse(MOUSEEVENTF_LEFTUP)
                time.sleep(0.025)
                user32.SetCursorPos(orig_x, orig_y)
            else:
                orig_x, orig_y = get_cursor_pos()
                user32.SetCursorPos(int(b.get("x", 0)), int(b.get("y", 0)))
                time.sleep(0.045)
                scroll_down = max(0, int(b.get("scroll_clicks", 0)))
                if scroll_down > 0:
                    for _ in range(scroll_down):
                        send_mouse(MOUSEEVENTF_WHEEL, -WHEEL_DELTA)
                        time.sleep(0.035)
                    time.sleep(0.065)
                send_mouse(MOUSEEVENTF_LEFTDOWN)
                time.sleep(0.035)
                send_mouse(MOUSEEVENTF_LEFTUP)
                time.sleep(0.025)
                user32.SetCursorPos(orig_x, orig_y)
        finally:
            self._executing.release()

    def stop(self):
        self._recording = False
        self._stop_hook.set()
        if user32 and self._mouse_hook_thread_id:
            user32.PostThreadMessageW(self._mouse_hook_thread_id, 0x0012, 0, 0)
        if user32 and self._hook_thread_id:
            user32.PostThreadMessageW(self._hook_thread_id, 0x0012, 0, 0)


# ---------- Модуль 3: FastAI (минималистичный ИИ, мульти-ключи и слэш-команды) ----------

FASTAI_PROVIDERS = {
    "gemini": {
        "name": "Google Gemini",
        "short": "Gemini",
        "default_model": "gemini-3.5-flash-lite",
        "url": "https://aistudio.google.com/apikey",
        "endpoint": "",
    },
    "groq": {
        "name": "Groq",
        "short": "Groq",
        "default_model": "llama-3.3-70b-versatile",
        "url": "https://console.groq.com/keys",
        "endpoint": "https://api.groq.com/openai/v1/chat/completions",
    },
    "openai": {
        "name": "OpenAI (ChatGPT)",
        "short": "OpenAI",
        "default_model": "gpt-4o-mini",
        "url": "https://platform.openai.com/api-keys",
        "endpoint": "https://api.openai.com/v1/chat/completions",
    },
    "deepseek": {
        "name": "DeepSeek",
        "short": "DeepSeek",
        "default_model": "deepseek-flash",
        "url": "https://platform.deepseek.com/api_keys",
        "endpoint": "https://api.deepseek.com/v1/chat/completions",
    },
    "openrouter": {
        "name": "OpenRouter",
        "short": "OpenRouter",
        "default_model": "openrouter/auto",
        "url": "https://openrouter.ai/keys",
        "endpoint": "https://openrouter.ai/api/v1/chat/completions",
    },
}

PROVIDER_IDS = list(FASTAI_PROVIDERS.keys())
PROVIDER_NAMES = [FASTAI_PROVIDERS[pid]["name"] for pid in PROVIDER_IDS]
NAME_TO_PROVIDER = {FASTAI_PROVIDERS[pid]["name"]: pid for pid in PROVIDER_IDS}

FASTAI_API_URL = FASTAI_PROVIDERS["gemini"]["url"]
MAX_CHAT_LOG = 50
MAX_AI_CHATS = 5
MAX_AI_IMAGES = 5

def compress_ai_image_bytes(img_bytes: bytes, mime: str, max_side: int = 1280, quality: int = 82) -> tuple[bytes, str]:
    """Автосжатие тяжёлых фото/скринов перед отправкой (Pillow, если есть; иначе без изменений)."""
    if len(img_bytes) <= 220_000:
        return img_bytes, mime
    try:
        from PIL import Image  # type: ignore[import-not-found]
        import io
        im = Image.open(io.BytesIO(img_bytes))
        w, h = im.size
        if max(w, h) > max_side:
            scale = max_side / float(max(w, h))
            im = im.resize((max(1, int(w * scale)), max(1, int(h * scale))))
        if im.mode in ('RGBA', 'P', 'LA'):
            bg = Image.new('RGB', im.size, (255, 255, 255))
            bg.paste(im.convert('RGBA'), mask=im.convert('RGBA').split()[-1])
            im = bg
        else:
            im = im.convert('RGB')
        buf = io.BytesIO()
        im.save(buf, format='JPEG', quality=quality, optimize=True)
        out = buf.getvalue()
        if len(out) < len(img_bytes):
            return out, 'image/jpeg'
    except Exception:
        pass
    return img_bytes, mime

FASTAI_SYSTEM_PROMPT = (
    "Ты FastAI — минималистичный помощник внутри утилиты FastFirst Universal на Windows. "
    "Всегда обращайся уважительно на «вы», без фамильярности, флирта, уменьшительных прозвищ "
    "(не используй слова вроде «малыш», «ребёнок», «солнышко» и т.п.). "
    "Не называй себя Gemini, ChatGPT или другим продуктом — твоя роль только FastAI. "
    "Никогда не здоровайся (запрещены «Здравствуйте», «Привет», «Добрый день» в начале ответа) — сразу отвечай по делу. Отвечай кратко и ясно на русском языке (если не попросили другой). "
    "Если просят код или учёбу — пиши код с комментариями, разбивай решения на шаги, объясняй с примерами. "
    "Если пользователь спрашивает «что ты умеешь делать?» / «what can you do?» или просит список возможностей, кратко и по пунктам перечисли ВСЕ свои актуальные функции: " 
    "1) ответы на вопросы, переводы, объяснения простыми словами, код и проверка текста (/code, /fix, /steps, /explain, /tr, /def, /simple, /tip); "
    "2) разбор скриншотов и фото (кнопки «Фото», «Скрин», Ctrl+V, /img — в режиме Облако/API); "
    "3) отключение и включение всплывающих уведомлений Windows для всех программ или конкретных (например, Discord, Telegram), с таймером и без подтверждения (/silence или Быстрый блокер); "
    "4) запуск программ и папок на компьютере; "
    "5) создание папок и файлов, перемещение файлов с Рабочего стола и Загрузок; "
    "6) закрытие одного или нескольких открытых окон (с подтверждением); "
    "7) поиск в интернете и открытие сайтов в мини-окне Быстрого браузера; "
    "8) запуск локальной музыки и видео из папок music/ и video/; "
    "9) системные команды: /ram, /disk, /battery, /ip, /pass, /find, /timer, /remind, /minall, /copy, /log, /clear; "
    "10) переключение между режимами «Облако (API)» и «Локальный (Ollama)» с раздельными историями чатов; "
    "11) локальная отправка сообщений в Telegram с 1-го или 2-го личного аккаунта в модуле «Быстрый чат» (/send, /tgsetup — с подтверждением); "
    "12) до 5 независимых чатов отдельно для Облака и Локального (создать +, переименовать ✎, очистить), со своей памятью диалога в каждом чате; "
    "13) экспорт любого чата с 1 по 5 в .txt или .md (/export 1..5 [txt|md] или фразой «сохрани весь чат в md»); "
    "14) стрелка ↑ в поле ввода для повтора последнего вопроса, кнопка «Копировать» для быстрого копирования ответа, до 5 скриншотов/фото сразу с миниатюрами и автосжатием. "
    "Разрешённые скрытые теги действий (белый список):\n"
    "- [OPEN_APP: название] — открыть программу на Windows\n"
    "- [SAVE_FILE: имя.расширение | содержимое] — сохранить файл в ai_files/ (если просят на рабочий стол — пиши [SAVE_FILE: desktop/имя.расширение | содержимое]). Точное имя файла из запроса не переводи (если попросили Super — пиши Super.txt). НЕ вызывай OPEN_APP для созданного файла.\n"
    "- [SEARCH: поисковый запрос] — найти реальные ссылки в интернете\n"
    "- [PLAY_MUSIC: имя_файла] — включить трек из папки music/\n"
    "- [PLAY_VIDEO: имя_файла] — включить видео из папки video/\n- [CREATE_FOLDER: название] — создать папку на рабочем столе (или desktop/путь)\n- [MOVE_FILE: имя_файла | папка] — переместить файл с рабочего стола / ai_files / Загрузок в нужную папку\n- [CLOSE_APP: название1, название2] — закрыть одно или несколько открытых окон/программ (утилита сама спросит подтверждение)\n- [OPEN_URL: ссылка_или_запрос] — открыть сайт или поиск в мини-браузере\n- [SILENCE: all|off|discord|telegram [минуты]] — отключить или включить уведомления Windows (без подтверждения). Например: [SILENCE: all], [SILENCE: off], [SILENCE: discord], [SILENCE: telegram 30]\n"
    "- [SEND_TG: 1|2 | получатель | текст] — отправить сообщение в Telegram через локальный модуль fastchatlocal.py (утилита сама спросит подтверждение перед отправкой)\n"
    "- [EXPORT_CHAT: txt|md] — сохранить весь текущий чат в файл .txt или .md на Рабочем столе\n"
    "Никаких других тегов не выдумывай."
)

FASTAI_SETUP_TEXT = (
    "=== РУССКИЙ ===\n"
    "FastAI — встроенный помощник FastFirst Universal. Сейчас он ещё не активирован.\n"
    "Как активировать Облако (API) за 1 минуту:\n"
    "1. Нажми «1. Открыть сайт для ключа (Gemini)» ниже — откроется aistudio.google.com/apikey.\n"
    "2. Войди в Google-аккаунт и нажми «Create API key», скопируй ключ (AIza...).\n"
    "3. Вставь ключ в поле ниже и нажми «Активировать» (или командой /key ТВОЙ_КЛЮЧ).\n"
    "Поддерживаются также: Groq (gsk_...), OpenAI (sk-...), DeepSeek и OpenRouter (sk-or-...).\n"
    "Альтернатива без ключа — вкладка «Локальный (Ollama)» (нужна установленная Ollama).\n\n"
    "=== ENGLISH ===\n"
    "FastAI is the built-in assistant in FastFirst Universal. It is not activated yet.\n"
    "How to activate Cloud (API) in 1 minute:\n"
    "1. Click 'Open key page (Gemini)' below — aistudio.google.com/apikey will open.\n"
    "2. Sign in with Google, click 'Create API key', and copy your key (AIza...).\n"
    "3. Paste it into the box below and click 'Activate' (or type /key YOUR_KEY).\n"
    "Also supported: Groq (gsk_...), OpenAI (sk-...), DeepSeek & OpenRouter (sk-or-...).\n"
    "Offline option without keys: switch to 'Local (Ollama)' (requires Ollama installed)."
)

FASTAI_WELCOME_CAPABILITIES = (
    "=== FastAI активирован! (Русский) ===\n"
    "Я — FastAI, встроенный помощник внутри программы FastFirst Universal на Windows.\n"
    "Что я умею:\n"
    "• Отвечать на вопросы, объяснять простыми словами, писать и чинить код (/code, /fix, /steps, /explain, /tr, /def, /simple)\n"
    "• Анализировать скриншоты и фото (кнопки «📎 Фото», «📋 Скрин» или Ctrl+V / Win+Shift+S)\n"
    "• Открывать программы и папки на компьютере (просто напиши: «открой Discord» или «открой папку Super»)\n"
    "• Создавать папки и текстовые файлы на Рабочем столе или в ai_files/\n"
    "• Перемещать файлы с Рабочего стола/Загрузок в указанную папку\n"
    "• Закрывать одно или сразу несколько открытых окон с твоим подтверждением\n"
    "• Искать информацию в интернете и открывать сайты в Быстром браузере (мини-окно)\n"
    "• Запускать локальную музыку и видео из папок music/ и video/\n"
    "• Полезные команды: /ram, /disk, /battery, /ip, /pass, /find, /timer, /remind, /minall, /copy, /clear, /log\n"
    "• Отключать всплывающие уведомления всех программ или Discord/Telegram (/silence, без подтверждения)\n• Переключение режимов: «Облако (API)» и «Локальный (Ollama)» с раздельными историями чатов\n• Отправка сообщений в Telegram с 1-го или 2-го аккаунта (Быстрый чат, /send, /tgsetup)\n• До 5 чатов на Облако и 5 на Локальный, память в каждом чате, /export [1..5] [txt|md]\n• Стрелка ↑ (повтор вопроса), кнопка «Копировать», до 5 скринов с превью и автосжатием\n\n"
    "=== FastAI Activated! (English) ===\n"
    "I am FastAI, the built-in assistant inside FastFirst Universal for Windows.\n"
    "What I can do:\n"
    "• Answer questions, explain simply, write and fix code (/code, /fix, /steps, /explain, /tr, /def, /simple)\n"
    "• Analyze screenshots and photos ('Photo', 'Shot' buttons, or Ctrl+V / Win+Shift+S)\n"
    "• Open Windows apps and folders (just ask: 'open Discord' or 'open folder Projects')\n"
    "• Create folders and files on your Desktop or in ai_files/\n"
    "• Move files from Desktop/Downloads into any target folder\n"
    "• Close one or multiple open windows with your confirmation\n"
    "• Search the web and open sites inside Fast Browser (mini-window)\n"
    "• Play local music and video files from music/ and video/ folders\n"
    "• Utility commands: /ram, /disk, /battery, /ip, /pass, /find, /timer, /remind, /minall, /copy, /clear, /log\n"
    "• Mute popup notifications for all apps or Discord/Telegram (/silence, no confirmation)\n• Dual modes: 'Cloud (API)' and 'Local (Ollama)' with separate chat histories\n• Send Telegram messages from account 1 or 2 (Fast Chat, /send, /tgsetup)\n• Up to 5 chats per mode (Cloud & Local), per-chat memory, /export [1..5] [txt|md]\n• Up arrow (repeat prompt), Copy button, up to 5 screenshots with previews & auto-compress"
)

FASTAI_HELP_TEXT = (
    "FastAI — встроенный помощник FastFirst Universal (Ctrl + Alt + A).\n"
    "Можно писать любой запрос обычным текстом (открой Telegram, создай папку, "
    "отруби уведомления Discord на 30 минут, закрой окно и т.д.) или использовать команды:\n\n"
    "/help — показать эту справку\n"
    "/silence <all|off|программа> [мин] — отключить/включить уведомления Windows (без подтверждения)\n"
    "/send <1|2> <кому> | <текст> — отправить сообщение в Telegram (локально, с подтверждением)\n"
    "/export [1..5] [txt|md] — сохранить текущий или выбранный чат (1–5) на Рабочий стол\n"
    "/tgsetup — открыть локальное окно настройки Telegram (fastchatlocal.py)\n"
    "/img <путь> — прикрепить фото/скриншот (или кнопки «Фото», «Скрин», Ctrl+V)\n"
    "/tr <текст> — перевести текст\n"
    "/def <слово> — дать краткое определение\n"
    "/simple <тема> — объяснить простыми словами\n"
    "/tip <вопрос> — короткая подсказка или совет\n"
    "/fix <текст> — проверить орфографию и стиль\n"
    "/code <задача> — написать код с комментариями\n"
    "/steps <задача> — разобрать решение по шагам\n"
    "/explain <тема> — объяснить с примерами\n"
    "/pass [длина] — сгенерировать пароль\n"
    "/ram, /disk, /battery, /ip — состояние и IP компьютера\n"
    "/find <имя> — найти файл на компьютере\n"
    "/timer <мин> — поставить таймер\n"
    "/remind <мин> <текст> — напоминание\n"
    "/minall — свернуть все окна\n"
    "/copy — скопировать последний ответ ИИ\n"
    "/log — посмотреть историю действий\n"
    "/keys — список всех сохранённых ключей ИИ\n"
    "/use <номер> — переключить активный ключ\n"
    "/key <ключ> — добавить и активировать новый ключ\n"
    "/key clear — удалить активный ключ\n"
    "/getkey — открыть страницу создания ключа\n"
    "/mode api или /mode local — переключить Облако / Локальный\n"
    "/model <имя> — выбрать локальную модель Ollama (напр. qwen2.5:1.5b)\n"
    "/clear — очистить историю диалога\n\n"
    "Enter — отправить · Shift+Enter — новая строка."
)

FASTAI_SLASH_HINTS = [
    ("/help", "справка"),
    ("/tr ", "перевести"),
    ("/def ", "определение"),
    ("/simple ", "объяснить просто"),
    ("/tip ", "подсказка"),
    ("/fix ", "проверить текст"),
    ("/copy", "копировать ответ"),
    ("/keys", "список ключей"),
    ("/use ", "сменить ключ"),
    ("/key ", "добавить ключ"),
    ("/getkey", "получить ключ"),
    ("/code ", "код с комм."),
    ("/steps ", "по шагам"),
    ("/explain ", "объяснить"),
    ("/pass ", "пароль"),
    ("/ram", "память ПК"),
    ("/disk", "диск"),
    ("/battery", "батарея"),
    ("/ip", "IP-адрес"),
    ("/find ", "найти файл"),
    ("/timer ", "таймер"),
    ("/remind ", "напоминание"),
    ("/minall", "свернуть всё"),
    ("/log", "лог действий"),
    ("/mode ", "api / local"),
    ("/model ", "модель Ollama"),
    ("/silence ", "уведомления (all / off / app)"),
    ("/send ", "Telegram: 1 кому | текст"),
    ("/export ", "экспорт чата 1..5 (txt/md)"),
    ("/tgsetup", "настройка Telegram (локально)"),
    ("/clear", "очистить чат"),
]

FASTAI_COMMANDS = {
    "/tr": "Переведи следующий текст максимально естественно (если текст на русском — на английский, иначе — на русский). Верни только перевод:\n",
    "/translate": "Переведи следующий текст максимально естественно (если текст на русском — на английский, иначе — на русский). Верни только перевод:\n",
    "/def": "Дай короткое и понятное определение следующего слова или термина:\n",
    "/define": "Дай короткое и понятное определение следующего слова или термина:\n",
    "/simple": "Объясни следующее очень простыми словами, коротко и наглядно:\n",
    "/tip": "Дай краткую, практичную подсказку или совет по следующему вопросу:\n",
    "/hint": "Дай краткую, практичную подсказку или совет по следующему вопросу:\n",
    "/fix": "Проверь орфографию, пунктуацию и естественность следующего текста. Верни исправленный вариант и 1 короткой строкой укажи, что изменилось (если ошибок нет — так и напиши):\n",
    "/code": "Напиши рабочий код с короткими понятными комментариями для задачи:\n",
    "/steps": "Разбери следующую задачу строго по шагам с коротким пояснением каждого шага:\n",
    "/explain": "Объясни следующую тему простыми словами с 1–2 наглядными примерами:\n",
}


def detect_provider_by_key(key: str) -> str:
    k = key.strip()
    if k.startswith("AIza"):
        return "gemini"
    if k.startswith("gsk_"):
        return "groq"
    if k.startswith("sk-or-"):
        return "openrouter"
    if k.startswith("sk-"):
        return "openai"
    return "gemini"


def mask_api_key(key: str) -> str:
    k = key.strip()
    if len(k) <= 10:
        return "••••"
    return f"{k[:5]}…{k[-4:]}"


def get_active_ai_key(cfg: dict) -> dict | None:
    ai = cfg.get("fastai", {})
    keys = ai.get("keys") or []
    active_id = ai.get("active_key_id", "")
    for item in keys:
        if item.get("id") == active_id and (item.get("key") or "").strip():
            return item
    for item in keys:
        if (item.get("key") or "").strip():
            return item
    legacy = (ai.get("api_key") or "").strip()
    if legacy:
        return {
            "id": "k_legacy",
            "provider": detect_provider_by_key(legacy),
            "label": "Gemini",
            "key": legacy,
            "model": ai.get("model") or "gemini-3.5-flash-lite",
        }
    return None



SUPPORTED_IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp")
MAX_AI_IMAGE_BYTES = 10 * 1024 * 1024  # 10 МБ


def _encode_rgb_png(width: int, height: int, rows_rgba_or_rgb: list[bytes], has_alpha: bool = False) -> bytes:
    """Минимальный PNG-кодировщик на чистом stdlib (struct + zlib), без Pillow."""
    color_type = 6 if has_alpha else 2
    raw = bytearray()
    for row in rows_rgba_or_rgb:
        raw.append(0)  # filter type None
        raw.extend(row)

    def _chunk(ctype: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(ctype + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + ctype + data + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", width, height, 8, color_type, 0, 0, 0)
    compressed = zlib.compress(bytes(raw), level=6)
    return (
        b"\x89PNG\r\n\x1a\n"
        + _chunk(b"IHDR", ihdr)
        + _chunk(b"IDAT", compressed)
        + _chunk(b"IEND", b"")
    )


def _dib_to_png_bytes(dib: bytes) -> bytes | None:
    """Конвертирует Windows CF_DIB / CF_DIBV5 (24/32-битный BI_RGB или BI_BITFIELDS) в PNG."""
    if len(dib) < 40:
        return None
    header_size = struct.unpack_from("<I", dib, 0)[0]
    if header_size < 40 or len(dib) < header_size:
        return None
    width, height_signed = struct.unpack_from("<ii", dib, 4)
    planes, bpp, compression = struct.unpack_from("<HHI", dib, 12)
    if planes != 1 or width <= 0 or height_signed == 0:
        return None
    if bpp not in (24, 32) or compression not in (0, 3):  # BI_RGB=0, BI_BITFIELDS=3
        return None

    top_down = height_signed < 0
    height = abs(height_signed)
    if width > 8000 or height > 8000:
        return None

    offset = header_size
    if compression == 3 and header_size == 40:
        offset += 12  # 3 цветовые маски по 4 байта
    elif compression == 3 and header_size == 52:
        offset = 52
    if offset >= len(dib):
        return None

    stride = ((width * bpp + 31) // 32) * 4
    # Некоторые приложения (в т.ч. Lightshot / Snipping Tool) дают буфер ровно под строки,
    # а иногда в конце V5 есть лишние байты цветового профиля — проверяем >=
    if offset + stride * height > len(dib):
        return None

    rows: list[bytes] = []
    for y in range(height):
        src_y = y if top_down else (height - 1 - y)
        row_start = offset + src_y * stride
        row = dib[row_start : row_start + width * (bpp // 8)]
        out = bytearray(width * 3)
        if bpp == 32:
            out[0::3] = row[2::4]
            out[1::3] = row[1::4]
            out[2::3] = row[0::4]
        else:
            out[0::3] = row[2::3]
            out[1::3] = row[1::3]
            out[2::3] = row[0::3]
        rows.append(bytes(out))

    return _encode_rgb_png(width, height, rows, has_alpha=False)


def _read_clipboard_raw(fmt: int) -> bytes | None:
    """Безопасное чтение блока памяти буфера обмена на 64-битной Windows (с правильными argtypes/restype)."""
    user32 = ctypes.windll.user32
    kernel32 = ctypes.windll.kernel32
    user32.GetClipboardData.argtypes = [wintypes.UINT]
    user32.GetClipboardData.restype = wintypes.HANDLE
    kernel32.GlobalSize.argtypes = [wintypes.HGLOBAL]
    kernel32.GlobalSize.restype = ctypes.c_size_t
    kernel32.GlobalLock.argtypes = [wintypes.HGLOBAL]
    kernel32.GlobalLock.restype = ctypes.c_void_p
    kernel32.GlobalUnlock.argtypes = [wintypes.HGLOBAL]
    kernel32.GlobalUnlock.restype = wintypes.BOOL

    handle = user32.GetClipboardData(fmt)
    if not handle:
        return None
    size = kernel32.GlobalSize(handle)
    if not size or size > 40 * 1024 * 1024:
        return None
    ptr = kernel32.GlobalLock(handle)
    if not ptr:
        return None
    try:
        return ctypes.string_at(ptr, size)
    finally:
        kernel32.GlobalUnlock(handle)


def _read_clipboard_image_powershell() -> bytes | None:
    """Резервное чтение картинки из буфера обмена Windows через .NET (если формат нестандартный)."""
    tmp_path = os.path.join(tempfile.gettempdir(), f"fasyfio_clip_{os.getpid()}.png")
    try:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        ps_cmd = (
            "Add-Type -AssemblyName System.Windows.Forms,System.Drawing; "
            "$img = [System.Windows.Forms.Clipboard]::GetImage(); "
            f"if ($img -ne $null) {{ $img.Save('{tmp_path}', [System.Drawing.Imaging.ImageFormat]::Png); $img.Dispose() }}"
        )
        kwargs = {}
        if sys.platform == "win32":
            kwargs["creationflags"] = 0x08000000  # CREATE_NO_WINDOW
        subprocess.run(
            ["powershell", "-NoProfile", "-STA", "-Command", ps_cmd],
            timeout=6,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            **kwargs,
        )
        if os.path.isfile(tmp_path) and os.path.getsize(tmp_path) > 0:
            with open(tmp_path, "rb") as f:
                return f.read()
    except Exception:
        return None
    finally:
        try:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
        except Exception:
            pass
    return None


def read_clipboard_image_bytes() -> tuple[bytes, str, str] | None:
    """Читает изображение из буфера обмена Windows (Win+Shift+S / Lightshot / PrintScreen / Ctrl+C файла)."""
    if sys.platform != "win32":
        return None
    CF_DIB = 8
    CF_HDROP = 15
    CF_DIBV5 = 17
    user32 = ctypes.windll.user32
    shell32 = ctypes.windll.shell32
    user32.IsClipboardFormatAvailable.argtypes = [wintypes.UINT]
    user32.IsClipboardFormatAvailable.restype = wintypes.BOOL
    user32.OpenClipboard.argtypes = [wintypes.HWND]
    user32.OpenClipboard.restype = wintypes.BOOL
    user32.CloseClipboard.restype = wintypes.BOOL
    user32.RegisterClipboardFormatW.argtypes = [wintypes.LPCWSTR]
    user32.RegisterClipboardFormatW.restype = wintypes.UINT

    fmt_png = user32.RegisterClipboardFormatW("PNG")
    ts = time.strftime("%H%M%S")

    if user32.OpenClipboard(None):
        try:
            # 1. Нативный PNG в буфере (некоторые браузеры и современные скриншотеры)
            if fmt_png and user32.IsClipboardFormatAvailable(fmt_png):
                raw_png = _read_clipboard_raw(fmt_png)
                if raw_png and raw_png[:8] == b"\x89PNG\r\n\x1a\n":
                    return raw_png, "image/png", f"screenshot_{ts}.png"

            # 2. CF_DIB (8) и CF_DIBV5 (17) — Win+Shift+S, Lightshot, PrintScreen
            for fmt in (CF_DIB, CF_DIBV5):
                if user32.IsClipboardFormatAvailable(fmt):
                    dib_bytes = _read_clipboard_raw(fmt)
                    if dib_bytes:
                        png_bytes = _dib_to_png_bytes(dib_bytes)
                        if png_bytes:
                            return png_bytes, "image/png", f"screenshot_{ts}.png"

            # 3. Скопированный файл изображения (Ctrl+C по картинке в Проводнике)
            if user32.IsClipboardFormatAvailable(CF_HDROP):
                user32.GetClipboardData.argtypes = [wintypes.UINT]
                user32.GetClipboardData.restype = wintypes.HANDLE
                shell32.DragQueryFileW.argtypes = [wintypes.HANDLE, wintypes.UINT, wintypes.LPWSTR, wintypes.UINT]
                shell32.DragQueryFileW.restype = wintypes.UINT
                hdrop = user32.GetClipboardData(CF_HDROP)
                if hdrop:
                    count = shell32.DragQueryFileW(hdrop, 0xFFFFFFFF, None, 0)
                    if count > 0:
                        buf = ctypes.create_unicode_buffer(1024)
                        shell32.DragQueryFileW(hdrop, 0, buf, 1024)
                        fpath = buf.value
                        if fpath and os.path.splitext(fpath)[1].lower() in SUPPORTED_IMAGE_EXTS and os.path.isfile(fpath):
                            with open(fpath, "rb") as f:
                                data = f.read()
                            ext = os.path.splitext(fpath)[1].lower()
                            mime_map = {
                                ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
                                ".webp": "image/webp", ".gif": "image/gif", ".bmp": "image/bmp",
                            }
                            return data, mime_map.get(ext, "image/png"), os.path.basename(fpath)
        finally:
            user32.CloseClipboard()

    # 4. Резерв через PowerShell/.NET (ловит редкие CF_BITMAP и нестандартные заголовки)
    ps_png = _read_clipboard_image_powershell()
    if ps_png and ps_png[:8] == b"\x89PNG\r\n\x1a\n":
        return ps_png, "image/png", f"screenshot_{ts}.png"
    return None


def load_ai_image_file(path: str) -> dict:
    """Загружает файл изображения и возвращает dict {name, mime, b64, size}."""
    if not os.path.isfile(path):
        raise RuntimeError(f"Файл не найден: {path}")
    size = os.path.getsize(path)
    if size <= 0:
        raise RuntimeError("Файл изображения пуст.")
    if size > MAX_AI_IMAGE_BYTES:
        raise RuntimeError("Изображение больше 10 МБ. Сожми или сделай скриншот области.")
    ext = os.path.splitext(path)[1].lower()
    if ext not in SUPPORTED_IMAGE_EXTS:
        raise RuntimeError(f"Неподдерживаемый формат: {ext}. Нужен PNG, JPG, WEBP, GIF или BMP.")
    with open(path, "rb") as f:
        raw = f.read()
    # BMP конвертируем в PNG для совместимости с Gemini / OpenAI
    if ext == ".bmp" and raw[:2] == b"BM" and len(raw) > 54:
        png = _dib_to_png_bytes(raw[14:])
        if png:
            raw = png
            mime = "image/png"
        else:
            mime = "image/bmp"
    else:
        mime_map = {
            ".png": "image/png",
            ".jpg": "image/jpeg",
            ".jpeg": "image/jpeg",
            ".webp": "image/webp",
            ".gif": "image/gif",
            ".bmp": "image/bmp",
        }
        mime = mime_map.get(ext) or mimetypes.guess_type(path)[0] or "image/png"
    return {
        "name": os.path.basename(path),
        "mime": mime,
        "b64": base64.b64encode(raw).decode("ascii"),
        "size": len(raw),
    }


def format_image_size(num_bytes: int) -> str:
    if num_bytes >= 1024 * 1024:
        return f"{num_bytes / (1024 * 1024):.1f} МБ"
    return f"{max(1, num_bytes // 1024)} КБ"


def ask_ai_api(prompt: str, history: list[dict], key_item: dict, image: dict | None = None, images: list[dict] | None = None) -> str:
    img_list = list(images) if images else ([image] if image else [])
    provider = key_item.get("provider", "gemini")
    api_key = (key_item.get("key") or "").strip()
    pmeta = FASTAI_PROVIDERS.get(provider, FASTAI_PROVIDERS["gemini"])
    model = (key_item.get("model") or pmeta["default_model"]).strip()

    if provider == "deepseek" and img_list and model in ("", "deepseek-chat", "deepseek-reasoner"):
        model = "deepseek-flash"

    if provider == "gemini":
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{urllib.parse.quote(model)}:generateContent?key={urllib.parse.quote(api_key)}"
        contents = [
            {"role": t["role"], "parts": [{"text": t["text"]}]}
            for t in history[-10:]
        ]
        user_parts = [{"text": prompt}]
        for im_item in img_list:
            user_parts.append({
                "inline_data": {
                    "mime_type": im_item["mime"],
                    "data": im_item["b64"],
                }
            })
        contents.append({"role": "user", "parts": user_parts})
        payload = {
            "system_instruction": {"parts": [{"text": FASTAI_SYSTEM_PROMPT}]},
            "contents": contents,
            "generationConfig": {"temperature": 0.6},
        }
        headers = {"Content-Type": "application/json"}
    else:
        url = pmeta["endpoint"]
        messages = [{"role": "system", "content": FASTAI_SYSTEM_PROMPT}]
        for t in history[-10:]:
            role = "assistant" if t["role"] == "model" else "user"
            messages.append({"role": role, "content": t["text"]})
        if img_list:
            content_parts = [{"type": "text", "text": prompt}]
            for im_item in img_list:
                data_url = f"data:{im_item['mime']};base64,{im_item['b64']}"
                content_parts.append({"type": "image_url", "image_url": {"url": data_url}})
            messages.append({"role": "user", "content": content_parts})
        else:
            messages.append({"role": "user", "content": prompt})
        payload = {
            "model": model,
            "messages": messages,
            "temperature": 0.6,
        }
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60 if img_list else 30) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            parsed = json.loads(raw)
    except urllib.error.HTTPError as e:
        err_body = ""
        try:
            err_body = e.read().decode("utf-8", errors="replace")
            err_json = json.loads(err_body)
            err_body = (err_json.get("error") or {}).get("message", err_body)
        except Exception:
            pass
        raise RuntimeError(f"HTTP {e.code}: {err_body[:180] or e.reason}")
    except Exception as e:
        raise RuntimeError(str(e))

    if provider == "gemini":
        candidates = parsed.get("candidates") or []
        if not candidates:
            raise RuntimeError("Пустой ответ от модели.")
        parts = ((candidates[0].get("content") or {}).get("parts")) or []
        answer = "\n".join(p.get("text", "") for p in parts if p.get("text")).strip()
    else:
        choices = parsed.get("choices") or []
        if not choices:
            raise RuntimeError("Пустой ответ от модели.")
        answer = ((choices[0].get("message") or {}).get("content") or "").strip()

    if not answer:
        raise RuntimeError("Модель вернула пустой текст.")
    return answer


APP_LAUNCH_ALIASES = {
    "дискорд": ["discord"],
    "discord": ["discord"],
    "телеграм": ["telegram"],
    "телеграмм": ["telegram"],
    "тг": ["telegram"],
    "telegram": ["telegram"],
    "блокнот": ["notepad"],
    "notepad": ["notepad"],
    "калькулятор": ["calc"],
    "calc": ["calc"],
    "проводник": ["explorer"],
    "explorer": ["explorer"],
    "паинт": ["mspaint"],
    "paint": ["mspaint"],
    "хром": ["chrome", "google chrome"],
    "chrome": ["chrome", "google chrome"],
    "яндекс": ["yandex"],
    "опера": ["opera"],
    "edge": ["msedge", "microsoft edge", "edge"],
    "microsoft edge": ["edge", "msedge", "microsoft edge"],
    "стим": ["steam"],
    "steam": ["steam"],
    "спотифай": ["spotify"],
    "spotify": ["spotify"],
    "код": ["visual studio code", "code"],
    "vscode": ["visual studio code", "code"],
    "vs code": ["visual studio code", "code"],
    "диспетчер задач": ["taskmgr"],
    "настройки": ["ms-settings:"],
    "параметры": ["ms-settings:"],
}

BUILTIN_WIN_CMDS = {
    "notepad": "notepad.exe",
    "calc": "calc.exe",
    "explorer": "explorer.exe",
    "mspaint": "mspaint.exe",
    "taskmgr": "taskmgr.exe",
    "cmd": "cmd.exe",
    "ms-settings:": "ms-settings:",
}


def launch_windows_app(raw_name: str) -> tuple[bool, str]:
    query = raw_name.strip().lower().strip('".«»')
    if not query:
        return False, "Не указано название программы."
    if sys.platform != "win32":
        return False, f"Запуск программ работает на Windows (запрос: {raw_name})."

    candidates = APP_LAUNCH_ALIASES.get(query, [query])

    # 1. Встроенные утилиты Windows
    for cand in candidates:
        if cand in BUILTIN_WIN_CMDS:
            try:
                target = BUILTIN_WIN_CMDS[cand]
                if target.endswith(":"):
                    os.startfile(target)
                else:
                    subprocess.Popen([target])
                return True, f"Запущено: {raw_name.strip()}"
            except Exception as e:
                return False, f"Не удалось запустить {raw_name.strip()}: {e}"

    # 2. Сначала ищем реальный ярлык программы (.lnk / .url): точное совпадение > без demo/uninstall > самое короткое имя
    search_dirs = [
        os.path.join(os.environ.get("APPDATA", ""), "Microsoft", "Windows", "Start Menu", "Programs"),
        os.path.join(os.environ.get("PROGRAMDATA", r"C:\ProgramData"), "Microsoft", "Windows", "Start Menu", "Programs"),
        os.path.join(os.environ.get("USERPROFILE", ""), "Desktop"),
    ]
    bad_words = ("деинсталлировать", "удалить", "uninstall", "unins", "remove", "setup", "installer")
    demo_words = ("demo", "trial", "test", "beta", "adventure")
    scored_matches: list[tuple[int, int, str, str]] = []
    for sdir in search_dirs:
        if not sdir or not os.path.isdir(sdir):
            continue
        for root_dir, _dirs, files in os.walk(sdir):
            for fname in files:
                low = fname.lower()
                if not (low.endswith(".lnk") or low.endswith(".url")):
                    continue
                stem = os.path.splitext(low)[0].strip()
                if not any(cand in stem for cand in candidates):
                    continue
                if any(bw in stem for bw in bad_words) and not any(bw in query for bw in bad_words):
                    continue
                is_demo = any(dw in stem for dw in demo_words) and not any(dw in query for dw in demo_words)
                if any(stem == cand for cand in candidates):
                    rank = 0
                elif not is_demo and any(stem.startswith(cand + " ") or stem.startswith(cand) for cand in candidates):
                    rank = 1
                elif not is_demo:
                    rank = 2
                else:
                    rank = 3
                scored_matches.append((rank, len(stem), os.path.join(root_dir, fname), os.path.splitext(fname)[0]))
    if scored_matches:
        scored_matches.sort(key=lambda item: (item[0], item[1]))
        best_path, best_name = scored_matches[0][2], scored_matches[0][3]
        try:
            os.startfile(best_path)
            return True, f"Запущено: {best_name}"
        except Exception as e:
            return False, f"Ошибка запуска {best_name}: {e}"

    # 2.5. Если ярлык программы не найден — проверяем папки (на рабочем столе / в ai_files / Загрузках / Документах)
    home = os.path.expanduser("~")
    folder_roots = [
        _desktop_dir(),
        AI_FILES_DIR,
        os.path.join(home, "Downloads"),
        os.path.join(home, "Documents"),
    ]
    for froot in folder_roots:
        if not os.path.isdir(froot):
            continue
        for entry in os.listdir(froot):
            full = os.path.join(froot, entry)
            if os.path.isdir(full) and any(cand == entry.lower() or cand in entry.lower() for cand in candidates):
                try:
                    os.startfile(full)
                    return True, f"Открыта папка: {entry}"
                except Exception as e:
                    return False, f"Ошибка открытия папки {entry}: {e}"

    # 3. Если это путь к существующему локальному файлу — открываем его, иначе не дёргаем браузер
    if "/" in candidates[0] or "\\" in candidates[0] or candidates[0].endswith((".txt", ".md", ".py", ".json")):
        return False, f"Не нашёл программу «{raw_name.strip()}»."
    try:
        os.startfile(candidates[0])
        return True, f"Запущено: {raw_name.strip()}"
    except Exception:
        return False, f"Не нашёл программу «{raw_name.strip()}» в меню «Пуск» или на рабочем столе."


ACTION_LOG: list[str] = []


def log_ai_action(entry: str):
    ts = time.strftime("%H:%M:%S")
    ACTION_LOG.append(f"[{ts}] {entry}")
    if len(ACTION_LOG) > 50:
        del ACTION_LOG[:-50]


def clean_ai_answer(text: str) -> str:
    """Лёгкий пост-фильтр от фамильярных обращений и лишнего упоминания брендов."""
    cleaned = text.strip()
    replacements = [
        (r"\b(малыш(ка)?|солнышко|кот[её]нок|детка|зайк[аи])\b", ""),
    ]
    for pat, repl in replacements:
        cleaned = re.sub(pat, repl, cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"^(здравствуйте|привет|добрый\s+(день|вечер|утро)|hello|hi)[!.,:\s]+", "", cleaned, flags=re.IGNORECASE)
    return re.sub(r"[ \t]{2,}", " ", cleaned).strip()


def save_ai_file(raw_payload: str, force_desktop: bool = False) -> tuple[bool, str]:
    if "|" not in raw_payload:
        # Поддержка короткой формы [CREATE_FILE: Super.txt] без разделителя
        candidate = raw_payload.strip()
        if len(candidate) <= 80 and ("." in candidate or "\n" not in candidate):
            fname_raw, body = candidate, ""
        else:
            fname_raw, body = f"note_{int(time.time())}.txt", candidate
    else:
        fname_raw, body = raw_payload.split("|", 1)
        fname_raw = fname_raw.strip()
        body = body.strip()

    to_desktop = force_desktop
    low_name = fname_raw.lower()
    for prefix in ("desktop/", "desktop\\", "рабочий стол/", "рабочий стол\\"):
        if low_name.startswith(prefix):
            to_desktop = True
            fname_raw = fname_raw[len(prefix):].strip()
            break

    fname = re.sub(r'[\\/:*?"<>|]+', "_", fname_raw) or f"note_{int(time.time())}.txt"
    if "." not in fname:
        fname += ".txt"

    if to_desktop:
        target_dir = os.path.join(os.path.expanduser("~"), "Desktop")
        label = f"Рабочий стол/{fname}"
    else:
        target_dir = AI_FILES_DIR
        label = f"ai_files/{fname}"

    try:
        os.makedirs(target_dir, exist_ok=True)
        full = os.path.join(target_dir, fname)
        with open(full, "w", encoding="utf-8") as f:
            f.write(body)
        log_ai_action(f"Создан файл: {label}")
        return True, f"Файл сохранён: {label}"
    except Exception as e:
        return False, f"Не удалось сохранить файл {fname}: {e}"


def search_duckduckgo(query: str, max_results: int = 4) -> tuple[bool, str]:
    q = query.strip()
    if not q:
        return False, "Пустой поисковый запрос."
    url = f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(q)}"
    req = urllib.request.Request(url, headers=HEADERS)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            page = resp.read().decode("utf-8", errors="replace")
    except Exception as e:
        return False, f"Ошибка поиска: {e}"
    matches = re.findall(
        r'<a[^>]+class="result__a"[^>]+href="([^"]+)"[^>]*>(.*?)</a>',
        page,
        flags=re.IGNORECASE | re.DOTALL,
    )
    if not matches:
        return False, f"По запросу «{q}» ничего не найдено."
    lines = [f"Поиск «{q}»:"]
    for href, title_html in matches[:max_results]:
        title = re.sub(r"<[^>]+>", "", html.unescape(title_html)).strip()
        real_url = html.unescape(href)
        m_uddg = re.search(r"uddg=([^&]+)", real_url)
        if m_uddg:
            real_url = urllib.parse.unquote(m_uddg.group(1))
        lines.append(f"• {title} — {real_url}")
    log_ai_action(f"Поиск: {q}")
    return True, "\n".join(lines)


def play_local_media(folder: str, raw_name: str, exts: tuple[str, ...]) -> tuple[bool, str]:
    if not os.path.isdir(folder):
        os.makedirs(folder, exist_ok=True)
        return False, f"Папка {os.path.basename(folder)}/ пока пуста."
    query = raw_name.strip().lower()
    for fname in sorted(os.listdir(folder)):
        if fname.lower().endswith(exts) and (not query or query in fname.lower()):
            full = os.path.join(folder, fname)
            try:
                if sys.platform == "win32":
                    os.startfile(full)
                log_ai_action(f"Воспроизведение: {fname}")
                return True, f"Открыто: {fname}"
            except Exception as e:
                return False, f"Ошибка запуска {fname}: {e}"
    return False, f"Файл «{raw_name.strip()}» не найден в {os.path.basename(folder)}/."


def get_system_stat(kind: str) -> str:
    if kind == "disk":
        drive = os.path.splitdrive(APP_DIR)[0] or "C:\\"
        try:
            u = shutil.disk_usage(drive + "\\")
            free_gb = u.free / (1024 ** 3)
            total_gb = u.total / (1024 ** 3)
            return f"Диск {drive}: свободно {free_gb:.1f} ГБ из {total_gb:.1f} ГБ."
        except Exception as e:
            return f"Диск: {e}"
    if kind == "ip":
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return f"Локальный IP: {ip}"
        except Exception as e:
            return f"IP: {e}"
    if kind == "ram" and sys.platform == "win32":
        class MEMORYSTATUSEX(ctypes.Structure):
            _fields_ = [
                ("dwLength", wintypes.DWORD),
                ("dwMemoryLoad", wintypes.DWORD),
                ("ullTotalPhys", ctypes.c_uint64),
                ("ullAvailPhys", ctypes.c_uint64),
                ("ullTotalPageFile", ctypes.c_uint64),
                ("ullAvailPageFile", ctypes.c_uint64),
                ("ullTotalVirtual", ctypes.c_uint64),
                ("ullAvailVirtual", ctypes.c_uint64),
                ("sullAvailExtendedVirtual", ctypes.c_uint64),
            ]
        st = MEMORYSTATUSEX()
        st.dwLength = ctypes.sizeof(MEMORYSTATUSEX)
        ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(st))
        total = st.ullTotalPhys / (1024 ** 3)
        avail = st.ullAvailPhys / (1024 ** 3)
        return f"ОЗУ: занято {st.dwMemoryLoad}% (свободно {avail:.1f} ГБ из {total:.1f} ГБ)."
    if kind == "battery" and sys.platform == "win32":
        class SYSTEM_POWER_STATUS(ctypes.Structure):
            _fields_ = [
                ("ACLineStatus", ctypes.c_byte),
                ("BatteryFlag", ctypes.c_byte),
                ("BatteryLifePercent", ctypes.c_byte),
                ("SystemStatusFlag", ctypes.c_byte),
                ("BatteryLifeTime", wintypes.DWORD),
                ("BatteryFullLifeTime", wintypes.DWORD),
            ]
        sp = SYSTEM_POWER_STATUS()
        ctypes.windll.kernel32.GetSystemPowerStatus(ctypes.byref(sp))
        pct = int(sp.BatteryLifePercent)
        if pct > 100:
            return "Батарея: не обнаружена (работает от сети)."
        state = "заряжается" if sp.ACLineStatus == 1 else "от батареи"
        return f"Батарея: {pct}% ({state})."
    return f"Параметр «{kind}» доступен на Windows."


def find_user_files(pattern: str, max_results: int = 8) -> str:
    pat = (pattern or "*").strip().lower()
    if not any(ch in pat for ch in "*?"):
        pat = f"*{pat}*"
    home = os.path.expanduser("~")
    roots = [os.path.join(home, d) for d in ("Desktop", "Downloads", "Documents")]
    found = []
    for root_dir in roots:
        if not os.path.isdir(root_dir):
            continue
        for cur, _dirs, files in os.walk(root_dir):
            for fname in files:
                if fnmatch.fnmatch(fname.lower(), pat):
                    found.append(os.path.join(cur, fname))
                    if len(found) >= max_results:
                        break
            if len(found) >= max_results:
                break
    if not found:
        return f"По маске «{pattern}» файлы не найдены (Рабочий стол, Загрузки, Документы)."
    log_ai_action(f"Поиск файлов: {pattern} ({len(found)})")
    return "Найденные файлы:\n" + "\n".join(f"• {p}" for p in found)


def minimize_all_windows() -> str:
    if sys.platform != "win32":
        return "Доступно на Windows."
    try:
        # Win + M — свернуть все окна
        send_key(0x5B, key_up=False)
        send_key(0x4D, key_up=False)
        time.sleep(0.03)
        send_key(0x4D, key_up=True)
        send_key(0x5B, key_up=True)
        log_ai_action("Свернуты все окна")
        return "Свернул все окна."
    except Exception as e:
        return f"Не удалось свернуть окна: {e}"


def _desktop_dir() -> str:
    return os.path.join(os.path.expanduser("~"), "Desktop")


def create_folder_action(raw_name: str, force_desktop: bool = True) -> tuple[bool, str]:
    name = raw_name.strip().strip('".«»')
    for prefix in ("desktop/", "desktop\\", "рабочий стол/", "рабочий стол\\"):
        if name.lower().startswith(prefix):
            name = name[len(prefix):].strip()
            force_desktop = True
            break
    if not name:
        return False, "Не указано название папки."
    if os.path.isabs(name):
        target = name
        label = name
    elif force_desktop:
        safe = re.sub(r'[<>:"|?*]+', "_", name).strip("/\\")
        target = os.path.join(_desktop_dir(), safe)
        label = f"Рабочий стол/{safe}"
    else:
        safe = re.sub(r'[<>:"|?*]+', "_", name).strip("/\\")
        target = os.path.join(AI_FILES_DIR, safe)
        label = f"ai_files/{safe}"
    try:
        os.makedirs(target, exist_ok=True)
        log_ai_action(f"Создана папка: {label}")
        return True, f"Папка создана: {label}"
    except Exception as e:
        return False, f"Не удалось создать папку {name}: {e}"


def move_file_action(raw_payload: str) -> tuple[bool, str]:
    if "|" not in raw_payload:
        return False, "Нужен формат: [MOVE_FILE: файл | папка]."
    fname_raw, dst_raw = raw_payload.split("|", 1)
    fname_q = fname_raw.strip().strip('".«»')
    dst_q = dst_raw.strip().strip('".«»')
    if not fname_q or not dst_q:
        return False, "Укажите имя файла и целевую папку."

    # Ищем исходный файл на рабочем столе, в ai_files, Загрузках и Документах
    home = os.path.expanduser("~")
    search_roots = [
        _desktop_dir(),
        AI_FILES_DIR,
        os.path.join(home, "Downloads"),
        os.path.join(home, "Documents"),
    ]
    src_path = None
    low_q = fname_q.lower()
    for root_dir in search_roots:
        if not os.path.isdir(root_dir):
            continue
        for entry in os.listdir(root_dir):
            full = os.path.join(root_dir, entry)
            if os.path.isfile(full) and (entry.lower() == low_q or low_q in entry.lower()):
                src_path = full
                break
        if src_path:
            break
    if not src_path:
        return False, f"Файл «{fname_q}» не найден на рабочем столе, в ai_files, Загрузках или Документах."

    # Определяем целевую папку
    for prefix in ("desktop/", "desktop\\", "рабочий стол/", "рабочий стол\\"):
        if dst_q.lower().startswith(prefix):
            dst_q = dst_q[len(prefix):].strip()
            break
    if os.path.isabs(dst_q):
        dst_dir = dst_q
        dst_label = dst_q
    else:
        safe_dst = re.sub(r'[<>:"|?*]+', "_", dst_q).strip("/\\")
        dst_dir = os.path.join(_desktop_dir(), safe_dst)
        dst_label = f"Рабочий стол/{safe_dst}"

    try:
        os.makedirs(dst_dir, exist_ok=True)
        base_name = os.path.basename(src_path)
        dst_file = os.path.join(dst_dir, base_name)
        shutil.move(src_path, dst_file)
        log_ai_action(f"Перемещён файл: {base_name} → {dst_label}")
        return True, f"Перемещено: {base_name} → {dst_label}"
    except Exception as e:
        return False, f"Не удалось переместить файл: {e}"


def find_open_windows_by_queries(queries: list[str]) -> list[tuple[int, str]]:
    if sys.platform != "win32" or not user32:
        return []
    expanded = []
    for q in queries:
        ql = q.strip().lower().strip('".«»')
        if not ql:
            continue
        aliases = APP_LAUNCH_ALIASES.get(ql, [ql])
        expanded.extend(a.lower() for a in aliases)
        if ql not in expanded:
            expanded.append(ql)
    if not expanded:
        return []

    found: list[tuple[int, str]] = []
    seen_hwnds: set[int] = set()
    EnumWindowsProc = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

    def _cb(hwnd, _lparam):
        if not user32.IsWindowVisible(hwnd):
            return True
        length = user32.GetWindowTextLengthW(hwnd)
        if length <= 0:
            return True
        buf = ctypes.create_unicode_buffer(length + 1)
        user32.GetWindowTextW(hwnd, buf, length + 1)
        title = buf.value.strip()
        if not title or APP_FULL_NAME.lower() in title.lower():
            return True
        low_title = title.replace("\u200b", "").replace("\ufeff", "").lower()
        if any(tok in low_title for tok in expanded):
            h_int = int(hwnd)
            if h_int not in seen_hwnds:
                seen_hwnds.add(h_int)
                found.append((h_int, title))
        return True

    user32.EnumWindows(EnumWindowsProc(_cb), 0)
    return found


def close_windows_with_confirm(parent_root, queries: list[str]) -> tuple[bool, str]:
    if sys.platform != "win32":
        return False, "Закрытие окон работает на Windows."
    matches = find_open_windows_by_queries(queries)
    if not matches:
        joined = ", ".join(q.strip() for q in queries if q.strip())
        return False, f"Открытые окна по запросу «{joined}» не найдены."

    preview = "\n".join(f"• {title[:70]}" for _h, title in matches[:10])
    if len(matches) > 10:
        preview += f"\n… и ещё {len(matches) - 10}"

    confirmed_holder = {"ok": False}
    done_evt = threading.Event()

    def _ask():
        confirmed_holder["ok"] = messagebox.askyesno(
            "Подтверждение закрытия",
            f"Закрыть найденные окна ({len(matches)})?\n\n{preview}",
            parent=parent_root,
        )
        done_evt.set()

    parent_root.after(0, _ask)
    done_evt.wait(timeout=60)

    if not confirmed_holder["ok"]:
        return False, "Закрытие отменено."

    closed = 0
    for hwnd, _title in matches:
        try:
            user32.PostMessageW(hwnd, WM_CLOSE, 0, 0)
            closed += 1
        except Exception:
            pass
    log_ai_action(f"Закрыто окон: {closed}")
    return True, f"Закрыто окон: {closed}"


def process_ai_open_tags(text: str, user_prompt: str = "", parent_root=None) -> tuple[str, list[str]]:
    cleaned = clean_ai_answer(text)
    notes = []

    for app_name in re.findall(r"\[OPEN_APP:\s*([^\]]+)\]", cleaned, flags=re.IGNORECASE)[:2]:
        ok, msg = launch_windows_app(app_name)
        log_ai_action(f"Запуск: {app_name.strip()} -> {'OK' if ok else 'FAIL'}")
        notes.append(msg)
    cleaned = re.sub(r"\[OPEN_APP:\s*([^\]]+)\]\s*", "", cleaned, flags=re.IGNORECASE)

    want_desktop = any(w in user_prompt.lower() for w in ("рабочий стол", "на рабочий стол", "desktop"))
    save_pat = r"\[(?:SAVE_FILE|CREATE_FILE):\s*([^\]]+)\]"
    for payload in re.findall(save_pat, cleaned, flags=re.IGNORECASE)[:2]:
        _ok, msg = save_ai_file(payload, force_desktop=want_desktop)
        notes.append(msg)
    cleaned = re.sub(save_pat + r"\s*", "", cleaned, flags=re.IGNORECASE)

    for q in re.findall(r"\[SEARCH:\s*([^\]]+)\]", cleaned, flags=re.IGNORECASE)[:1]:
        _ok, msg = search_duckduckgo(q)
        notes.append(msg)
    cleaned = re.sub(r"\[SEARCH:\s*([^\]]+)\]\s*", "", cleaned, flags=re.IGNORECASE)

    for mf in re.findall(r"\[PLAY_MUSIC:\s*([^\]]+)\]", cleaned, flags=re.IGNORECASE)[:1]:
        _ok, msg = play_local_media(MUSIC_DIR, mf, (".mp3", ".wav", ".flac", ".ogg", ".m4a"))
        notes.append(msg)
    cleaned = re.sub(r"\[PLAY_MUSIC:\s*([^\]]+)\]\s*", "", cleaned, flags=re.IGNORECASE)

    for vf in re.findall(r"\[PLAY_VIDEO:\s*([^\]]+)\]", cleaned, flags=re.IGNORECASE)[:1]:
        _ok, msg = play_local_media(VIDEO_DIR, vf, (".mp4", ".mkv", ".avi", ".mov", ".webm"))
        notes.append(msg)
    cleaned = re.sub(r"\[PLAY_VIDEO:\s*([^\]]+)\]\s*", "", cleaned, flags=re.IGNORECASE)

    for fname in re.findall(r"\[(?:CREATE_FOLDER|MKDIR):\s*([^\]]+)\]", cleaned, flags=re.IGNORECASE)[:3]:
        _ok, msg = create_folder_action(fname, force_desktop=True)
        notes.append(msg)
    cleaned = re.sub(r"\[(?:CREATE_FOLDER|MKDIR):\s*([^\]]+)\]\s*", "", cleaned, flags=re.IGNORECASE)

    for payload in re.findall(r"\[MOVE_FILE:\s*([^\]]+)\]", cleaned, flags=re.IGNORECASE)[:5]:
        _ok, msg = move_file_action(payload)
        notes.append(msg)
    cleaned = re.sub(r"\[MOVE_FILE:\s*([^\]]+)\]\s*", "", cleaned, flags=re.IGNORECASE)

    close_queries: list[str] = []
    for raw_c in re.findall(r"\[CLOSE_APP:\s*([^\]]+)\]", cleaned, flags=re.IGNORECASE):
        for part in re.split(r"[,;]", raw_c):
            p = part.strip()
            if p:
                close_queries.append(p)
    cleaned = re.sub(r"\[CLOSE_APP:\s*([^\]]+)\]\s*", "", cleaned, flags=re.IGNORECASE)
    if close_queries and parent_root is not None:
        _ok, msg = close_windows_with_confirm(parent_root, close_queries)
        notes.append(msg)

    for raw_u in re.findall(r"\[OPEN_URL:\s*([^\]]+)\]", cleaned, flags=re.IGNORECASE)[:2]:
        u = resolve_url_or_search(raw_u.strip(), "Google")
        _ok, msg = open_in_mini_browser(u, mini_window=True)
        log_ai_action(f"Открыта ссылка: {u}")
        notes.append(msg)
    cleaned = re.sub(r"\[OPEN_URL:\s*([^\]]+)\]\s*", "", cleaned, flags=re.IGNORECASE)

    for s_arg in re.findall(r"\[SILENCE:\s*([^\]]+)\]", cleaned, flags=re.IGNORECASE)[:2]:
        _ok, msg = silence_notifications_action(s_arg, app_ref=getattr(parent_root, "_fasyfio_app", None))
        notes.append(msg)
    cleaned = re.sub(r"\[SILENCE:\s*([^\]]+)\]\s*", "", cleaned, flags=re.IGNORECASE)

    for tg_raw in re.findall(r"\[SEND_TG:\s*([^\]]+)\]", cleaned, flags=re.IGNORECASE)[:1]:
        parts = [p.strip() for p in tg_raw.split("|", 2)]
        if len(parts) == 3:
            _ok, msg = send_tg_local_with_confirm(parent_root, parts[0], parts[1], parts[2])
        elif len(parts) == 2:
            _ok, msg = send_tg_local_with_confirm(parent_root, "1", parts[0], parts[1])
        else:
            msg = "Формат отправки: [SEND_TG: 1|2 | получатель | текст]"
        notes.append(msg)
    cleaned = re.sub(r"\[SEND_TG:\s*([^\]]+)\]\s*", "", cleaned, flags=re.IGNORECASE)

    for exp_fmt in re.findall(r"\[EXPORT_CHAT:\s*([^\]]+)\]", cleaned, flags=re.IGNORECASE)[:1]:
        app_ref = getattr(parent_root, "_fasyfio_app", None)
        if app_ref and "fastai" in app_ref.modules:
            fmt = "md" if "md" in exp_fmt.lower() else "txt"
            _ok, msg = app_ref.modules["fastai"].export_active_chat(fmt=fmt)
            notes.append(msg)
    cleaned = re.sub(r"\[EXPORT_CHAT:\s*([^\]]+)\]\s*", "", cleaned, flags=re.IGNORECASE)

    return cleaned.strip(), notes


FASTAI_LOCAL_SETUP_TEXT = (
    "Режим «Локальный (Ollama)» — работает бесплатно и офлайн, без ключей API.\n\n"
    "Для ноутбука с 8 ГБ ОЗУ и Intel i3 лучше всего подходит лёгкая модель qwen2.5:1.5b (~1 ГБ).\n\n"
    "Как запустить один раз:\n"
    "1. Скачай и установи Ollama с сайта ollama.com\n"
    "2. Открой командную строку (Win + R → cmd → Enter)\n"
    "3. Вставь команду и дождись загрузки:\n"
    "   ollama run qwen2.5:1.5b\n\n"
    "После этого просто пиши запросы сюда (или смени модель: /model qwen2.5:0.5b)."
)


def ask_ollama_api(prompt: str, history: list[dict], model: str, base_url: str = "http://127.0.0.1:11434", image: dict | None = None, images: list[dict] | None = None) -> str:
    img_list = list(images) if images else ([image] if image else [])
    clean_model = (model or "qwen2.5:1.5b").strip()
    url = base_url.rstrip("/") + "/api/chat"
    messages = [{"role": "system", "content": FASTAI_SYSTEM_PROMPT}]
    for t in history[-10:]:
        role = "assistant" if t["role"] == "model" else "user"
        messages.append({"role": role, "content": t["text"]})
    user_msg: dict = {"role": "user", "content": prompt}
    if img_list:
        user_msg["images"] = [im["b64"] for im in img_list]
    messages.append(user_msg)

    payload = {
        "model": clean_model,
        "messages": messages,
        "stream": False,
        "options": {"num_predict": 260 if img_list else 200},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=75 if img_list else 30) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            parsed = json.loads(raw)
    except urllib.error.URLError as e:
        raise RuntimeError(
            "Локальный ИИ (Ollama) не запущен. Установи ollama.com и выполни: "
            f"ollama run {clean_model} ({e.reason})"
        )
    except Exception as e:
        raise RuntimeError(f"Ollama: {e}")

    msg = (parsed.get("message") or {}).get("content", "").strip()
    if not msg:
        if parsed.get("error"):
            raise RuntimeError(f"Ollama: {parsed['error']}")
        raise RuntimeError("Локальная модель вернула пустой ответ.")
    return msg


class FastAIModule(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self._busy = False
        self._req_id = 0
        ai_cfg = self.app.config.get("fastai", {})
        self._histories: dict[str, list[dict]] = {"api": [], "local": []}
        self._last_replies: dict[str, str] = {"api": "", "local": ""}
        self._last_user_prompts: dict[str, str] = {"api": "", "local": ""}
        self._pending_images: list[dict] = []
        self._thumb_refs: list = []
        self._ctx_menus: list[tk.Menu] = []
        # Загружаем до 5 чатов отдельно для Облака и Локального (с миграцией старой истории)
        raw_chats = ai_cfg.get("chats", {}) if isinstance(ai_cfg.get("chats"), dict) else {}
        self._chats: dict[str, list[dict]] = {}
        for m, legacy_key in (("api", "chat_log_api"), ("local", "chat_log_local")):
            mlist = raw_chats.get(m)
            if isinstance(mlist, list) and mlist:
                cleaned = []
                for idx, ch in enumerate(mlist[:MAX_AI_CHATS]):
                    if isinstance(ch, dict):
                        cleaned.append({
                            "name": str(ch.get("name") or f"Чат {idx + 1}").strip() or f"Чат {idx + 1}",
                            "log": list(ch.get("log") or []),
                        })
                self._chats[m] = cleaned or [{"name": "Чат 1", "log": []}]
            else:
                self._chats[m] = [{"name": "Чат 1", "log": list(ai_cfg.get(legacy_key, []))}]
        raw_idx = ai_cfg.get("active_chat_idx", {}) if isinstance(ai_cfg.get("active_chat_idx"), dict) else {}
        self._active_chat_idx: dict[str, int] = {
            "api": max(0, min(len(self._chats["api"]) - 1, int(raw_idx.get("api", 0) or 0))),
            "local": max(0, min(len(self._chats["local"]) - 1, int(raw_idx.get("local", 0) or 0))),
        }
        self._build_ui()
        self.apply_theme(self.app.theme)
        self._restore_or_greet()

    def _build_ui(self):
        # Сначала нижнее поле ввода (чтобы никогда не пропадало)
        self.in_wrap = tk.Frame(self, padx=1, pady=1)
        self.in_wrap.pack(side="bottom", fill="x", padx=10, pady=(0, 8))

        self.input_box = tk.Text(
            self.in_wrap,
            height=3,
            relief="flat",
            font=("Segoe UI", 9),
            wrap="word",
            padx=9,
            pady=5,
            undo=True,
        )
        self.input_box.pack(fill="x")
        self._bind_shortcuts(self.input_box, is_input=True)
        self.input_box.bind("<KeyRelease>", self._on_input_key_release)
        self.input_box.bind("<Up>", self._on_input_up_arrow)
        self.input_box.bind("<Configure>", lambda _e: self._auto_resize_input())

        self.in_tools = tk.Frame(self.in_wrap, padx=6, pady=3)
        self.in_tools.pack(fill="x")

        self.img_file_btn = tk.Button(
            self.in_tools,
            text="📎 Фото",
            command=self._pick_image_file,
            relief="flat",
            padx=7,
            pady=1,
            font=("Segoe UI", 8),
            cursor="hand2",
        )
        self.img_file_btn.pack(side="left", padx=(0, 4))

        self.img_clip_btn = tk.Button(
            self.in_tools,
            text="📋 Скрин",
            command=self._paste_image_from_clipboard,
            relief="flat",
            padx=7,
            pady=1,
            font=("Segoe UI", 8),
            cursor="hand2",
        )
        self.img_clip_btn.pack(side="left")

        self.copy_reply_btn = tk.Button(
            self.in_tools,
            text="Копировать",
            command=self._copy_last_reply,
            relief="flat",
            padx=7,
            pady=1,
            font=("Segoe UI", 8),
            cursor="hand2",
        )
        self.copy_reply_btn.pack(side="left", padx=(4, 0))

        self.img_chip_lbl = tk.Label(self.in_tools, text="", font=("Segoe UI", 7), anchor="w")
        self.img_chip_clear = tk.Button(
            self.in_tools,
            text="✕",
            command=self._clear_pending_image,
            relief="flat",
            padx=4,
            pady=0,
            font=("Segoe UI", 7, "bold"),
            cursor="hand2",
        )

        self.send_hint_lbl = tk.Label(self.in_tools, text="↑ повтор · Ctrl+V скрин", font=("Segoe UI", 7), anchor="e")
        self.send_hint_lbl.pack(side="right")

        # Полоса миниатюр (до 5 скриншотов / фото одновременно)
        self.img_strip = tk.Frame(self.in_wrap, padx=6, pady=3)

        # Строка подсказок слэш-команд (появляется, только когда ввод начинается с "/")
        self.hint_bar = tk.Frame(self, padx=10, pady=2)

        # Компактная панель активации (показывается, ТОЛЬКО пока нет ни одного ключа)
        self.setup_bar = tk.Frame(self, padx=10, pady=6)

        self.setup_lang_row = tk.Frame(self.setup_bar)
        self.setup_lang_row.pack(fill="x", pady=(0, 5))
        self.setup_lang_lbl = tk.Label(
            self.setup_lang_row,
            text="Available languages:",
            font=("Segoe UI", 8, "bold"),
        )
        self.setup_lang_lbl.pack(side="left", padx=(0, 6))
        self.setup_btn_ru = tk.Button(
            self.setup_lang_row, text="Russian",
            command=lambda: self.app.set_lang("ru"),
            relief="flat", padx=8, pady=1, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.setup_btn_ru.pack(side="left", padx=(0, 4))
        self.setup_btn_en = tk.Button(
            self.setup_lang_row, text="English",
            command=lambda: self.app.set_lang("en"),
            relief="flat", padx=8, pady=1, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.setup_btn_en.pack(side="left")

        self.setup_open_btn = tk.Button(
            self.setup_bar,
            text="1. Открыть сайт для ключа (Gemini)",
            command=self._open_key_page,
            relief="flat",
            padx=8,
            pady=3,
            font=("Segoe UI", 8, "bold"),
            cursor="hand2",
        )
        self.setup_open_btn.pack(fill="x", pady=(0, 5))

        self.setup_entry_row = tk.Frame(self.setup_bar)
        self.setup_entry_row.pack(fill="x")
        self.setup_key_var = tk.StringVar()
        self.setup_key_entry = tk.Entry(
            self.setup_entry_row,
            textvariable=self.setup_key_var,
            relief="flat",
            highlightthickness=1,
            font=("Segoe UI", 8),
        )
        self.setup_key_entry.pack(side="left", fill="x", expand=True, ipady=3)
        self.setup_key_entry.bind("<Return>", lambda _e: self._activate_from_bar())
        self._bind_entry_paste(self.setup_key_entry)

        self.setup_act_btn = tk.Button(
            self.setup_entry_row,
            text="Активировать",
            command=self._activate_from_bar,
            relief="flat",
            padx=10,
            pady=2,
            font=("Segoe UI", 8, "bold"),
            cursor="hand2",
        )
        self.setup_act_btn.pack(side="right", padx=(6, 0))

        # Компактный переключатель режима: Облако (API) | Локальный (Ollama)
        self.mode_bar = tk.Frame(self, padx=10, pady=4)
        self.mode_bar.pack(side="top", fill="x")

        self.mode_api_btn = tk.Button(
            self.mode_bar, text="Облако (API)",
            command=lambda: self.set_mode("api"),
            relief="flat", padx=8, pady=1, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.mode_api_btn.pack(side="left", padx=(0, 4))

        self.mode_local_btn = tk.Button(
            self.mode_bar, text="Локальный (Ollama)",
            command=lambda: self.set_mode("local"),
            relief="flat", padx=8, pady=1, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.mode_local_btn.pack(side="left")

        self.ai_clear_btn = tk.Button(
            self.mode_bar, text="Очистить", command=self._clear_chat,
            relief="flat", padx=6, pady=1, font=("Segoe UI", 7), cursor="hand2",
        )
        self.ai_clear_btn.pack(side="right", padx=(4, 0))

        self.ai_stop_btn = tk.Button(
            self.mode_bar, text="Стоп", command=self._stop_request,
            relief="flat", padx=6, pady=1, font=("Segoe UI", 7, "bold"), cursor="hand2",
        )

        self.mode_info_lbl = tk.Label(self.mode_bar, text="", font=("Segoe UI", 7), anchor="e")
        self.mode_info_lbl.pack(side="right")

        # Компактная панель чатов (до 5 чатов отдельно для Облака и Локального)
        self.chat_bar = tk.Frame(self, padx=10, pady=2)
        self.chat_bar.pack(side="top", fill="x")

        self.chat_var = tk.StringVar()
        self.chat_combo = ttk.Combobox(
            self.chat_bar, textvariable=self.chat_var, state="readonly", width=18, font=("Segoe UI", 8)
        )
        self.chat_combo.pack(side="left", padx=(0, 4))
        self.chat_combo.bind("<<ComboboxSelected>>", self._on_chat_selected)

        self.chat_new_btn = tk.Button(
            self.chat_bar, text="+", command=self._new_chat,
            relief="flat", padx=6, pady=0, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.chat_new_btn.pack(side="left", padx=(0, 3))

        self.chat_rename_btn = tk.Button(
            self.chat_bar, text="✎", command=self._rename_chat,
            relief="flat", padx=5, pady=0, font=("Segoe UI", 8), cursor="hand2",
        )
        self.chat_rename_btn.pack(side="left", padx=(0, 3))

        self.chat_export_btn = tk.Button(
            self.chat_bar, text="Экспорт", command=self._export_chat_dialog,
            relief="flat", padx=6, pady=0, font=("Segoe UI", 7), cursor="hand2",
        )
        self.chat_export_btn.pack(side="right")

        self.chat_count_lbl = tk.Label(self.chat_bar, text="", font=("Segoe UI", 7), anchor="w")
        self.chat_count_lbl.pack(side="left", padx=(4, 0))

        # Окно ответов занимает всё оставшееся место сверху
        self.out_wrap = tk.Frame(self, padx=1, pady=1)
        self.out_wrap.pack(side="top", fill="both", expand=True, padx=10, pady=(2, 6))

        self.output_box = tk.Text(
            self.out_wrap,
            relief="flat",
            font=("Segoe UI", 9),
            wrap="word",
            padx=9,
            pady=7,
            state="disabled",
            cursor="xterm",
        )
        self.output_box.pack(fill="both", expand=True)
        self._bind_shortcuts(self.output_box, is_input=False)

        self.refresh_setup_bar()

    def _restore_or_greet(self, mode: str | None = None):
        mode = mode or self.get_mode()
        self.output_box.config(state="normal")
        self.output_box.delete("1.0", "end")
        self.output_box.config(state="disabled")

        self._histories[mode] = []
        self._last_replies[mode] = ""
        self._refresh_chat_bar(mode)
        log = self._active_chat(mode)["log"]

        if log:
            for item in log[-MAX_CHAT_LOG:]:
                tag = item.get("tag", "ai")
                txt = item.get("text", "")
                if txt:
                    self._append(txt, tag, save_log=False)
                    if tag == "ai":
                        self._last_replies[mode] = txt
                        self._histories[mode].append({"role": "model", "text": txt})
                    elif tag == "user":
                        clean_u = txt[2:].strip() if txt.startswith("> ") else txt
                        self._last_user_prompts[mode] = clean_u
                        if not txt.startswith("> /"):
                            self._histories[mode].append({"role": "user", "text": clean_u})
            self._histories[mode] = self._histories[mode][-8:]
            return

        if mode == "local":
            lmodel = self.app.config.get("fastai", {}).get("local_model", "qwen2.5:1.5b")
            self._append(
                f"Локальный чат ({lmodel}). Работает офлайн, без ключей API.\n"
                f"Если Ollama ещё не установлена: ollama.com → команда: ollama run {lmodel}",
                "sys",
                save_log=False,
            )
        else:
            active_key = get_active_ai_key(self.app.config)
            if active_key:
                pmeta = FASTAI_PROVIDERS.get(active_key.get("provider", "gemini"), FASTAI_PROVIDERS["gemini"])
                self._append(f"Облачный чат ({pmeta['short']}). Напиши запрос или /help.", "sys", save_log=False)
            else:
                self._append(FASTAI_SETUP_TEXT, "sys", save_log=False)

    def _on_input_key_release(self, _event=None):
        self._auto_resize_input()
        self.refresh_mode_bar()
        self._update_slash_hints()

    def _update_slash_hints(self):
        for child in self.hint_bar.winfo_children():
            child.destroy()
        raw = self.input_box.get("1.0", "end-1c")
        if not raw.startswith("/") or "\n" in raw:
            self.hint_bar.pack_forget()
            return
        if raw.lower().startswith("/silence "):
            sub_q = raw[9:].strip().lower()
            candidates = [("all", "все"), ("off", "вкл")]
            seen_names = {"all", "off"}
            for a in list_notification_apps():
                nm = a["name"]
                if nm.lower() not in seen_names:
                    candidates.append((nm, "тихо" if a.get("enabled", True) else "уже тихо"))
                    seen_names.add(nm.lower())
            if "discord" not in seen_names:
                candidates.insert(2, ("Discord", "app"))
            if "telegram" not in seen_names:
                candidates.insert(3, ("Telegram", "app"))
            matches = [(f"/silence {name}", desc) for name, desc in candidates if not sub_q or sub_q in name.lower()]
            if not matches:
                self.hint_bar.pack_forget()
                return
            t = self.app.theme
            self.hint_bar.configure(bg=t["bg"])
            for cmd, desc in matches[:6]:
                btn = tk.Button(
                    self.hint_bar,
                    text=f"{cmd.replace('/silence ', '')} ({desc})",
                    command=lambda c=cmd: self._insert_slash_cmd(c),
                    bg=t["surface"], fg=t["accent"],
                    activebackground=t["accent_soft"], activeforeground=t["fg"],
                    relief="flat", padx=6, pady=1, font=("Segoe UI", 7, "bold"),
                    cursor="hand2", highlightthickness=1, highlightbackground=t["border"],
                )
                btn.pack(side="left", padx=(0, 3))
            self.hint_bar.pack(after=self.in_wrap, side="bottom", fill="x", pady=(0, 3))
            return
        if " " in raw.lstrip():
            self.hint_bar.pack_forget()
            return
        prefix = raw.strip().lower()
        matches = [item for item in FASTAI_SLASH_HINTS if item[0].startswith(prefix)]
        if not matches:
            self.hint_bar.pack_forget()
            return
        t = self.app.theme
        self.hint_bar.configure(bg=t["bg"])
        for cmd, desc in matches[:6]:
            btn = tk.Button(
                self.hint_bar,
                text=f"{cmd.strip()} · {desc}",
                command=lambda c=cmd: self._insert_slash_cmd(c),
                bg=t["surface"],
                fg=t["accent"],
                activebackground=t["accent_soft"],
                activeforeground=t["fg"],
                relief="flat",
                padx=6,
                pady=1,
                font=("Segoe UI", 7, "bold"),
                cursor="hand2",
                highlightthickness=1,
                highlightbackground=t["border"],
            )
            btn.pack(side="left", padx=(0, 3))
        self.hint_bar.pack(after=self.in_wrap, side="bottom", fill="x", pady=(0, 3))

    def _insert_slash_cmd(self, cmd: str):
        self.input_box.delete("1.0", "end")
        self.input_box.insert("1.0", cmd)
        self.input_box.focus_set()
        self._update_slash_hints()
        if not cmd.endswith(" "):
            self.submit_prompt()

    def _bind_entry_paste(self, entry: tk.Entry):
        def _paste(_e=None):
            try:
                clip = self.app.root.clipboard_get().strip()
            except tk.TclError:
                return "break"
            if clip:
                entry.delete(0, "end")
                entry.insert(0, clip)
            return "break"

        def _on_key(event):
            if (event.state & 0x4) and event.keycode == 86:
                return _paste()
            if (event.state & 0x4) and event.keycode == 65:
                entry.selection_range(0, "end")
                return "break"
            return None

        entry.bind("<KeyPress>", _on_key)
        t = self.app.theme
        menu = tk.Menu(entry, tearoff=0, bg=t["surface"], fg=t["fg"])
        menu.add_command(label="Вставить ключ", command=_paste)
        self._ctx_menus.append(menu)
        entry.bind("<Button-3>", lambda e: menu.tk_popup(e.x_root, e.y_root))

    def _open_key_page(self):
        webbrowser.open(FASTAI_API_URL)
        self._append(
            "Открыл Google AI Studio в браузере.\n"
            "Войди в Google-аккаунт → «Create API key» → скопируй ключ → вставь в поле выше и нажми «Активировать».",
            "sys",
            save_log=False,
        )

    def _activate_from_bar(self):
        key = self.setup_key_var.get().strip()
        if not key:
            self._append("Поле пустое — сначала вставь скопированный ключ.", "err", save_log=False)
            return
        self.setup_key_var.set("")
        self.add_or_activate_key(key)
        self.refresh_setup_bar()
        self._clear_chat()
        self._append(FASTAI_WELCOME_CAPABILITIES, "ai", save_log=True, mode="api")

    def add_or_activate_key(self, raw_key: str, provider: str | None = None, label: str = "") -> dict:
        key = raw_key.strip()
        prov = provider if provider in FASTAI_PROVIDERS else detect_provider_by_key(key)
        pmeta = FASTAI_PROVIDERS[prov]
        ai = self.app.config.setdefault("fastai", {})
        keys = ai.setdefault("keys", [])

        # Если такой же ключ уже есть — просто переключаемся на него
        for item in keys:
            if item.get("key") == key:
                ai["active_key_id"] = item["id"]
                save_config(self.app.config)
                if "settings" in self.app.modules:
                    self.app.modules["settings"].refresh_ai_keys()
                return item

        new_item = {
            "id": f"k_{int(time.time() * 1000)}",
            "provider": prov,
            "label": label.strip() or pmeta["short"],
            "key": key,
            "model": pmeta["default_model"],
        }
        keys.append(new_item)
        ai["active_key_id"] = new_item["id"]
        save_config(self.app.config)
        if "settings" in self.app.modules:
            self.app.modules["settings"].refresh_ai_keys()
        return new_item

    def get_mode(self) -> str:
        m = self.app.config.get("fastai", {}).get("mode", "api")
        return "local" if m == "local" else "api"

    def set_mode(self, mode: str):
        mode = "local" if mode == "local" else "api"
        prev = self.get_mode()
        self.app.config.setdefault("fastai", {})["mode"] = mode
        save_config(self.app.config)
        self.refresh_mode_bar()
        self.refresh_setup_bar()
        if mode != prev:
            self._restore_or_greet(mode)

    def refresh_mode_bar(self):
        t = self.app.theme
        mode = self.get_mode()
        self.mode_bar.configure(bg=t["bg"])
        self.mode_api_btn.configure(
            bg=t["accent"] if mode == "api" else t["surface"],
            fg=t["btn_fg"] if mode == "api" else t["muted"],
            activebackground=t["accent_hover"],
            highlightthickness=1,
            highlightbackground=t["accent"] if mode == "api" else t["border"],
        )
        self.mode_local_btn.configure(
            bg=t["accent"] if mode == "local" else t["surface"],
            fg=t["btn_fg"] if mode == "local" else t["muted"],
            activebackground=t["accent_hover"],
            highlightthickness=1,
            highlightbackground=t["accent"] if mode == "local" else t["border"],
        )
        if mode == "local":
            lmodel = self.app.config.get("fastai", {}).get("local_model", "qwen2.5:1.5b")
            info = lmodel
        else:
            active = get_active_ai_key(self.app.config)
            if active:
                info = FASTAI_PROVIDERS.get(active.get("provider", "gemini"), FASTAI_PROVIDERS["gemini"])["short"]
            else:
                info = "нет ключа"
        self.mode_info_lbl.configure(bg=t["bg"], fg=t["muted"], text=info)
        self.ai_clear_btn.configure(
            bg=t["surface"], fg=t["muted"], activebackground=t["border"],
            highlightthickness=1, highlightbackground=t["border"],
        )
        self.ai_stop_btn.configure(
            bg=t["danger"], fg="#FFFFFF", activebackground=t["off_bg"],
        )

    def refresh_setup_bar(self):
        if self.get_mode() == "local":
            self.setup_bar.pack_forget()
            return
        has_key = get_active_ai_key(self.app.config) is not None
        if has_key:
            self.setup_bar.pack_forget()
        else:
            self.setup_bar.pack(after=self.in_wrap, side="bottom", fill="x", pady=(0, 6))

    def _bind_shortcuts(self, widget: tk.Text, is_input: bool):
        def _copy(_e=None):
            try:
                sel = widget.get("sel.first", "sel.last")
            except tk.TclError:
                sel = widget.get("1.0", "end-1c").strip()
            if sel:
                self.app.root.clipboard_clear()
                self.app.root.clipboard_append(sel)
            return "break"

        def _paste(_e=None):
            if not is_input:
                return "break"
            if self._try_attach_clipboard_image(silent=True):
                return "break"
            try:
                clip = self.app.root.clipboard_get()
            except tk.TclError:
                return "break"
            if clip:
                try:
                    widget.delete("sel.first", "sel.last")
                except tk.TclError:
                    pass
                widget.insert("insert", clip)
                self._auto_resize_input()
                self._update_slash_hints()
            return "break"

        def _cut(_e=None):
            if not is_input:
                return "break"
            _copy()
            try:
                widget.delete("sel.first", "sel.last")
                self._auto_resize_input()
                self._update_slash_hints()
            except tk.TclError:
                pass
            return "break"

        def _select_all(_e=None):
            widget.tag_add("sel", "1.0", "end-1c")
            widget.mark_set("insert", "end-1c")
            return "break"

        def _on_key(event):
            ctrl = bool(event.state & 0x4)
            shift = bool(event.state & 0x1)
            if is_input and not ctrl and not shift and (event.keysym in ("Return", "KP_Enter") or event.keycode == 13):
                self.submit_prompt()
                return "break"
            if not ctrl:
                return None
            if event.keycode == 67:
                return _copy()
            if event.keycode == 86 and is_input:
                return _paste()
            if event.keycode == 88 and is_input:
                return _cut()
            if event.keycode == 65:
                return _select_all()
            if event.keycode == 90 and is_input:
                try:
                    widget.edit_undo()
                except tk.TclError:
                    pass
                return "break"
            return None

        widget.bind("<KeyPress>", _on_key)
        t = self.app.theme
        menu = tk.Menu(widget, tearoff=0, bg=t["surface"], fg=t["fg"])
        if is_input:
            menu.add_command(label="Вырезать", command=_cut)
            menu.add_command(label="Вставить", command=_paste)
        menu.add_command(label="Копировать", command=_copy)
        menu.add_command(label="Выделить всё", command=_select_all)
        self._ctx_menus.append(menu)
        widget.bind("<Button-3>", lambda e: menu.tk_popup(e.x_root, e.y_root))

    def focus_input(self):
        self.input_box.focus_set()

    def _auto_resize_input(self):
        try:
            disp_lines = self.input_box.count("1.0", "end-1c", "displaylines")
            n_lines = int(disp_lines[0]) if disp_lines else 1
        except Exception:
            n_lines = self.input_box.get("1.0", "end-1c").count("\n") + 1
        target_h = max(3, min(8, n_lines + 1 if n_lines >= 3 else 3))
        if int(self.input_box.cget("height")) != target_h:
            self.input_box.configure(height=target_h)

    def handle_mousewheel(self, event) -> bool:
        if not event.delta:
            return False
        step = -1 if event.delta > 0 else 1
        try:
            hovered = self.winfo_containing(event.x_root, event.y_root)
        except Exception:
            hovered = event.widget

        if hovered is self.input_box or _is_descendant(hovered, self.in_wrap):
            top_f, bot_f = self.input_box.yview()
            if (bot_f - top_f) < 0.999:
                self.input_box.yview_scroll(step * 2, "units")
            return True

        top_f, bot_f = self.output_box.yview()
        if (bot_f - top_f) < 0.999:
            self.output_box.yview_scroll(step * 2, "units")
            return True
        return False

    def _active_chat(self, mode: str | None = None) -> dict:
        m = mode or self.get_mode()
        chats = self._chats.setdefault(m, [{"name": "Чат 1", "log": []}])
        idx = self._active_chat_idx.get(m, 0)
        if idx < 0 or idx >= len(chats):
            idx = 0
            self._active_chat_idx[m] = 0
        return chats[idx]

    def _save_chats_config(self):
        ai_cfg = self.app.config.setdefault("fastai", {})
        ai_cfg["chats"] = self._chats
        ai_cfg["active_chat_idx"] = self._active_chat_idx
        ai_cfg["chat_log_api"] = self._active_chat("api")["log"][-MAX_CHAT_LOG:]
        ai_cfg["chat_log_local"] = self._active_chat("local")["log"][-MAX_CHAT_LOG:]
        save_config(self.app.config)

    def _refresh_chat_bar(self, mode: str | None = None):
        if not hasattr(self, "chat_combo"):
            return
        m = mode or self.get_mode()
        chats = self._chats.get(m, [{"name": "Чат 1", "log": []}])
        names = [c["name"] for c in chats]
        self.chat_combo["values"] = names
        idx = max(0, min(len(chats) - 1, self._active_chat_idx.get(m, 0)))
        self._active_chat_idx[m] = idx
        self.chat_var.set(names[idx])
        self.chat_count_lbl.config(text=f"{len(chats)}/{MAX_AI_CHATS}")
        self.chat_new_btn.config(state="normal" if len(chats) < MAX_AI_CHATS else "disabled")

    def _on_chat_selected(self, _event=None):
        m = self.get_mode()
        idx = self.chat_combo.current()
        if 0 <= idx < len(self._chats[m]):
            self._active_chat_idx[m] = idx
            self._save_chats_config()
            self._restore_or_greet(m)

    def _new_chat(self):
        m = self.get_mode()
        if len(self._chats[m]) >= MAX_AI_CHATS:
            self._append_system(f"Максимум {MAX_AI_CHATS} чатов. Очистите любой чат, чтобы использовать его заново.")
            return
        new_num = len(self._chats[m]) + 1
        self._chats[m].append({"name": f"Чат {new_num}", "log": []})
        self._active_chat_idx[m] = len(self._chats[m]) - 1
        self._save_chats_config()
        self._restore_or_greet(m)

    def _rename_chat(self):
        from tkinter import simpledialog
        m = self.get_mode()
        ch = self._active_chat(m)
        new_name = simpledialog.askstring(
            "Переименовать чат",
            "Новое название чата:",
            initialvalue=ch["name"],
            parent=self.app.root,
        )
        if not new_name or not new_name.strip():
            return
        ch["name"] = new_name.strip()[:28]
        self._save_chats_config()
        self._refresh_chat_bar(m)

    def export_chat_by_index(self, chat_idx: int, fmt: str = "md", filepath: str | None = None) -> tuple[bool, str]:
        m = self.get_mode()
        chats = self._chats.get(m, [])
        if not (0 <= chat_idx < len(chats)):
            return False, "Указанный чат не найден."
        ch = chats[chat_idx]
        log = ch.get("log", [])
        if not log:
            return False, f"Чат «{ch['name']}» пуст — сохранять нечего."
        fmt = "md" if str(fmt).lower().startswith("m") else "txt"
        safe_name = re.sub(r'[\\/:*?"<>|]+', "_", ch["name"]).strip() or "chat"
        ts = time.strftime("%Y%m%d_%H%M%S")
        if not filepath:
            desktop = os.path.join(os.path.expanduser("~"), "Desktop")
            os.makedirs(desktop, exist_ok=True)
            filepath = os.path.join(desktop, f"FastAI_{safe_name}_{ts}.{fmt}")
        lines = [f"# FastAI — {ch['name']} ({m.upper()})\n" if fmt == "md" else f"FastAI — {ch['name']} ({m.upper()})\n"]
        for item in log:
            tag = item.get("tag", "ai")
            txt = item.get("text", "")
            if tag == "user":
                lines.append(f"**Вы:** {txt}" if fmt == "md" else f"Вы: {txt}")
            else:
                lines.append(f"**FastAI:** {txt}" if fmt == "md" else f"FastAI: {txt}")
            lines.append("")
        Path(filepath).write_text("\n".join(lines), encoding="utf-8")
        log_ai_action(f"Экспорт чата {chat_idx + 1}: {os.path.basename(filepath)}")
        return True, f"Чат «{ch['name']}» сохранён: {filepath}"

    def export_active_chat(self, fmt: str = "md", filepath: str | None = None) -> tuple[bool, str]:
        return self.export_chat_by_index(self._active_chat_idx.get(self.get_mode(), 0), fmt=fmt, filepath=filepath)

    def _unused_export_active_chat(self, fmt: str = "md", filepath: str | None = None) -> tuple[bool, str]:
        m = self.get_mode()
        ch = self._active_chat(m)
        log = ch.get("log", [])
        if not log:
            return False, "Чат пуст — сохранять нечего."
        fmt = "md" if str(fmt).lower().startswith("m") else "txt"
        safe_name = re.sub(r'[\\/:*?"<>|]+', "_", ch["name"]).strip() or "chat"
        ts = time.strftime("%Y%m%d_%H%M%S")
        if not filepath:
            desktop = os.path.join(os.path.expanduser("~"), "Desktop")
            os.makedirs(desktop, exist_ok=True)
            filepath = os.path.join(desktop, f"FastAI_{safe_name}_{ts}.{fmt}")
        lines = []
        if fmt == "md":
            lines.append(f"# FastAI — {ch['name']} ({m.upper()})\n")
        else:
            lines.append(f"FastAI — {ch['name']} ({m.upper()})\n")
        for item in log:
            tag = item.get("tag", "ai")
            txt = item.get("text", "")
            if tag == "user":
                lines.append(f"**Вы:** {txt}" if fmt == "md" else f"Вы: {txt}")
            else:
                lines.append(f"**FastAI:** {txt}" if fmt == "md" else f"FastAI: {txt}")
            lines.append("")
        Path(filepath).write_text("\n".join(lines), encoding="utf-8")
        log_ai_action(f"Экспорт чата: {os.path.basename(filepath)}")
        return True, f"Чат сохранён: {filepath}"

    def _export_chat_dialog(self):
        ch = self._active_chat()
        safe_name = re.sub(r'[\\/:*?"<>|]+', "_", ch["name"]).strip() or "chat"
        path = filedialog.asksaveasfilename(
            parent=self.app.root,
            title="Экспорт чата FastAI",
            initialfile=f"FastAI_{safe_name}.md",
            defaultextension=".md",
            filetypes=[("Markdown", "*.md"), ("Текст", "*.txt"), ("Все файлы", "*.*")],
        )
        if not path:
            return
        fmt = "md" if path.lower().endswith(".md") else "txt"
        _ok, msg = self.export_active_chat(fmt=fmt, filepath=path)
        self._append_system(msg)

    def _copy_last_reply(self):
        rep = self._last_replies.get(self.get_mode(), "").strip()
        if not rep:
            self._append_system("Пока нет ответа для копирования.")
            return
        try:
            self.app.root.clipboard_clear()
            self.app.root.clipboard_append(rep)
            self.app.root.update_idletasks()
            self.copy_reply_btn.config(text="✓ Скопировано")
            self.after(1400, lambda: self.copy_reply_btn.config(text="Копировать"))
        except Exception as e:
            self._append(f"Не удалось скопировать: {e}", "err", save_log=False)

    def _on_input_up_arrow(self, _event=None):
        try:
            cur = self.input_box.get("1.0", "end-1c").strip()
            cursor_line = self.input_box.index("insert").split(".")[0]
            if not cur or cursor_line == "1":
                prev = self._last_user_prompts.get(self.get_mode(), "")
                if prev:
                    self.input_box.delete("1.0", "end")
                    self.input_box.insert("1.0", prev)
                    self.input_box.mark_set("insert", "end")
                    self._auto_resize_input()
                    return "break"
        except Exception:
            pass
        return None

    def _make_thumb_widget(self, parent, img_item: dict):
        try:
            raw_b = base64.b64decode(img_item["b64"])
            try:
                from PIL import Image, ImageTk  # type: ignore[import-not-found]
                import io
                im = Image.open(io.BytesIO(raw_b))
                im.thumbnail((42, 42))
                photo = ImageTk.PhotoImage(im)
                self._thumb_refs.append(photo)
                return tk.Label(parent, image=photo, bg=self.app.theme["surface"])
            except Exception:
                if img_item.get("mime") in ("image/png", "image/gif"):
                    photo = tk.PhotoImage(data=img_item["b64"])
                    w, h = photo.width(), photo.height()
                    factor = max(1, max(w, h) // 42)
                    if factor > 1:
                        photo = photo.subsample(factor, factor)
                    self._thumb_refs.append(photo)
                    return tk.Label(parent, image=photo, bg=self.app.theme["surface"])
        except Exception:
            pass
        return tk.Label(parent, text="🖼", font=("Segoe UI", 14), bg=self.app.theme["surface"], fg=self.app.theme["fg"])

    def _update_image_chip(self):
        for w in self.img_strip.winfo_children():
            w.destroy()
        self._thumb_refs.clear()
        if self._pending_images:
            self.img_strip.pack(before=self.input_box, fill="x")
            t = self.app.theme
            for idx, im_item in enumerate(self._pending_images):
                tile = tk.Frame(self.img_strip, bg=t["surface"], bd=1, relief="solid", padx=2, pady=2)
                tile.pack(side="left", padx=(0, 5))
                thumb = self._make_thumb_widget(tile, im_item)
                thumb.pack(side="left")
                rm = tk.Button(
                    tile, text="✕", relief="flat", bg=t["surface"], fg=t["danger"],
                    font=("Segoe UI", 7, "bold"), padx=2, pady=0, cursor="hand2",
                    command=lambda i=idx: self._remove_pending_image(i),
                )
                rm.pack(side="left", anchor="n")
            self.img_chip_lbl.configure(text=f" {len(self._pending_images)}/{MAX_AI_IMAGES}")
            self.img_chip_lbl.pack(side="left", padx=(4, 2))
            self.img_chip_clear.pack(side="left")
            self.send_hint_lbl.pack_forget()
        else:
            self.img_strip.pack_forget()
            self.img_chip_lbl.pack_forget()
            self.img_chip_clear.pack_forget()
            self.send_hint_lbl.pack(side="right")

    def _remove_pending_image(self, idx: int):
        if 0 <= idx < len(self._pending_images):
            self._pending_images.pop(idx)
            self._update_image_chip()

    def _clear_pending_image(self):
        self._pending_images.clear()
        self._update_image_chip()

    def _pick_image_file(self):
        if len(self._pending_images) >= MAX_AI_IMAGES:
            self._append_system(f"Можно прикрепить не больше {MAX_AI_IMAGES} изображений за раз.")
            return
        paths = filedialog.askopenfilenames(
            parent=self.app.root,
            title="Выбрать скриншоты или фото (до 5 шт.)",
            filetypes=[
                ("Изображения", "*.png *.jpg *.jpeg *.webp *.gif *.bmp"),
                ("Все файлы", "*.*"),
            ],
        )
        if not paths:
            return
        for p in paths:
            if len(self._pending_images) >= MAX_AI_IMAGES:
                break
            try:
                item = load_ai_image_file(p)
                raw_b = base64.b64decode(item["b64"])
                comp_b, comp_mime = compress_ai_image_bytes(raw_b, item["mime"])
                item["mime"] = comp_mime
                item["b64"] = base64.b64encode(comp_b).decode("ascii")
                item["size"] = len(comp_b)
                self._pending_images.append(item)
            except Exception as e:
                self._append(f"Не удалось прикрепить фото: {e}", "err", save_log=False)
        self._update_image_chip()
        self.input_box.focus_set()

    def _try_attach_clipboard_image(self, silent: bool = False) -> bool:
        if len(self._pending_images) >= MAX_AI_IMAGES:
            if not silent:
                self._append_system(f"Уже прикреплено максимум ({MAX_AI_IMAGES}) изображений.")
            return True
        try:
            res = read_clipboard_image_bytes()
        except Exception as e:
            if not silent:
                self._append(f"Ошибка буфера обмена: {e}", "err", save_log=False)
            return False
        if not res:
            if not silent:
                self._append_system("В буфере обмена нет картинки. Сделай скриншот через Win+Shift+S или нажми «📎 Фото».")
            return False
        png_bytes, mime, name = res
        png_bytes, mime = compress_ai_image_bytes(png_bytes, mime)
        if len(png_bytes) > MAX_AI_IMAGE_BYTES:
            self._append("Скриншот больше 10 МБ. Выдели меньшую область.", "err", save_log=False)
            return True
        self._pending_images.append({
            "name": name,
            "mime": mime,
            "b64": base64.b64encode(png_bytes).decode("ascii"),
            "size": len(png_bytes),
        })
        self._update_image_chip()
        self.input_box.focus_set()
        return True

    def _paste_image_from_clipboard(self):
        self._try_attach_clipboard_image(silent=False)

    def apply_lang(self, lang: str):
        self.mode_api_btn.config(text=ui_t("ai_cloud", lang))
        self.mode_local_btn.config(text=ui_t("ai_local", lang))
        self.ai_clear_btn.config(text=ui_t("ai_clear", lang))
        self.ai_stop_btn.config(text=ui_t("ai_stop", lang))
        self.img_file_btn.config(text=ui_t("ai_photo", lang))
        self.img_clip_btn.config(text=ui_t("ai_shot", lang))
        self.send_hint_lbl.config(text=ui_t("ai_hint_paste", lang))
        self.setup_open_btn.config(text=ui_t("ai_setup_open", lang))
        self.setup_act_btn.config(text=ui_t("ai_setup_act", lang))
        t = self.app.theme
        is_ru = lang == "ru"
        self.setup_btn_ru.configure(bg=t["accent"] if is_ru else t["surface"], fg=t["btn_fg"] if is_ru else t["fg"])
        self.setup_btn_en.configure(bg=t["accent"] if not is_ru else t["surface"], fg=t["btn_fg"] if not is_ru else t["fg"])

    def apply_theme(self, t: dict):
        self.configure(bg=t["bg"])
        self.out_wrap.configure(bg=t["border"])
        self.in_wrap.configure(bg=t["border"])
        self.hint_bar.configure(bg=t["bg"])
        self.output_box.configure(bg=t["surface_alt"], fg=t["fg"])
        self.input_box.configure(bg=t["surface"], fg=t["fg"], insertbackground=t["fg"])
        self.in_tools.configure(bg=t["surface_alt"])
        if hasattr(self, "img_strip"):
            self.img_strip.configure(bg=t["surface_alt"])
        if hasattr(self, "chat_bar"):
            self.chat_bar.configure(bg=t["bg"])
            self.chat_count_lbl.configure(bg=t["bg"], fg=t["muted"])
            for cb in (self.chat_new_btn, self.chat_rename_btn, self.chat_export_btn):
                cb.configure(bg=t["surface"], fg=t["fg"], activebackground=t["accent_soft"], highlightthickness=1, highlightbackground=t["border"])
        if hasattr(self, "copy_reply_btn"):
            self.copy_reply_btn.configure(bg=t["surface"], fg=t["fg"], activebackground=t["accent_soft"], highlightthickness=1, highlightbackground=t["border"])
        for btn in (self.img_file_btn, self.img_clip_btn):
            btn.configure(
                bg=t["surface"], fg=t["fg"],
                activebackground=t["accent_soft"], activeforeground=t["fg"],
                highlightthickness=1, highlightbackground=t["border"],
            )
        self.img_chip_lbl.configure(bg=t["surface_alt"], fg=t["result_fg"])
        self.img_chip_clear.configure(
            bg=t["surface_alt"], fg=t["danger"],
            activebackground=t["danger"], activeforeground="#FFFFFF",
        )
        self.send_hint_lbl.configure(bg=t["surface_alt"], fg=t["muted"])
        self.setup_bar.configure(bg=t["bg"])
        self.setup_lang_row.configure(bg=t["bg"])
        self.setup_lang_lbl.configure(bg=t["bg"], fg=t["muted"])
        is_ru = getattr(self.app, "lang", "ru") == "ru"
        self.setup_btn_ru.configure(
            bg=t["accent"] if is_ru else t["surface"],
            fg=t["btn_fg"] if is_ru else t["fg"],
            activebackground=t["accent_hover"],
        )
        self.setup_btn_en.configure(
            bg=t["accent"] if not is_ru else t["surface"],
            fg=t["btn_fg"] if not is_ru else t["fg"],
            activebackground=t["accent_hover"],
        )
        self.setup_entry_row.configure(bg=t["bg"])
        self.setup_open_btn.configure(
            bg=t["accent_soft"], fg=t["result_fg"],
            activebackground=t["border"], activeforeground=t["fg"],
            highlightthickness=1, highlightbackground=t["accent"],
        )
        self.setup_key_entry.configure(
            bg=t["surface"], fg=t["fg"], insertbackground=t["fg"],
            highlightbackground=t["border"], highlightcolor=t["accent"],
        )
        self.setup_act_btn.configure(
            bg=t["accent"], fg=t["btn_fg"], activebackground=t["accent_hover"],
        )
        self.output_box.tag_configure("user", foreground=t["muted"], font=("Segoe UI", 9, "bold"))
        self.output_box.tag_configure("ai", foreground=t["fg"], font=("Segoe UI", 9))
        self.output_box.tag_configure("sys", foreground=t["result_fg"], font=("Segoe UI", 8))
        self.output_box.tag_configure("err", foreground=t["danger"], font=("Segoe UI", 8))
        for m in self._ctx_menus:
            m.configure(bg=t["surface"], fg=t["fg"])
        self.refresh_mode_bar()
        self._update_slash_hints()

    def _save_chat_log(self, mode: str):
        ch = self._active_chat(mode)
        ch["log"] = ch["log"][-MAX_CHAT_LOG:]
        self._save_chats_config()

    def _append(self, text: str, tag: str, save_log: bool = True, mode: str | None = None):
        target_mode = mode or self.get_mode()
        if target_mode == self.get_mode():
            self.output_box.config(state="normal")
            if self.output_box.index("end-1c") != "1.0":
                self.output_box.insert("end", "\n\n")
            self.output_box.insert("end", text, tag)
            self.output_box.see("end")
            self.output_box.config(state="disabled")
        if save_log and tag in ("user", "ai"):
            self._active_chat(target_mode)["log"].append({"tag": tag, "text": text})
            self._save_chat_log(target_mode)

    def _append_system(self, text: str):
        self._append(text, "sys", save_log=False)

    def _clear_chat(self):
        mode = self.get_mode()
        self._histories[mode] = []
        self._active_chat(mode)["log"] = []
        self._last_replies[mode] = ""
        self._last_user_prompts[mode] = ""
        self._save_chat_log(mode)
        self._restore_or_greet(mode)

    def _stop_request(self):
        self._req_id += 1
        self._busy = False
        self.ai_stop_btn.pack_forget()
        self._replace_last_thinking("Остановлено.", "sys", save_log=False)

    def submit_prompt(self):
        raw = self.input_box.get("1.0", "end-1c").strip()
        attached_imgs = list(self._pending_images)
        attached_img = attached_imgs[0] if attached_imgs else None
        if not raw and not attached_img:
            return
        self.input_box.delete("1.0", "end")
        self._auto_resize_input()
        self.hint_bar.pack_forget()

        if raw.lower().startswith("/img "):
            img_path = raw[5:].strip().strip('"')
            try:
                if len(self._pending_images) >= MAX_AI_IMAGES:
                    self._append_system(f"Уже прикреплено максимум ({MAX_AI_IMAGES}) изображений.")
                    return
                img_item = load_ai_image_file(img_path)
                raw_b = base64.b64decode(img_item["b64"])
                comp_b, comp_mime = compress_ai_image_bytes(raw_b, img_item["mime"])
                img_item["mime"] = comp_mime
                img_item["b64"] = base64.b64encode(comp_b).decode("ascii")
                img_item["size"] = len(comp_b)
                self._pending_images.append(img_item)
                self._update_image_chip()
                self._append_system(f"Фото прикреплено ({len(self._pending_images)}/{MAX_AI_IMAGES}): {img_item['name']}. Напиши вопрос и нажми Enter.")
            except Exception as e:
                self._append(f"Не удалось загрузить фото: {e}", "err", save_log=False)
            return

        low = raw.lower()

        if low in ("/help", "help"):
            self._append(f"> {raw}", "user", save_log=False)
            self._append_system(FASTAI_HELP_TEXT)
            return

        if low == "/clear":
            self._clear_chat()
            return

        if low.startswith("/mode"):
            arg = raw[5:].strip().lower()
            self._append(f"> {raw}", "user", save_log=False)
            if arg in ("local", "ollama", "локальный", "локал"):
                self.set_mode("local")
            elif arg in ("api", "cloud", "облако"):
                self.set_mode("api")
            else:
                self._append_system("Используй: /mode api или /mode local")
            return

        if low.startswith("/model "):
            mname = raw[7:].strip()
            self._append(f"> {raw}", "user", save_log=False)
            if not mname:
                self._append_system("Укажи модель, например: /model qwen2.5:1.5b")
                return
            self.app.config.setdefault("fastai", {})["local_model"] = mname
            save_config(self.app.config)
            self.refresh_mode_bar()
            if "settings" in self.app.modules:
                self.app.modules["settings"].local_model_var.set(mname)
            self._append_system(f"Локальная модель изменена на {mname}. Не забудь скачать: ollama run {mname}")
            return

        if low == "/pass" or low.startswith("/pass "):
            arg = raw[5:].strip()
            try:
                length = max(6, min(64, int(arg) if arg else 16))
            except ValueError:
                length = 16
            alphabet = string.ascii_letters + string.digits + "!@#$%&*_-+"
            pwd = "".join(secrets.choice(alphabet) for _ in range(length))
            self.app.root.clipboard_clear()
            self.app.root.clipboard_append(pwd)
            self._append(f"> {raw}", "user", save_log=False)
            self._append_system(f"Пароль ({length} симв.): {pwd}\nСкопирован в буфер обмена.")
            return

        if low in ("/ram", "/disk", "/battery", "/ip"):
            self._append(f"> {raw}", "user", save_log=False)
            self._append_system(get_system_stat(low[1:]))
            return

        if low == "/silence" or low.startswith("/silence "):
            spec = raw[8:].strip() or "all"
            self._append(f"> {raw}", "user", save_log=False)
            _ok, msg = silence_notifications_action(spec, app_ref=self.app)
            self._append_system(msg)
            return

        if low == "/tgsetup":
            self._append(f"> {raw}", "user", save_log=False)
            _ok, msg = open_fastchat_local_setup()
            self._append_system(msg)
            return

        if low == "/export" or low.startswith("/export "):
            self._append(f"> {raw}", "user", save_log=False)
            args = raw[7:].strip().split()
            m = self.get_mode()
            target_idx = self._active_chat_idx.get(m, 0)
            fmt = "md"
            for tok in args:
                tl = tok.lower()
                if tl.isdigit():
                    num = int(tl)
                    if 1 <= num <= len(self._chats[m]):
                        target_idx = num - 1
                    else:
                        self._append_system(f"Чат №{num} не найден. Сейчас доступно чатов: {len(self._chats[m])} (от 1 до {MAX_AI_CHATS}).")
                        return
                elif tl in ("txt", "md", ".txt", ".md"):
                    fmt = "txt" if "txt" in tl else "md"
            _ok, msg = self.export_chat_by_index(target_idx, fmt=fmt)
            self._append_system(msg)
            return

        if low == "/send" or low.startswith("/send "):
            self._append(f"> {raw}", "user", save_log=False)
            body = raw[5:].strip()
            if "|" not in body:
                self._append_system("Пример: /send 1 @username | Привет! или /send 2 Учёба | Буду через 10 мин")
                return
            left, msg_text = [p.strip() for p in body.split("|", 1)]
            acc_key = "1"
            target = left
            tokens = left.split(None, 1)
            if len(tokens) == 2 and tokens[0] in ("1", "2"):
                acc_key, target = tokens[0], tokens[1].strip()
            _ok, msg = send_tg_local_with_confirm(self.root, acc_key, target, msg_text)
            self._append_system(msg)
            return

        if low == "/minall":
            self._append(f"> {raw}", "user", save_log=False)
            self._append_system(minimize_all_windows())
            return

        if low == "/log":
            self._append(f"> {raw}", "user", save_log=False)
            self._append_system("\n".join(ACTION_LOG[-15:]) if ACTION_LOG else "Лог действий пока пуст.")
            return

        if low.startswith("/find "):
            pat = raw[6:].strip()
            self._append(f"> {raw}", "user", save_log=False)
            self._append_system(find_user_files(pat))
            return

        if low.startswith("/timer ") or low.startswith("/remind "):
            self._append(f"> {raw}", "user", save_log=False)
            is_rem = low.startswith("/remind ")
            rest = raw.split(None, 1)[1].strip() if len(raw.split(None, 1)) > 1 else ""
            parts = rest.split(None, 1)
            if not parts:
                self._append_system("Пример: /timer 60 или /remind 15 текст")
                return
            num_tok = parts[0].lower()
            try:
                if num_tok.endswith("m"):
                    secs = max(1, int(float(num_tok[:-1]) * 60))
                elif num_tok.endswith("s"):
                    secs = max(1, int(float(num_tok[:-1])))
                else:
                    val = float(num_tok)
                    secs = max(1, int(val * 60 if is_rem else val))
            except ValueError:
                self._append_system("Неверное время. Пример: /timer 60 или /remind 15m чай")
                return
            note_txt = parts[1].strip() if len(parts) > 1 else ("Напоминание!" if is_rem else "Таймер завершён!")
            def _fire(msg=note_txt):
                self.app.root.after(0, lambda: messagebox.showinfo("FastAI", msg, parent=self.app.root))
            threading.Timer(secs, _fire).start()
            log_ai_action(f"Таймер на {secs} сек: {note_txt}")
            self._append_system(f"Запущено на {secs} сек: {note_txt}")
            return

        if low == "/copy":
            last_rep = self._last_replies.get(self.get_mode(), "")
            if last_rep:
                self.app.root.clipboard_clear()
                self.app.root.clipboard_append(last_rep)
                self._append_system("Последний ответ скопирован в буфер обмена.")
            else:
                self._append_system("Пока нечего копировать — сначала задай вопрос.")
            return

        if low in ("/getkey", "/setup"):
            self._append(f"> {raw}", "user", save_log=False)
            if low == "/getkey":
                webbrowser.open(FASTAI_API_URL)
                self._append_system(
                    "Открыл Google AI Studio. Создай ключ и добавь командой: /key ТВОЙ_КЛЮЧ\n"
                    "Также поддерживаются Groq (gsk_...), OpenAI (sk-...), DeepSeek и OpenRouter (sk-or-...)."
                )
            else:
                self._append_system(FASTAI_SETUP_TEXT)
            return

        if low == "/keys":
            self._append(f"> {raw}", "user", save_log=False)
            ai = self.app.config.get("fastai", {})
            keys = ai.get("keys") or []
            active_id = ai.get("active_key_id", "")
            if not keys:
                self._append_system("Сохранённых ключей нет. Добавь через /key ТВОЙ_КЛЮЧ или в ⚙ Настройки.")
                return
            lines = ["Сохранённые ключи (переключить: /use НОМЕР):"]
            for i, k in enumerate(keys, 1):
                pmeta = FASTAI_PROVIDERS.get(k.get("provider", "gemini"), FASTAI_PROVIDERS["gemini"])
                mark = "  ← активен" if k.get("id") == active_id else ""
                lines.append(f"{i}. [{pmeta['short']}] {k.get('label', pmeta['short'])} ({mask_api_key(k.get('key', ''))}){mark}")
            self._append_system("\n".join(lines))
            return

        if low.startswith("/use "):
            self._append(f"> {raw}", "user", save_log=False)
            num_str = raw[5:].strip()
            ai = self.app.config.get("fastai", {})
            keys = ai.get("keys") or []
            if not num_str.isdigit() or not (1 <= int(num_str) <= len(keys)):
                self._append(f"Укажи номер от 1 до {len(keys)}. Список: /keys", "err", save_log=False)
                return
            chosen = keys[int(num_str) - 1]
            ai["active_key_id"] = chosen["id"]
            save_config(self.app.config)
            if "settings" in self.app.modules:
                self.app.modules["settings"].refresh_ai_keys()
            pmeta = FASTAI_PROVIDERS.get(chosen.get("provider", "gemini"), FASTAI_PROVIDERS["gemini"])
            self._append_system(f"Переключено на [{pmeta['short']}] {chosen.get('label', pmeta['short'])}.")
            return

        if low == "/key" or low.startswith("/key "):
            arg = raw[4:].strip()
            masked = f"/key {mask_api_key(arg)}" if arg and arg.lower() != "clear" else raw
            self._append(f"> {masked}", "user", save_log=False)
            if not arg:
                self._append_system(FASTAI_SETUP_TEXT)
                return
            if arg.lower() == "clear":
                ai = self.app.config.setdefault("fastai", {})
                keys = ai.get("keys") or []
                active_id = ai.get("active_key_id", "")
                ai["keys"] = [k for k in keys if k.get("id") != active_id]
                ai["active_key_id"] = ai["keys"][0]["id"] if ai["keys"] else ""
                ai["api_key"] = ""
                save_config(self.app.config)
                if "settings" in self.app.modules:
                    self.app.modules["settings"].refresh_ai_keys()
                self.refresh_setup_bar()
                self._append_system("Активный ключ удалён.")
                return
            saved = self.add_or_activate_key(arg)
            pmeta = FASTAI_PROVIDERS[saved["provider"]]
            self.refresh_setup_bar()
            self._append_system(f"Ключ добавлен и активирован: [{pmeta['short']}].")
            self._append(FASTAI_WELCOME_CAPABILITIES, "ai", save_log=True, mode="api")
            return

        if attached_img and not raw:
            prompt_to_send = "Опиши, что на изображении, и помоги разобраться с тем, что на нём показано."
            display_raw = f"[Фото: {attached_img['name']}]"
        elif attached_img:
            prompt_to_send = raw
            display_raw = f"[Фото: {attached_img['name']}] {raw}"
        else:
            prompt_to_send = raw
            display_raw = raw

        if raw.startswith("/"):
            parts = raw.split(None, 1)
            cmd = parts[0].lower()
            arg = parts[1].strip() if len(parts) > 1 else ""
            if cmd not in FASTAI_COMMANDS:
                self._append(f"> {raw}", "user", save_log=False)
                self._append(f"Неизвестная команда {cmd}. Напиши /help.", "err", save_log=False)
                return
            if not arg and not attached_img:
                self._append(f"> {raw}", "user", save_log=False)
                self._append(f"После {cmd} напиши текст.", "err", save_log=False)
                return
            prompt_to_send = FASTAI_COMMANDS[cmd] + arg

        mode = self.get_mode()
        active_key = get_active_ai_key(self.app.config) if mode == "api" else None
        self._last_user_prompts[mode] = raw
        self._append(f"> {display_raw}", "user", save_log=True)

        if attached_img:
            self._clear_pending_image()

        if mode == "api" and not active_key:
            self._append_system(
                "Сначала добавь ключ API в поле ниже, командой /key ТВОЙ_КЛЮЧ или переключись на «Локальный (Ollama)»."
            )
            return

        if mode == "local" and attached_img:
            lm_low = self.app.config.get("fastai", {}).get("local_model", "qwen2.5:1.5b").lower()
            if not any(tag in lm_low for tag in ("vl", "vision", "llava", "moondream", "minicpm", "gemma3")):
                self._append_system(
                    "Подсказка: текущая локальная модель может не видеть картинки. "
                    "Для анализа скриншотов лучше переключиться на «Облако (API)» (Gemini) "
                    "или установить vision-модель, например: ollama run moondream"
                )

        self._req_id += 1
        req_id = self._req_id
        self._busy = True
        self.ai_stop_btn.pack(side="right", padx=(4, 0))
        self._append("Анализирую фото..." if attached_img else ("Думаю..." if mode == "api" else "Думаю локально (до 30 сек)..."), "sys", save_log=False)
        req_mode = mode
        hist_snapshot = list(self._histories[req_mode])
        key_snapshot = dict(active_key) if active_key else None
        local_model = self.app.config.get("fastai", {}).get("local_model", "qwen2.5:1.5b")
        local_url = self.app.config.get("fastai", {}).get("local_url", "http://127.0.0.1:11434")

        def _worker():
            try:
                if req_mode == "local":
                    ans = ask_ollama_api(prompt_to_send, hist_snapshot, local_model, local_url, images=attached_imgs)
                else:
                    ans = ask_ai_api(prompt_to_send, hist_snapshot, key_snapshot, images=attached_imgs)
                if req_id != self._req_id:
                    return
                ans, action_notes = process_ai_open_tags(ans, user_prompt=prompt_to_send, parent_root=self.app.root)
                if action_notes:
                    note_txt = "\n".join(action_notes)
                    ans = f"{ans}\n{note_txt}".strip() if ans else note_txt
                prev_rep = self._last_replies.get(req_mode, "")
                if prev_rep and len(ans) > 20 and difflib.SequenceMatcher(None, prev_rep, ans).ratio() >= 0.80:
                    self._histories[req_mode] = []
                    log_ai_action("Автосброс контекста (зацикливание)")
                self._last_replies[req_mode] = ans
                self._histories[req_mode].append({"role": "user", "text": prompt_to_send})
                self._histories[req_mode].append({"role": "model", "text": ans})
                self._histories[req_mode] = self._histories[req_mode][-8:]
                self.after(0, lambda a=ans, rm=req_mode: self._replace_last_thinking(a, "ai", save_log=True, mode=rm))
            except Exception as e:
                if req_id != self._req_id:
                    return
                msg = f"Ошибка: {e}"
                self.after(0, lambda m=msg, rm=req_mode: self._replace_last_thinking(m, "err", save_log=False, mode=rm))
            finally:
                if req_id == self._req_id:
                    self._busy = False
                    self.after(0, self.ai_stop_btn.pack_forget)

        threading.Thread(target=_worker, daemon=True).start()

    def _replace_last_thinking(self, text: str, tag: str, save_log: bool = False, mode: str | None = None):
        target_mode = mode or self.get_mode()
        if target_mode == self.get_mode():
            self.output_box.config(state="normal")
            content = self.output_box.get("1.0", "end-1c")
            for marker in ("Анализирую фото...", "Думаю локально (до 30 сек)...", "Думаю..."):
                if content.endswith(marker):
                    idx = self.output_box.search(marker, "1.0", backwards=True)
                    if idx:
                        self.output_box.delete(idx, f"{idx}+{len(marker)}c")
                        self.output_box.insert(idx, text, tag)
                        self.output_box.see("end")
                        self.output_box.config(state="disabled")
                        if save_log and tag in ("user", "ai"):
                            self._active_chat(target_mode)["log"].append({"tag": tag, "text": text})
                            self._save_chat_log(target_mode)
                        return
            self.output_box.config(state="disabled")
        self._append(text, tag, save_log=save_log, mode=target_mode)


# ---------- Модуль 4: Настройки приложения (⚙) ----------

class SettingsModule(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self._build_ui()
        self.apply_theme(self.app.theme)

    def _build_ui(self):
        self.scroll_canvas = tk.Canvas(self, highlightthickness=0, bd=0)
        self.scroll_canvas.pack(fill="both", expand=True)
        self.inner = tk.Frame(self.scroll_canvas)
        self.canvas_win = self.scroll_canvas.create_window((0, 0), window=self.inner, anchor="nw")
        self.scroll_canvas.bind("<Configure>", lambda e: self.scroll_canvas.itemconfigure(self.canvas_win, width=e.width))
        self.inner.bind("<Configure>", lambda _e: self.scroll_canvas.configure(scrollregion=self.scroll_canvas.bbox("all")))

        self.card = tk.Frame(self.inner, padx=12, pady=10, highlightthickness=1)
        self.card.pack(fill="x", padx=10, pady=(10, 8))

        self.title_lbl = tk.Label(self.card, text="Настройки приложения", font=("Segoe UI", 10, "bold"), anchor="w")
        self.title_lbl.pack(fill="x", pady=(0, 6))

        self.theme_row = tk.Frame(self.card)
        self.theme_row.pack(fill="x", pady=(0, 8))
        self.theme_lbl = tk.Label(self.theme_row, text="Тема:", font=("Segoe UI", 9))
        self.theme_lbl.pack(side="left", padx=(0, 8))

        self.btn_light = tk.Button(
            self.theme_row, text="Светлая (FsF)", command=lambda: self.app.set_theme("light"),
            relief="flat", padx=10, pady=3, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.btn_light.pack(side="left", padx=(0, 5))

        self.btn_dark = tk.Button(
            self.theme_row, text="Тёмная (FsF)", command=lambda: self.app.set_theme("dark"),
            relief="flat", padx=10, pady=3, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.btn_dark.pack(side="left")

        self.lang_row = tk.Frame(self.card)
        self.lang_row.pack(fill="x", pady=(0, 8))
        self.lang_lbl = tk.Label(self.lang_row, text="Язык:", font=("Segoe UI", 9))
        self.lang_lbl.pack(side="left", padx=(0, 8))

        self.btn_lang_ru = tk.Button(
            self.lang_row, text="Русский", command=lambda: self.app.set_lang("ru"),
            relief="flat", padx=10, pady=3, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.btn_lang_ru.pack(side="left", padx=(0, 5))

        self.btn_lang_en = tk.Button(
            self.lang_row, text="English", command=lambda: self.app.set_lang("en"),
            relief="flat", padx=10, pady=3, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.btn_lang_en.pack(side="left")

        self.auto_tr_var = tk.BooleanVar(value=bool(self.app.config["translator"].get("auto_translate", True)))
        self.chk_auto_tr = tk.Checkbutton(
            self.card, text="Автоперевод сразу при вводе текста",
            variable=self.auto_tr_var, command=self._save_auto_tr,
            font=("Segoe UI", 9), anchor="w",
        )
        self.chk_auto_tr.pack(fill="x", pady=(0, 4))

        self.topmost_var = tk.BooleanVar(value=self.app.topmost)
        self.chk_top = tk.Checkbutton(
            self.card, text="Держать окно поверх других программ",
            variable=self.topmost_var, command=lambda: self.app.set_topmost(self.topmost_var.get()),
            font=("Segoe UI", 9), anchor="w",
        )
        self.chk_top.pack(fill="x", pady=(0, 6))

        self.alpha_row = tk.Frame(self.card)
        self.alpha_row.pack(fill="x")
        self.alpha_lbl = tk.Label(self.alpha_row, text="Прозрачность:", font=("Segoe UI", 9))
        self.alpha_lbl.pack(side="left")
        self.alpha_scale = tk.Scale(
            self.alpha_row, from_=0.60, to=1.00, resolution=0.02, orient="horizontal",
            highlightthickness=0, command=lambda val: self.app.set_alpha(float(val)),
        )
        self.alpha_scale.set(self.app.alpha)
        self.alpha_scale.pack(side="right", fill="x", expand=True, padx=(8, 0))

        # Карточка мульти-ключей FastAI
        self.ai_card = tk.Frame(self.inner, padx=12, pady=8, highlightthickness=1)
        self.ai_card.pack(fill="x", padx=10, pady=(0, 8))
        self.ai_title = tk.Label(self.ai_card, text="Ключи FastAI (выбор провайдера)", font=("Segoe UI", 9, "bold"), anchor="w")
        self.ai_title.pack(fill="x", pady=(0, 5))

        self.ai_keys_list = tk.Frame(self.ai_card)
        self.ai_keys_list.pack(fill="x", pady=(0, 6))

        self.ai_add_row = tk.Frame(self.ai_card)
        self.ai_add_row.pack(fill="x", pady=(0, 3))
        self.ai_prov_var = tk.StringVar(value=PROVIDER_NAMES[0])
        self.ai_prov_combo = ttk.Combobox(
            self.ai_add_row, textvariable=self.ai_prov_var, values=PROVIDER_NAMES,
            state="readonly", style="FsF.TCombobox", width=13, font=("Segoe UI", 8),
        )
        self.ai_prov_combo.pack(side="left", padx=(0, 4))

        self.ai_key_var = tk.StringVar()
        self.ai_key_entry = tk.Entry(
            self.ai_add_row, textvariable=self.ai_key_var, show="•",
            relief="flat", highlightthickness=1, font=("Segoe UI", 8),
        )
        self.ai_key_entry.pack(side="left", fill="x", expand=True, ipady=2)
        self.ai_key_entry.bind("<Return>", lambda _e: self._add_fastai_key())

        self.ai_save_btn = tk.Button(
            self.ai_add_row, text="+", command=self._add_fastai_key,
            relief="flat", padx=8, pady=1, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.ai_save_btn.pack(side="right", padx=(4, 0))

        self.ai_status_lbl = tk.Label(
            self.ai_card, text="Поддержка: Gemini, Groq, OpenAI, DeepSeek, OpenRouter",
            font=("Segoe UI", 7), anchor="w",
        )
        self.ai_status_lbl.pack(fill="x", pady=(0, 6))

        self.local_row = tk.Frame(self.ai_card)
        self.local_row.pack(fill="x")
        self.local_lbl = tk.Label(self.local_row, text="Локальная (Ollama):", font=("Segoe UI", 8))
        self.local_lbl.pack(side="left", padx=(0, 6))
        self.local_model_var = tk.StringVar(
            value=self.app.config.get("fastai", {}).get("local_model", "qwen2.5:1.5b")
        )
        self.local_model_entry = tk.Entry(
            self.local_row, textvariable=self.local_model_var,
            relief="flat", highlightthickness=1, font=("Segoe UI", 8),
        )
        self.local_model_entry.pack(side="left", fill="x", expand=True, ipady=2)
        self.local_model_entry.bind("<FocusOut>", lambda _e: self._save_local_model())
        self.local_model_entry.bind("<Return>", lambda _e: self._save_local_model())

        self.info_card = tk.Frame(self.inner, padx=12, pady=8, highlightthickness=1)
        self.info_card.pack(fill="x", padx=10, pady=(0, 10))
        self.info_title = tk.Label(self.info_card, text=f"{APP_FULL_NAME} ({APP_SHORT_NAME})", font=("Segoe UI", 9, "bold"), anchor="w")
        self.info_title.pack(fill="x", pady=(0, 3))
        self.info_lines = []
        for line in (
            "• Ctrl + Alt + T — открыть «Быстрый переводчик»",
            "• Ctrl + Alt + C — перевести выделенный текст",
            "• Ctrl + Alt + A — открыть «FastAI» из любой программы",
            "• RAlt — включить (ON) / выключить (OFF) «Быстрый кликер»",
        ):
            lbl = tk.Label(self.info_card, text=line, font=("Segoe UI", 8), anchor="w")
            lbl.pack(fill="x", pady=1)
            self.info_lines.append(lbl)

    def handle_mousewheel(self, event) -> bool:
        if not event.delta:
            return False
        top_f, bot_f = self.scroll_canvas.yview()
        if (bot_f - top_f) < 0.999:
            step = -1 if event.delta > 0 else 1
            self.scroll_canvas.yview_scroll(step * 2, "units")
            return True
        return False

    def _save_auto_tr(self):
        self.app.config["translator"]["auto_translate"] = bool(self.auto_tr_var.get())
        save_config(self.app.config)

    def _add_fastai_key(self):
        raw_key = self.ai_key_var.get().strip()
        if not raw_key:
            self.ai_status_lbl.config(text="Вставь ключ API в поле.")
            return
        prov = NAME_TO_PROVIDER.get(self.ai_prov_var.get(), detect_provider_by_key(raw_key))
        self.ai_key_var.set("")
        item = self.app.modules["fastai"].add_or_activate_key(raw_key, provider=prov)
        self.app.modules["fastai"].refresh_setup_bar()
        self.app.modules["fastai"]._append(FASTAI_WELCOME_CAPABILITIES, "ai", save_log=True, mode="api")
        self.ai_status_lbl.config(text=f"Добавлен и выбран ключ {FASTAI_PROVIDERS[item['provider']]['short']}.")

    def _save_local_model(self):
        m = self.local_model_var.get().strip() or "qwen2.5:1.5b"
        self.local_model_var.set(m)
        self.app.config.setdefault("fastai", {})["local_model"] = m
        save_config(self.app.config)
        if "fastai" in self.app.modules:
            self.app.modules["fastai"].refresh_mode_bar()

    def _select_ai_key(self, kid: str):
        ai = self.app.config.setdefault("fastai", {})
        ai["active_key_id"] = kid
        save_config(self.app.config)
        self.refresh_ai_keys()
        if "fastai" in self.app.modules:
            self.app.modules["fastai"].refresh_mode_bar()

    def _delete_ai_key(self, kid: str):
        ai = self.app.config.setdefault("fastai", {})
        ai["keys"] = [k for k in (ai.get("keys") or []) if k.get("id") != kid]
        if ai.get("active_key_id") == kid:
            ai["active_key_id"] = ai["keys"][0]["id"] if ai["keys"] else ""
        ai["api_key"] = ""
        save_config(self.app.config)
        self.refresh_ai_keys()
        if "fastai" in self.app.modules:
            self.app.modules["fastai"].refresh_setup_bar()

    def refresh_ai_keys(self):
        for child in self.ai_keys_list.winfo_children():
            child.destroy()
        t = self.app.theme
        ai = self.app.config.get("fastai", {})
        keys = ai.get("keys") or []
        active_id = ai.get("active_key_id", "")

        if not keys:
            tk.Label(
                self.ai_keys_list, text=ui_t("set_ai_empty", getattr(self.app, "lang", "ru")),
                bg=t["surface"], fg=t["muted"], font=("Segoe UI", 8), anchor="w",
            ).pack(fill="x")
            return

        for k in keys:
            is_active = k.get("id") == active_id
            pmeta = FASTAI_PROVIDERS.get(k.get("provider", "gemini"), FASTAI_PROVIDERS["gemini"])
            row = tk.Frame(
                self.ai_keys_list,
                bg=t["accent_soft"] if is_active else t["bg"],
                padx=7, pady=4,
                highlightthickness=1,
                highlightbackground=t["accent"] if is_active else t["border"],
            )
            row.pack(fill="x", pady=(0, 3))
            tk.Label(
                row, text=f"[{pmeta['short']}] {mask_api_key(k.get('key', ''))}",
                bg=row["bg"], fg=t["fg"], font=("Consolas", 8, "bold" if is_active else "normal"),
            ).pack(side="left")

            tk.Button(
                row, text="✕", command=lambda kid=k["id"]: self._delete_ai_key(kid),
                bg=row["bg"], fg=t["muted"], relief="flat", padx=4, pady=0, font=("Segoe UI", 8), cursor="hand2",
            ).pack(side="right")

            if is_active:
                tk.Label(
                    row, text=ui_t("set_ai_active", getattr(self.app, "lang", "ru")), bg=row["bg"], fg=t["result_fg"], font=("Segoe UI", 7, "bold"),
                ).pack(side="right", padx=(0, 6))
            else:
                tk.Button(
                    row, text=ui_t("set_ai_select", getattr(self.app, "lang", "ru")), command=lambda kid=k["id"]: self._select_ai_key(kid),
                    bg=t["surface"], fg=t["fg"], relief="flat", padx=6, pady=0, font=("Segoe UI", 7), cursor="hand2",
                ).pack(side="right", padx=(0, 6))

    def apply_lang(self, lang: str):
        self.title_lbl.config(text=ui_t("set_title", lang))
        self.theme_lbl.config(text=ui_t("set_theme", lang))
        self.btn_light.config(text=ui_t("set_light", lang))
        self.btn_dark.config(text=ui_t("set_dark", lang))
        self.lang_lbl.config(text=ui_t("set_lang", lang))
        self.chk_auto_tr.config(text=ui_t("set_auto_tr", lang))
        self.chk_top.config(text=ui_t("set_topmost", lang))
        self.alpha_lbl.config(text=ui_t("set_alpha", lang))
        self.ai_title.config(text=ui_t("set_ai_title", lang))
        self.ai_status_lbl.config(text=ui_t("set_ai_supported", lang))
        self.local_lbl.config(text=ui_t("set_local_lbl", lang))
        for lbl, txt in zip(self.info_lines, ui_t("set_info_lines", lang)):
            lbl.config(text=txt)
        self.refresh_ai_keys()
        self.apply_theme(self.app.theme)

    def apply_theme(self, t: dict):
        self.configure(bg=t["bg"])
        self.scroll_canvas.configure(bg=t["bg"])
        self.inner.configure(bg=t["bg"])
        self.card.configure(bg=t["surface"], highlightbackground=t["border"])
        self.title_lbl.configure(bg=t["surface"], fg=t["fg"])
        self.theme_row.configure(bg=t["surface"])
        self.theme_lbl.configure(bg=t["surface"], fg=t["muted"])
        self.lang_row.configure(bg=t["surface"])
        self.lang_lbl.configure(bg=t["surface"], fg=t["muted"])
        is_ru = getattr(self.app, "lang", "ru") == "ru"
        self.btn_lang_ru.configure(
            bg=t["accent"] if is_ru else t["bg"],
            fg=t["btn_fg"] if is_ru else t["fg"],
            activebackground=t["accent_hover"],
        )
        self.btn_lang_en.configure(
            bg=t["accent"] if not is_ru else t["bg"],
            fg=t["btn_fg"] if not is_ru else t["fg"],
            activebackground=t["accent_hover"],
        )

        is_light = self.app.theme_key == "light"
        self.btn_light.configure(
            bg=t["accent"] if is_light else t["bg"],
            fg=t["btn_fg"] if is_light else t["fg"],
            activebackground=t["accent_hover"],
        )
        self.btn_dark.configure(
            bg=t["accent"] if not is_light else t["bg"],
            fg=t["btn_fg"] if not is_light else t["fg"],
            activebackground=t["accent_hover"],
        )
        for chk in (self.chk_auto_tr, self.chk_top):
            chk.configure(
                bg=t["surface"], fg=t["fg"],
                activebackground=t["surface"], activeforeground=t["fg"],
                selectcolor=t["bg"],
            )
        self.alpha_row.configure(bg=t["surface"])
        self.alpha_lbl.configure(bg=t["surface"], fg=t["muted"])
        self.alpha_scale.configure(
            bg=t["surface"], fg=t["fg"],
            troughcolor=t["border"], activebackground=t["accent"],
        )
        self.ai_card.configure(bg=t["surface"], highlightbackground=t["border"])
        self.ai_title.configure(bg=t["surface"], fg=t["fg"])
        self.ai_keys_list.configure(bg=t["surface"])
        self.ai_add_row.configure(bg=t["surface"])
        self.ai_key_entry.configure(
            bg=t["bg"], fg=t["fg"], insertbackground=t["fg"],
            highlightbackground=t["border"], highlightcolor=t["accent"],
        )
        self.ai_save_btn.configure(
            bg=t["accent"], fg=t["btn_fg"], activebackground=t["accent_hover"],
        )
        self.ai_status_lbl.configure(bg=t["surface"], fg=t["muted"])
        self.local_row.configure(bg=t["surface"])
        self.local_lbl.configure(bg=t["surface"], fg=t["muted"])
        self.local_model_entry.configure(
            bg=t["bg"], fg=t["fg"], insertbackground=t["fg"],
            highlightbackground=t["border"], highlightcolor=t["accent"],
        )
        self.info_card.configure(bg=t["surface"], highlightbackground=t["border"])
        self.info_title.configure(bg=t["surface"], fg=t["fg"])
        for lbl in self.info_lines:
            lbl.configure(bg=t["surface"], fg=t["muted"])
        self.refresh_ai_keys()


# ---------- Модуль 5: Быстрые заметки (Fast Notes) ----------

class NotesModule(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.notes: list[dict] = list(self.app.config.get("notes", []))
        self._build_ui()
        self.apply_theme(self.app.theme)
        self._render()

    def _build_ui(self):
        self.top = tk.Frame(self, padx=10, pady=6)
        self.top.pack(fill="x")
        self.entry_var = tk.StringVar()
        self.entry = tk.Entry(self.top, textvariable=self.entry_var, relief="flat", highlightthickness=1, font=("Segoe UI", 9))
        self.entry.pack(side="left", fill="x", expand=True, ipady=3)
        self.entry.bind("<Return>", lambda _e: self._add_note())
        self.add_btn = tk.Button(self.top, text="+", command=self._add_note, relief="flat", padx=9, pady=2, font=("Segoe UI", 9, "bold"), cursor="hand2")
        self.add_btn.pack(side="right", padx=(5, 0))

        self.list_frame = tk.Frame(self, padx=10)
        self.list_frame.pack(fill="both", expand=True)

    def _add_note(self):
        txt = self.entry_var.get().strip()
        if not txt:
            return
        self.entry_var.set("")
        self.notes.insert(0, {"id": f"n_{int(time.time()*1000)}", "text": txt})
        self.notes = self.notes[:50]
        self.app.config["notes"] = self.notes
        save_config(self.app.config)
        self._render()

    def _delete_note(self, nid: str):
        self.notes = [n for n in self.notes if n.get("id") != nid]
        self.app.config["notes"] = self.notes
        save_config(self.app.config)
        self._render()

    def _render(self):
        for ch in self.list_frame.winfo_children():
            ch.destroy()
        t = self.app.theme
        if not self.notes:
            tk.Label(self.list_frame, text="Заметок пока нет — напишите сверху и нажмите +", bg=t["bg"], fg=t["muted"], font=("Segoe UI", 8), pady=18).pack(fill="x")
            return
        for n in self.notes[:12]:
            row = tk.Frame(self.list_frame, bg=t["surface"], padx=8, pady=5, highlightthickness=1, highlightbackground=t["border"])
            row.pack(fill="x", pady=(0, 4))
            tk.Label(row, text=n.get("text", ""), bg=t["surface"], fg=t["fg"], font=("Segoe UI", 8), anchor="w", justify="left", wraplength=340).pack(side="left", fill="x", expand=True)
            tk.Button(row, text="✕", command=lambda nid=n["id"]: self._delete_note(nid), bg=t["surface"], fg=t["muted"], relief="flat", padx=4, cursor="hand2").pack(side="right")

    def apply_theme(self, t: dict):
        self.configure(bg=t["bg"])
        self.top.configure(bg=t["bg"])
        self.list_frame.configure(bg=t["bg"])
        self.entry.configure(bg=t["surface"], fg=t["fg"], insertbackground=t["fg"], highlightbackground=t["border"], highlightcolor=t["accent"])
        self.add_btn.configure(bg=t["accent"], fg=t["btn_fg"], activebackground=t["accent_hover"])
        self._render()


# ---------- Модуль 6: Быстрый буфер обмена (Fast Clipboard) ----------

class ClipboardModule(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.items: list[str] = list(self.app.config.get("clipboard_history", []))
        self._last_clip = ""
        self._build_ui()
        self.apply_theme(self.app.theme)
        self._render()
        self.after(900, self._poll_clip)

    def _build_ui(self):
        self.top = tk.Frame(self, padx=10, pady=6)
        self.top.pack(fill="x")
        self.search_var = tk.StringVar()
        self.search_entry = tk.Entry(self.top, textvariable=self.search_var, relief="flat", highlightthickness=1, font=("Segoe UI", 8))
        self.search_entry.pack(side="left", fill="x", expand=True, ipady=2)
        self.search_entry.bind("<KeyRelease>", lambda _e: self._render())
        self.clear_btn = tk.Button(self.top, text="Очистить", command=self._clear, relief="flat", padx=6, pady=1, font=("Segoe UI", 7), cursor="hand2")
        self.clear_btn.pack(side="right", padx=(5, 0))
        self.list_frame = tk.Frame(self, padx=10)
        self.list_frame.pack(fill="both", expand=True)

    def _poll_clip(self):
        try:
            clip = self.app.root.clipboard_get().strip()
        except Exception:
            clip = ""
        if clip and clip != self._last_clip and len(clip) <= 2000:
            self._last_clip = clip
            if not self.items or self.items[0] != clip:
                self.items = [x for x in self.items if x != clip]
                self.items.insert(0, clip)
                self.items = self.items[:30]
                self.app.config["clipboard_history"] = self.items
                save_config(self.app.config)
                if self.app._current_view == "clipboard":
                    self._render()
        self.after(900, self._poll_clip)

    def _copy_back(self, txt: str):
        self._last_clip = txt
        self.app.root.clipboard_clear()
        self.app.root.clipboard_append(txt)

    def _clear(self):
        self.items = []
        self.app.config["clipboard_history"] = []
        save_config(self.app.config)
        self._render()

    def _render(self):
        for ch in self.list_frame.winfo_children():
            ch.destroy()
        t = self.app.theme
        q = self.search_var.get().strip().lower()
        vis = [x for x in self.items if not q or q in x.lower()]
        if not vis:
            tk.Label(self.list_frame, text="История буфера пуста", bg=t["bg"], fg=t["muted"], font=("Segoe UI", 8), pady=18).pack(fill="x")
            return
        for txt in vis[:10]:
            short = txt.replace("\n", " ")[:60]
            btn = tk.Button(
                self.list_frame, text=short, command=lambda s=txt: self._copy_back(s),
                bg=t["surface"], fg=t["fg"], activebackground=t["accent_soft"],
                relief="flat", anchor="w", padx=8, pady=4, font=("Segoe UI", 8),
                highlightthickness=1, highlightbackground=t["border"], cursor="hand2",
            )
            btn.pack(fill="x", pady=(0, 3))

    def apply_theme(self, t: dict):
        self.configure(bg=t["bg"])
        self.top.configure(bg=t["bg"])
        self.list_frame.configure(bg=t["bg"])
        self.search_entry.configure(bg=t["surface"], fg=t["fg"], insertbackground=t["fg"], highlightbackground=t["border"], highlightcolor=t["accent"])
        self.clear_btn.configure(bg=t["surface"], fg=t["danger"], activebackground=t["border"])
        self._render()


# ---------- Модуль 7: Быстрый плеер (локальные music/ и video/) ----------

class MediaModule(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self._tab = "music"
        self._build_ui()
        self.apply_theme(self.app.theme)
        self._render()

    def _build_ui(self):
        self.top = tk.Frame(self, padx=10, pady=6)
        self.top.pack(fill="x")
        self.btn_music = tk.Button(self.top, text="Музыка", command=lambda: self._switch("music"), relief="flat", padx=8, pady=1, font=("Segoe UI", 8, "bold"), cursor="hand2")
        self.btn_music.pack(side="left", padx=(0, 4))
        self.btn_video = tk.Button(self.top, text="Видео", command=lambda: self._switch("video"), relief="flat", padx=8, pady=1, font=("Segoe UI", 8, "bold"), cursor="hand2")
        self.btn_video.pack(side="left")
        self.btn_open_dir = tk.Button(self.top, text="Папка", command=self._open_folder, relief="flat", padx=7, pady=1, font=("Segoe UI", 8), cursor="hand2")
        self.btn_open_dir.pack(side="right")
        self.list_frame = tk.Frame(self, padx=10)
        self.list_frame.pack(fill="both", expand=True)

    def _switch(self, tab: str):
        self._tab = tab
        self.apply_theme(self.app.theme)

    def _cur_dir_exts(self):
        if self._tab == "video":
            return VIDEO_DIR, (".mp4", ".mkv", ".avi", ".mov", ".webm")
        return MUSIC_DIR, (".mp3", ".wav", ".flac", ".ogg", ".m4a")

    def _open_folder(self):
        folder, _ = self._cur_dir_exts()
        os.makedirs(folder, exist_ok=True)
        if sys.platform == "win32":
            os.startfile(folder)

    def _render(self):
        for ch in self.list_frame.winfo_children():
            ch.destroy()
        t = self.app.theme
        folder, exts = self._cur_dir_exts()
        os.makedirs(folder, exist_ok=True)
        files = [f for f in sorted(os.listdir(folder)) if f.lower().endswith(exts)]
        if not files:
            tk.Label(self.list_frame, text=f"В папке {os.path.basename(folder)}/ пока нет файлов.\nНажмите «Папка», чтобы добавить.", bg=t["bg"], fg=t["muted"], font=("Segoe UI", 8), pady=18).pack(fill="x")
            return
        for fname in files[:15]:
            full = os.path.join(folder, fname)
            tk.Button(
                self.list_frame, text=fname,
                command=lambda p=full: os.startfile(p) if sys.platform == "win32" else None,
                bg=t["surface"], fg=t["fg"], activebackground=t["accent_soft"],
                relief="flat", anchor="w", padx=8, pady=4, font=("Segoe UI", 8),
                highlightthickness=1, highlightbackground=t["border"], cursor="hand2",
            ).pack(fill="x", pady=(0, 3))

    def apply_theme(self, t: dict):
        self.configure(bg=t["bg"])
        self.top.configure(bg=t["bg"])
        self.list_frame.configure(bg=t["bg"])
        self.btn_music.configure(bg=t["accent"] if self._tab == "music" else t["surface"], fg=t["btn_fg"] if self._tab == "music" else t["muted"])
        self.btn_video.configure(bg=t["accent"] if self._tab == "video" else t["surface"], fg=t["btn_fg"] if self._tab == "video" else t["muted"])
        self.btn_open_dir.configure(bg=t["surface"], fg=t["fg"])
        self._render()


SEARCH_ENGINES = {
    "Google": "https://www.google.com/search?q=",
    "Яндекс": "https://ya.ru/search/?text=",
    "DuckDuckGo": "https://duckduckgo.com/?q=",
}


def resolve_url_or_search(text: str, engine: str = "Google") -> str:
    raw = text.strip()
    if not raw:
        return ""
    if re.match(r"^https?://", raw, flags=re.IGNORECASE):
        return raw
    if " " not in raw and "." in raw and len(raw.split(".")[-1].split("/")[0]) >= 2:
        return "https://" + raw
    base = SEARCH_ENGINES.get(engine, SEARCH_ENGINES["Google"])
    return base + urllib.parse.quote(raw)


def open_in_mini_browser(url: str, mini_window: bool = True) -> tuple[bool, str]:
    if not url:
        return False, "Пустой адрес."
    if mini_window and sys.platform == "win32":
        edge_paths = [
            os.path.join(os.environ.get("PROGRAMFILES(X86)", r"C:\Program Files (x86)"), "Microsoft", "Edge", "Application", "msedge.exe"),
            os.path.join(os.environ.get("PROGRAMFILES", r"C:\Program Files"), "Microsoft", "Edge", "Application", "msedge.exe"),
        ]
        for ep in edge_paths:
            if os.path.exists(ep):
                try:
                    subprocess.Popen([ep, f"--app={url}"])
                    return True, f"Открыто в мини-окне: {url}"
                except Exception:
                    pass
    try:
        webbrowser.open(url)
        return True, f"Открыто: {url}"
    except Exception as e:
        return False, f"Ошибка открытия: {e}"


# ---------- Модуль 8: Быстрый браузер (Fast Browser) ----------

class BrowserModule(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.cfg = self.app.config.setdefault("browser", {})
        self.engine_var = tk.StringVar(value=self.cfg.get("engine", "Google"))
        self.mini_var = tk.BooleanVar(value=bool(self.cfg.get("mini_window", True)))
        self._build_ui()
        self.apply_theme(self.app.theme)
        self._render_all()

    def _build_ui(self):
        self.addr_row = tk.Frame(self, padx=10, pady=6)
        self.addr_row.pack(fill="x")

        self.addr_var = tk.StringVar()
        self.addr_entry = tk.Entry(
            self.addr_row, textvariable=self.addr_var,
            relief="flat", highlightthickness=1, font=("Segoe UI", 9),
        )
        self.addr_entry.pack(side="left", fill="x", expand=True, ipady=3)
        self.addr_entry.bind("<Return>", lambda _e: self.go())

        self.go_btn = tk.Button(
            self.addr_row, text="Перейти", command=self.go,
            relief="flat", padx=9, pady=2, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.go_btn.pack(side="right", padx=(5, 0))

        self.opt_row = tk.Frame(self, padx=10, pady=2)
        self.opt_row.pack(fill="x")

        self.eng_lbl = tk.Label(self.opt_row, text="Поиск:", font=("Segoe UI", 8))
        self.eng_lbl.pack(side="left", padx=(0, 4))

        self.eng_combo = ttk.Combobox(
            self.opt_row, textvariable=self.engine_var,
            values=list(SEARCH_ENGINES.keys()),
            state="readonly", style="FsF.TCombobox", width=11, font=("Segoe UI", 8),
        )
        self.eng_combo.pack(side="left")
        self.eng_combo.bind("<<ComboboxSelected>>", lambda _e: self._save_cfg())

        self.mini_chk = tk.Checkbutton(
            self.opt_row, text="Открывать в мини-окне",
            variable=self.mini_var, command=self._save_cfg,
            font=("Segoe UI", 8),
        )
        self.mini_chk.pack(side="right")

        self.bm_header = tk.Frame(self, padx=10, pady=4)
        self.bm_header.pack(fill="x")
        self.bm_lbl = tk.Label(self.bm_header, text="Закладки:", font=("Segoe UI", 8, "bold"))
        self.bm_lbl.pack(side="left")
        self.bm_add_btn = tk.Button(
            self.bm_header, text="+ Добавить", command=self._add_bookmark,
            relief="flat", padx=6, pady=0, font=("Segoe UI", 7), cursor="hand2",
        )
        self.bm_add_btn.pack(side="right")

        self.bm_frame = tk.Frame(self, padx=10)
        self.bm_frame.pack(fill="x", pady=(0, 6))

        self.hist_lbl = tk.Label(self, text="Недавние:", font=("Segoe UI", 8, "bold"), anchor="w", padx=10)
        self.hist_lbl.pack(fill="x", pady=(2, 2))
        self.hist_frame = tk.Frame(self, padx=10)
        self.hist_frame.pack(fill="both", expand=True)

        self.status_var = tk.StringVar(value="Введите сайт (youtube.com) или любой запрос.")
        self.status_lbl = tk.Label(self, textvariable=self.status_var, font=("Segoe UI", 7), anchor="w", padx=10)
        self.status_lbl.pack(side="bottom", fill="x", pady=(0, 5))

    def focus_input(self):
        self.addr_entry.focus_set()

    def _save_cfg(self):
        self.cfg["engine"] = self.engine_var.get()
        self.cfg["mini_window"] = bool(self.mini_var.get())
        self.app.config["browser"] = self.cfg
        save_config(self.app.config)

    def go(self, raw_override: str | None = None):
        raw = (raw_override if raw_override is not None else self.addr_var.get()).strip()
        if not raw:
            return
        url = resolve_url_or_search(raw, self.engine_var.get())
        _ok, msg = open_in_mini_browser(url, bool(self.mini_var.get()))
        self.status_var.set(msg[:80])
        if raw_override is None:
            self.addr_var.set("")

        hist = self.cfg.setdefault("history", [])
        hist = [h for h in hist if h.get("url") != url]
        hist.insert(0, {"label": raw[:50], "url": url})
        self.cfg["history"] = hist[:15]
        self._save_cfg()
        self._render_all()

    def _add_bookmark(self):
        name = simpledialog.askstring("Новая закладка", "Название сайта:", parent=self.app.root)
        if not name or not name.strip():
            return
        raw_url = simpledialog.askstring("Новая закладка", "Адрес (например, vk.com):", parent=self.app.root)
        if not raw_url or not raw_url.strip():
            return
        url = resolve_url_or_search(raw_url.strip(), self.engine_var.get())
        self.cfg.setdefault("bookmarks", []).append({"name": name.strip()[:24], "url": url})
        self._save_cfg()
        self._render_all()

    def _del_bookmark(self, idx: int):
        bms = self.cfg.get("bookmarks") or []
        if 0 <= idx < len(bms):
            bms.pop(idx)
            self._save_cfg()
            self._render_all()

    def _render_all(self):
        t = self.app.theme
        for ch in self.bm_frame.winfo_children():
            ch.destroy()
        for i, bm in enumerate(self.cfg.get("bookmarks") or []):
            pill = tk.Frame(self.bm_frame, bg=t["surface"], highlightthickness=1, highlightbackground=t["border"])
            pill.pack(side="left", padx=(0, 4), pady=2)
            tk.Button(
                pill, text=bm.get("name", "Сайт"),
                command=lambda u=bm.get("url", ""): self.go(u),
                bg=t["surface"], fg=t["fg"], activebackground=t["accent_soft"],
                relief="flat", padx=7, pady=2, font=("Segoe UI", 8, "bold"), cursor="hand2",
            ).pack(side="left")
            tk.Button(
                pill, text="✕", command=lambda ix=i: self._del_bookmark(ix),
                bg=t["surface"], fg=t["muted"], relief="flat", padx=3, pady=2, font=("Segoe UI", 7), cursor="hand2",
            ).pack(side="left")

        for ch in self.hist_frame.winfo_children():
            ch.destroy()
        hist = self.cfg.get("history") or []
        if not hist:
            tk.Label(self.hist_frame, text="Пока пусто", bg=t["bg"], fg=t["muted"], font=("Segoe UI", 8), anchor="w").pack(fill="x", pady=4)
            return
        for item in hist[:8]:
            lbl = item.get("label") or item.get("url", "")
            url = item.get("url", "")
            tk.Button(
                self.hist_frame, text=lbl,
                command=lambda u=url: self.go(u),
                bg=t["surface"], fg=t["fg"], activebackground=t["accent_soft"],
                relief="flat", anchor="w", padx=8, pady=3, font=("Segoe UI", 8),
                highlightthickness=1, highlightbackground=t["border"], cursor="hand2",
            ).pack(fill="x", pady=(0, 3))

    def apply_lang(self, lang: str):
        self.go_btn.config(text=ui_t("br_go", lang))
        self.eng_lbl.config(text=ui_t("br_search", lang))
        self.mini_chk.config(text=ui_t("br_mini", lang))
        self.bm_lbl.config(text=ui_t("br_bm", lang))
        self.bm_add_btn.config(text=ui_t("br_bm_add", lang))
        self.hist_lbl.config(text=ui_t("br_recent", lang))
        self.status_var.set(ui_t("br_hint", lang))

    def apply_theme(self, t: dict):
        self.configure(bg=t["bg"])
        self.addr_row.configure(bg=t["bg"])
        self.opt_row.configure(bg=t["bg"])
        self.bm_header.configure(bg=t["bg"])
        self.bm_frame.configure(bg=t["bg"])
        self.hist_frame.configure(bg=t["bg"])
        self.eng_lbl.configure(bg=t["bg"], fg=t["muted"])
        self.bm_lbl.configure(bg=t["bg"], fg=t["muted"])
        self.hist_lbl.configure(bg=t["bg"], fg=t["muted"])
        self.status_lbl.configure(bg=t["bg"], fg=t["muted"])
        self.mini_chk.configure(bg=t["bg"], fg=t["muted"], activebackground=t["bg"], selectcolor=t["surface"])
        self.addr_entry.configure(
            bg=t["surface"], fg=t["fg"], insertbackground=t["fg"],
            highlightbackground=t["border"], highlightcolor=t["accent"],
        )
        self.go_btn.configure(bg=t["accent"], fg=t["btn_fg"], activebackground=t["accent_hover"])
        self.bm_add_btn.configure(
            bg=t["surface"], fg=t["fg"], activebackground=t["border"],
            highlightthickness=1, highlightbackground=t["border"],
        )
        self._render_all()




# ---------- Управление уведомлениями Windows (Fast Blocker) ----------

_PUSH_REG_PATH = r"SOFTWARE\Microsoft\Windows\CurrentVersion\PushNotifications"
_NOTIF_APPS_PATH = r"SOFTWARE\Microsoft\Windows\CurrentVersion\Notifications\Settings"

_KNOWN_APP_NAMES = [
    ("telegram", "Telegram"),
    ("tdesktop", "Telegram"),
    ("discord", "Discord"),
    ("whatsapp", "WhatsApp"),
    ("chrome", "Google Chrome"),
    ("msedge", "Microsoft Edge"),
    ("firefox", "Firefox"),
    ("opera", "Opera"),
    ("steam", "Steam"),
    ("vscode", "VS Code"),
    ("visualstudiocode", "VS Code"),
    ("spotify", "Spotify"),
    ("slack", "Slack"),
    ("zoom", "Zoom"),
    ("outlook", "Outlook"),
    ("yourphone", "Phone Link"),
    ("musehub", "Muse Hub"),
]

_SYSTEM_NOTIF_NOISE = (
    "windows.systemtoast",
    "explorer.notification",
    "inputswitchtoasthandler",
    "defender.securitycenter",
    "immersivecontrolpanel",
    "windows.defender",
    "microsoft.windows.shell",
    "microsoft.lockapp",
    "microsoft.windows.cortana",
    "toasthandler",
)


def _is_system_notif_junk(app_id: str) -> bool:
    low = app_id.lower()
    if any(p in low for p in _SYSTEM_NOTIF_NOISE):
        return True
    if "{" in app_id and "}" in app_id:
        return True
    return False


def _friendly_notif_name(app_id: str, display_name: str = "") -> str:
    if display_name and not display_name.startswith("@") and display_name.lower() != "app":
        return display_name.strip()
    low = app_id.lower()
    for key, label in _KNOWN_APP_NAMES:
        if key in low:
            return label
    # Берём часть ДО "!App" (иначе Microsoft.YourPhone_xxx!App превращалось в "App"!)
    head = app_id.split("!")[0].split("\\")[-1].split("/")[-1]
    head = re.sub(r"_[a-z0-9]{10,}$", "", head, flags=re.IGNORECASE)
    head = re.sub(r"\.(exe|lnk)$", "", head, flags=re.IGNORECASE)
    for pref in ("Microsoft.", "Windows.", "electron.app.", "com.", "org.", "net."):
        if head.startswith(pref):
            head = head[len(pref):]
    head = head.strip(" ._")
    if not head or head.lower() == "app":
        return app_id.split("!")[0][:28]
    return head


def get_windows_toasts_enabled() -> bool:
    if sys.platform != "win32" or winreg is None:
        return True
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, _PUSH_REG_PATH, 0, winreg.KEY_READ) as k:
            val, _ = winreg.QueryValueEx(k, "ToastEnabled")
            return bool(int(val))
    except OSError:
        return True


def _notify_windows_notif_change():
    """Сообщает Windows об изменении параметров уведомлений (сброс кэша оболочки)."""
    if sys.platform != "win32":
        return
    try:
        HWND_BROADCAST = 0xFFFF
        WM_SETTINGCHANGE = 0x001A
        SMTO_ABORTIFHUNG = 0x0002
        res = ctypes.c_ulong(0)
        ctypes.windll.user32.SendMessageTimeoutW(
            HWND_BROADCAST, WM_SETTINGCHANGE, 0, "Policy", SMTO_ABORTIFHUNG, 1000, ctypes.byref(res)
        )
        ctypes.windll.user32.SendMessageTimeoutW(
            HWND_BROADCAST, WM_SETTINGCHANGE, 0, "Environment", SMTO_ABORTIFHUNG, 1000, ctypes.byref(res)
        )
    except Exception:
        pass


def set_windows_toasts_enabled(enabled: bool) -> tuple[bool, str]:
    if sys.platform != "win32" or winreg is None:
        return False, "Доступно только на Windows."
    try:
        with winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER, _PUSH_REG_PATH, 0, winreg.KEY_SET_VALUE) as k:
            winreg.SetValueEx(k, "ToastEnabled", 0, winreg.REG_DWORD, 1 if enabled else 0)
        _notify_windows_notif_change()
        return True, ("Уведомления Windows включены." if enabled else "Все всплывающие уведомления отключены (программы работают в фоне).")
    except OSError as e:
        return False, f"Ошибка реестра Windows: {e}"


def list_notification_apps() -> list[dict]:
    """Возвращает чистый список пользовательских программ с уведомлениями Windows."""
    if sys.platform != "win32" or winreg is None:
        return [
            {"id": "discord", "name": "Discord", "enabled": True, "virtual": True},
            {"id": "telegram", "name": "Telegram", "enabled": True, "virtual": True},
        ]
    found: dict[str, dict] = {}
    try:
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, _NOTIF_APPS_PATH, 0, winreg.KEY_READ) as root_k:
            idx = 0
            while True:
                try:
                    sub_name = winreg.EnumKey(root_k, idx)
                    idx += 1
                except OSError:
                    break
                if _is_system_notif_junk(sub_name):
                    continue
                enabled = True
                disp = ""
                try:
                    with winreg.OpenKey(root_k, sub_name, 0, winreg.KEY_READ) as sk:
                        try:
                            v, _ = winreg.QueryValueEx(sk, "Enabled")
                            enabled = bool(int(v))
                        except OSError:
                            pass
                        try:
                            d, _ = winreg.QueryValueEx(sk, "DisplayName")
                            if isinstance(d, str):
                                disp = d
                        except OSError:
                            pass
                except OSError:
                    pass
                fname = _friendly_notif_name(sub_name, disp)
                found[sub_name] = {"id": sub_name, "name": fname, "enabled": enabled, "virtual": False}
    except OSError:
        pass

    items = list(found.values())

    def _sort_key(item: dict):
        n = item["name"].lower()
        if n == "discord":
            return (0, n)
        if n == "telegram":
            return (1, n)
        return (2, n)

    items.sort(key=_sort_key)
    return items


def set_app_notification_enabled(target: str, enabled: bool) -> tuple[bool, str]:
    """Включает или глушит уведомления конкретной программы по ID или названию."""
    if sys.platform != "win32" or winreg is None:
        return False, "Доступно только на Windows."
    q = target.strip().lower()
    if not q:
        return False, "Не указана программа."
    apps = list_notification_apps()
    matches = [a for a in apps if a["id"].lower() == q or q in a["name"].lower() or q in a["id"].lower()]
    if not matches:
        extra = ""
        if "telegram" in q:
            extra = " В Telegram Desktop включи: Настройки → Уведомления → «Использовать уведомления Windows»."
        return False, f"Канал уведомлений Windows для «{target}» не найден.{extra}"
    changed = []
    for a in matches:
        if a.get("virtual"):
            continue
        sub_path = _NOTIF_APPS_PATH + "\\" + a["id"]
        try:
            with winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER, sub_path, 0, winreg.KEY_SET_VALUE) as sk:
                if enabled:
                    # В Windows 10/11 включение уведомлений приложения выполняется УДАЛЕНИЕМ параметра Enabled
                    # (установка Enabled=1 часто игнорируется службой уведомлений и Параметрами Windows).
                    try:
                        winreg.DeleteValue(sk, "Enabled")
                    except FileNotFoundError:
                        pass
                else:
                    winreg.SetValueEx(sk, "Enabled", 0, winreg.REG_DWORD, 0)
            if a["name"] not in changed:
                changed.append(a["name"])
        except OSError:
            pass
    if not changed:
        return False, f"Не удалось изменить уведомления для «{target}»."
    _notify_windows_notif_change()
    names_str = ", ".join(changed)
    if enabled:
        return True, f"Уведомления включены: {names_str}"
    return True, f"Уведомления отключены (работает в фоне): {names_str}"


def _find_fastchat_local_path() -> str | None:
    """Ищет локальный модуль fastchatlocal.py (или fast_chat_local.py) рядом с .exe или скриптом."""
    search_dirs = []
    if getattr(sys, "frozen", False):
        search_dirs.append(os.path.dirname(os.path.abspath(sys.executable)))
    search_dirs.append(os.path.dirname(os.path.abspath(__file__)))
    search_dirs.append(os.getcwd())
    for d in search_dirs:
        for fname in ("fastchatlocal.py", "fast_chat_local.py"):
            cand = os.path.join(d, fname)
            if os.path.isfile(cand):
                return cand
    return None


def _load_fastchat_local():
    """Динамически загружает локальный модуль Telegram без попадания в основной репозиторий."""
    import importlib.util
    fpath = _find_fastchat_local_path()
    if not fpath:
        return None, "Локальный файл fastchatlocal.py не найден рядом с программой."
    try:
        spec = importlib.util.spec_from_file_location("fastchatlocal", fpath)
        if spec is None or spec.loader is None:
            return None, "Не удалось загрузить fastchatlocal.py."
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod, fpath
    except Exception as exc:
        return None, f"Ошибка загрузки fastchatlocal.py: {exc}"


def open_fastchat_local_setup() -> tuple[bool, str]:
    """Открывает локальное окно настройки двух аккаунтов Telegram (fastchatlocal.py)."""
    fpath = _find_fastchat_local_path()
    if not fpath:
        return False, "Положите fastchatlocal.py в ту же папку, что и программу."
    try:
        creation = getattr(subprocess, "CREATE_NO_WINDOW", 0)
        if getattr(sys, "frozen", False):
            mod, info = _load_fastchat_local()
            if mod is None:
                return False, info
            threading.Thread(target=mod._build_local_gui, daemon=True).start()
        else:
            subprocess.Popen([sys.executable, fpath], creationflags=creation)
        return True, "Открыто локальное окно настройки Telegram (fastchatlocal.py)."
    except Exception as exc:
        return False, f"Не удалось открыть окно настройки: {exc}"


def send_tg_local_with_confirm(parent_root, acc_key: str, target: str, msg_text: str) -> tuple[bool, str]:
    """Показывает подтверждение и отправляет сообщение через локальный fastchatlocal.py."""
    from tkinter import messagebox
    acc_key = "2" if str(acc_key).strip() == "2" else "1"
    target = str(target or "").strip()
    msg_text = str(msg_text or "").strip()
    if not target or not msg_text:
        return False, "Укажите получателя и текст сообщения."
    mod, err = _load_fastchat_local()
    if mod is None:
        return False, err
    ok_confirm = messagebox.askyesno(
        "Подтверждение отправки (Telegram)",
        f"Аккаунт: {acc_key}\nКому: {target}\n\n{msg_text}\n\nОтправить сообщение?",
        parent=parent_root,
    )
    if not ok_confirm:
        return False, "Отправка отменена."
    ok, info = mod.send_message_sync(acc_key, target, msg_text)
    if ok:
        log_ai_action(f"Telegram (акк {acc_key}) → {target}")
    return ok, info


def silence_notifications_action(spec: str, app_ref=None) -> tuple[bool, str]:
    """Обработка [SILENCE: ...] и /silence без подтверждения."""
    raw = (spec or "all").strip()
    parts = raw.split()
    minutes = 0
    if parts and parts[-1].isdigit():
        minutes = max(1, min(720, int(parts[-1])))
        parts = parts[:-1]
    target = " ".join(parts).strip().lower() or "all"

    if target in ("off", "on", "unmute", "вкл", "включить", "вернуть"):
        ok, msg = set_windows_toasts_enabled(True)
        for a in list_notification_apps():
            if not a.get("enabled", True):
                set_app_notification_enabled(a["id"], True)
        if app_ref and "blocker" in app_ref.modules:
            app_ref.root.after(0, app_ref.modules["blocker"].refresh_state)
        log_ai_action("Fast Blocker: все уведомления включены")
        return ok, msg

    if target in ("all", "все", "всё", "mute", "выкл"):
        ok, msg = set_windows_toasts_enabled(False)
        if ok and minutes > 0 and app_ref and "blocker" in app_ref.modules:
            app_ref.root.after(0, lambda m=minutes: app_ref.modules["blocker"].start_timer(m, target="all"))
            msg += f" Таймер: {minutes} мин."
        elif app_ref and "blocker" in app_ref.modules:
            app_ref.root.after(0, app_ref.modules["blocker"].refresh_state)
        log_ai_action(f"Fast Blocker: заглушены все ({minutes}м)" if minutes else "Fast Blocker: заглушены все")
        return ok, msg

    ok, msg = set_app_notification_enabled(target, False)
    if ok and minutes > 0 and app_ref and "blocker" in app_ref.modules:
        app_ref.root.after(0, lambda m=minutes, t=target: app_ref.modules["blocker"].start_timer(m, target=t))
        msg += f" Таймер: {minutes} мин."
    elif app_ref and "blocker" in app_ref.modules:
        app_ref.root.after(0, app_ref.modules["blocker"].refresh_state)
    log_ai_action(f"Fast Blocker: заглушено {target} -> {'OK' if ok else 'FAIL'}")
    return ok, msg


# ---------- Модуль 9: Быстрый блокер (Fast Blocker) ----------

class BlockerModule(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self._timer_end: float = 0.0
        self._timer_target: str = "all"
        self._timer_after_id = None
        self._apps_cache: list[dict] = []
        self._build_ui()
        self.refresh_state()
        self.apply_theme(self.app.theme)

    def _build_ui(self):
        # Компактная верхняя строка: статус + кнопка ON/OFF в одну линию
        self.top_card = tk.Frame(self, padx=10, pady=7, highlightthickness=1)
        self.top_card.pack(fill="x", padx=10, pady=(8, 5))

        self.top_row = tk.Frame(self.top_card)
        self.top_row.pack(fill="x")

        self.status_lbl = tk.Label(self.top_row, text="", font=("Segoe UI", 9, "bold"), anchor="w")
        self.status_lbl.pack(side="left")

        self.toggle_btn = tk.Button(
            self.top_row, text="", command=self.toggle_all,
            relief="flat", padx=11, pady=3, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.toggle_btn.pack(side="right")

        self.hint_lbl = tk.Label(self.top_card, text="", font=("Segoe UI", 7), anchor="w", justify="left", wraplength=380)
        self.hint_lbl.pack(fill="x", pady=(3, 0))
        self.top_card.bind("<Configure>", lambda e: self.hint_lbl.config(wraplength=max(200, e.width - 24)))

        # Компактная строка таймера в одну линию
        self.timer_card = tk.Frame(self, padx=10, pady=6, highlightthickness=1)
        self.timer_card.pack(fill="x", padx=10, pady=(0, 5))

        self.timer_head = tk.Frame(self.timer_card)
        self.timer_head.pack(fill="x")
        self.timer_title = tk.Label(self.timer_head, text="", font=("Segoe UI", 8, "bold"))
        self.timer_title.pack(side="left", padx=(0, 6))

        self.timer_btns_row = self.timer_head
        self.timer_btns: list[tuple[int, tk.Button]] = []
        for mins, label_txt in ((15, "15m"), (30, "30m"), (60, "1h"), (120, "2h")):
            b = tk.Button(
                self.timer_head, text=label_txt,
                command=lambda m=mins: self.start_timer(m, target="all"),
                relief="flat", padx=7, pady=1, font=("Segoe UI", 7, "bold"), cursor="hand2",
            )
            b.pack(side="left", padx=(0, 3))
            self.timer_btns.append((mins, b))

        self.custom_min_var = tk.StringVar()
        self.custom_min_entry = tk.Entry(
            self.timer_head, textvariable=self.custom_min_var,
            width=5, relief="flat", highlightthickness=1, font=("Segoe UI", 7),
        )
        self.custom_min_entry.pack(side="left", padx=(4, 2), ipady=1)
        self.custom_min_entry.bind("<Return>", lambda _e: self.start_custom_timer())

        self.custom_min_btn = tk.Button(
            self.timer_head, text="OK", command=self.start_custom_timer,
            relief="flat", padx=6, pady=1, font=("Segoe UI", 7, "bold"), cursor="hand2",
        )
        self.custom_min_btn.pack(side="left")

        self.timer_cancel_btn = tk.Button(
            self.timer_head, text="✕", command=self.cancel_timer,
            relief="flat", padx=6, pady=1, font=("Segoe UI", 7, "bold"), cursor="hand2",
        )
        self.timer_cancel_btn.pack(side="right")

        self.timer_state_lbl = tk.Label(self.timer_head, text="", font=("Segoe UI", 7, "bold"))
        self.timer_state_lbl.pack(side="right", padx=(0, 5))

        # Чистый список программ (без системного мусора)
        self.apps_head = tk.Frame(self, padx=10, pady=2)
        self.apps_head.pack(fill="x")
        self.apps_lbl = tk.Label(self.apps_head, text="", font=("Segoe UI", 8, "bold"))
        self.apps_lbl.pack(side="left")
        self.apps_refresh_btn = tk.Button(
            self.apps_head, text="↻", command=self.refresh_state,
            relief="flat", padx=6, pady=0, font=("Segoe UI", 8, "bold"), cursor="hand2",
        )
        self.apps_refresh_btn.pack(side="right")

        self.apps_canvas = tk.Canvas(self, highlightthickness=0, bd=0)
        self.apps_canvas.pack(fill="both", expand=True, padx=10, pady=(2, 8))
        self.apps_inner = tk.Frame(self.apps_canvas)
        self.apps_win = self.apps_canvas.create_window((0, 0), window=self.apps_inner, anchor="nw")
        self.apps_canvas.bind("<Configure>", lambda e: self.apps_canvas.itemconfigure(self.apps_win, width=e.width))
        self.apps_inner.bind("<Configure>", lambda _e: self.apps_canvas.configure(scrollregion=self.apps_canvas.bbox("all")))

    def handle_mousewheel(self, event) -> bool:
        if not event.delta:
            return False
        top_f, bot_f = self.apps_canvas.yview()
        if (bot_f - top_f) < 0.999:
            step = -1 if event.delta > 0 else 1
            self.apps_canvas.yview_scroll(step * 2, "units")
            return True
        return False

    def toggle_all(self):
        cur = get_windows_toasts_enabled()
        set_windows_toasts_enabled(not cur)
        if not cur:
            self.cancel_timer(restore=False)
        self.refresh_state()

    def start_custom_timer(self):
        raw = self.custom_min_var.get().strip().lower().replace(",", ".")
        if not raw:
            return
        try:
            if raw.endswith(("h", "ч")):
                mins = max(1, min(720, int(round(float(raw[:-1]) * 60))))
            elif raw.endswith(("m", "м", "мин")):
                num = raw.rstrip("mммин").strip()
                mins = max(1, min(720, int(round(float(num)))))
            else:
                mins = max(1, min(720, int(round(float(raw)))))
        except ValueError:
            self.timer_state_lbl.config(text="мин?")
            return
        self.custom_min_var.set("")
        self.start_timer(mins, target="all")

    def start_timer(self, minutes: int, target: str = "all"):
        self._timer_target = target
        self._timer_end = time.time() + minutes * 60
        if target == "all":
            set_windows_toasts_enabled(False)
        else:
            set_app_notification_enabled(target, False)
        self._tick_timer()
        self.refresh_state()

    def cancel_timer(self, restore: bool = False):
        if self._timer_after_id:
            try:
                self.after_cancel(self._timer_after_id)
            except Exception:
                pass
            self._timer_after_id = None
        if restore and self._timer_end > 0:
            if self._timer_target == "all":
                set_windows_toasts_enabled(True)
            else:
                set_app_notification_enabled(self._timer_target, True)
        self._timer_end = 0.0
        self.timer_state_lbl.config(text="")
        if restore:
            self.refresh_state()

    def _tick_timer(self):
        if self._timer_end <= 0:
            return
        rem = int(self._timer_end - time.time())
        if rem <= 0:
            tgt = self._timer_target
            self._timer_end = 0.0
            self._timer_after_id = None
            if tgt == "all":
                set_windows_toasts_enabled(True)
            else:
                set_app_notification_enabled(tgt, True)
            self.timer_state_lbl.config(text="")
            self.refresh_state()
            return
        mm, ss = divmod(rem, 60)
        hh, mm = divmod(mm, 60)
        txt = f"{hh}:{mm:02d}:{ss:02d}" if hh else f"{mm:02d}:{ss:02d}"
        self.timer_state_lbl.config(text=f"⏱ {txt}")
        self._timer_after_id = self.after(1000, self._tick_timer)

    def _toggle_single_app(self, app_id: str, cur_enabled: bool):
        set_app_notification_enabled(app_id, not cur_enabled)
        self.refresh_state()

    def refresh_state(self):
        lang = getattr(self.app, "lang", "ru")
        toasts_on = get_windows_toasts_enabled()
        t = self.app.theme

        if toasts_on:
            self.status_lbl.config(text=ui_t("bl_status_on", lang), fg=t["result_fg"])
            self.toggle_btn.config(text=ui_t("bl_btn_mute", lang), bg=t["danger"], fg="#FFFFFF")
        else:
            self.status_lbl.config(text=ui_t("bl_status_off", lang), fg=t["danger"])
            self.toggle_btn.config(text=ui_t("bl_btn_unmute", lang), bg=t["accent"], fg=t["btn_fg"])

        self._apps_cache = list_notification_apps()
        for child in self.apps_inner.winfo_children():
            child.destroy()

        if not self._apps_cache:
            tk.Label(
                self.apps_inner, text=ui_t("bl_apps_empty", lang),
                bg=t["bg"], fg=t["muted"], font=("Segoe UI", 8), anchor="w",
            ).pack(fill="x", pady=4)
            return

        for a in self._apps_cache[:25]:
            app_on = bool(a.get("enabled", True))
            effective_on = bool(toasts_on and app_on)
            row = tk.Frame(
                self.apps_inner, bg=t["surface"], padx=8, pady=4,
                highlightthickness=1, highlightbackground=t["border"],
            )
            row.pack(fill="x", pady=(0, 3))
            name_fg = t["fg"] if effective_on else t["muted"]
            tk.Label(
                row, text=a["name"], bg=t["surface"], fg=name_fg,
                font=("Segoe UI", 8, "bold"), anchor="w",
            ).pack(side="left")
            btn_txt = ui_t("bl_app_on", lang) if effective_on else ui_t("bl_app_muted", lang)
            btn_bg = t["accent_soft"] if effective_on else t["off_bg"]
            btn_fg = t["result_fg"] if effective_on else t["off_fg"]
            tk.Button(
                row, text=btn_txt,
                command=lambda aid=a["id"], en=app_on: self._toggle_single_app(aid, en),
                bg=btn_bg, fg=btn_fg, relief="flat", padx=9, pady=1,
                font=("Segoe UI", 7, "bold"), cursor="hand2",
            ).pack(side="right")

    def apply_lang(self, lang: str):
        self.hint_lbl.config(text=ui_t("bl_hint", lang))
        self.timer_title.config(text=ui_t("bl_timer", lang))
        self.apps_lbl.config(text=ui_t("bl_apps", lang))
        self.refresh_state()

    def apply_theme(self, t: dict):
        self.configure(bg=t["bg"])
        self.top_card.configure(bg=t["surface"], highlightbackground=t["border"])
        self.top_row.configure(bg=t["surface"])
        self.status_lbl.configure(bg=t["surface"])
        self.hint_lbl.configure(bg=t["surface"], fg=t["muted"])
        self.timer_card.configure(bg=t["surface"], highlightbackground=t["border"])
        self.timer_head.configure(bg=t["surface"])
        self.timer_title.configure(bg=t["surface"], fg=t["fg"])
        self.timer_state_lbl.configure(bg=t["surface"], fg=t["accent"])
        for _m, b in self.timer_btns:
            b.configure(
                bg=t["bg"], fg=t["fg"],
                activebackground=t["accent_soft"], activeforeground=t["fg"],
                highlightthickness=1, highlightbackground=t["border"],
            )
        self.custom_min_entry.configure(
            bg=t["bg"], fg=t["fg"], insertbackground=t["fg"],
            highlightbackground=t["border"], highlightcolor=t["accent"],
        )
        self.custom_min_btn.configure(
            bg=t["accent"], fg=t["btn_fg"], activebackground=t["accent_hover"],
        )
        self.timer_cancel_btn.configure(bg=t["bg"], fg=t["danger"], activebackground=t["border"])
        self.apps_head.configure(bg=t["bg"])
        self.apps_lbl.configure(bg=t["bg"], fg=t["muted"])
        self.apps_refresh_btn.configure(bg=t["surface"], fg=t["fg"], activebackground=t["border"])
        self.apps_canvas.configure(bg=t["bg"])
        self.apps_inner.configure(bg=t["bg"])
        lang = getattr(self.app, "lang", "ru")
        self.hint_lbl.config(text=ui_t("bl_hint", lang))
        self.timer_title.config(text=ui_t("bl_timer", lang))
        self.apps_lbl.config(text=ui_t("bl_apps", lang))
        self.refresh_state()

# ---------- Модуль 11: Быстрые эффекты (Fast Effects) ----------

def _make_wav_bytes(samples: list[float], sample_rate: int = 22050) -> bytes:
    """Создаёт короткий PCM 16-bit mono WAV прямо в памяти."""
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        pcm = bytearray()
        for s in samples:
            v = max(-1.0, min(1.0, s))
            pcm.extend(struct.pack("<h", int(v * 32767)))
        wf.writeframes(bytes(pcm))
    return buf.getvalue()


def _synth_click_wav(style: str = "mech", volume: float = 0.6) -> bytes:
    """Синтезирует короткий звук нажатия клавиши или клика мыши."""
    sr = 22050
    vol = max(0.05, min(1.0, float(volume)))
    if style == "mouse":
        n = int(sr * 0.028)
        samples = [
            vol * 0.75 * math.exp(-i / (sr * 0.0045)) * (
                0.65 * math.sin(2 * math.pi * 1900 * i / sr) + 0.35 * random.uniform(-1, 1)
            )
            for i in range(n)
        ]
    elif style == "typewriter":
        n = int(sr * 0.055)
        samples = [
            vol * 0.85 * math.exp(-i / (sr * 0.009)) * (
                0.4 * math.sin(2 * math.pi * 520 * i / sr)
                + 0.3 * math.sin(2 * math.pi * 1650 * i / sr)
                + 0.3 * random.uniform(-1, 1)
            )
            for i in range(n)
        ]
    elif style == "soft":
        n = int(sr * 0.045)
        samples = [
            vol * 0.65 * math.exp(-i / (sr * 0.011)) * math.sin(2 * math.pi * 240 * i / sr)
            for i in range(n)
        ]
    else:  # mech
        n = int(sr * 0.038)
        samples = [
            vol * 0.8 * math.exp(-i / (sr * 0.006)) * (
                0.55 * math.sin(2 * math.pi * 920 * i / sr) + 0.45 * random.uniform(-1, 1)
            )
            for i in range(n)
        ]
    return _make_wav_bytes(samples, sr)


class EffectsModule(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self._key_sound_var = tk.BooleanVar(value=False)
        self._mouse_sound_var = tk.BooleanVar(value=False)
        self._ripple_var = tk.BooleanVar(value=False)
        self._vol_var = tk.DoubleVar(value=0.6)
        self._style_var = tk.StringVar(value="mech")
        self._overlay_mode = tk.StringVar(value="off")  # off | snow | rain
        self._density_var = tk.IntVar(value=45)

        self._wav_key = b""
        self._wav_mouse = b""
        self._rebuild_wavs()

        self._hook_stop = threading.Event()
        self._hook_thread = None
        self._kb_hook = None
        self._ms_hook = None
        self._kb_proc = None
        self._ms_proc = None

        self._overlay = None
        self._ov_canvas = None
        self._ov_after = None
        self._particles: list[dict] = []
        self._ripples: list[dict] = []

        self._build_ui()
        self.apply_theme(self.app.theme)

    def _rebuild_wavs(self):
        v = float(self._vol_var.get())
        self._wav_key = _synth_click_wav(self._style_var.get(), v)
        self._wav_mouse = _synth_click_wav("mouse", v)

    def _build_ui(self):
        self.sound_card = tk.Frame(self, padx=10, pady=8, highlightthickness=1)
        self.sound_card.pack(fill="x", padx=10, pady=(8, 6))

        self.sound_title = tk.Label(self.sound_card, text="", font=("Segoe UI", 9, "bold"), anchor="w")
        self.sound_title.pack(fill="x", pady=(0, 4))

        self.chk_key = tk.Checkbutton(
            self.sound_card, text="", variable=self._key_sound_var,
            command=self._sync_hooks, font=("Segoe UI", 8), cursor="hand2", anchor="w",
        )
        self.chk_key.pack(fill="x")

        self.chk_mouse = tk.Checkbutton(
            self.sound_card, text="", variable=self._mouse_sound_var,
            command=self._sync_hooks, font=("Segoe UI", 8), cursor="hand2", anchor="w",
        )
        self.chk_mouse.pack(fill="x")

        self.style_row = tk.Frame(self.sound_card)
        self.style_row.pack(fill="x", pady=(4, 2))
        self.style_lbl = tk.Label(self.style_row, text="", font=("Segoe UI", 8))
        self.style_lbl.pack(side="left", padx=(0, 6))
        self.style_combo = ttk.Combobox(
            self.style_row, textvariable=self._style_var,
            values=["mech", "typewriter", "soft"], state="readonly",
            style="FsF.TCombobox", width=12, font=("Segoe UI", 8),
        )
        self.style_combo.pack(side="left")
        self.style_combo.bind("<<ComboboxSelected>>", lambda _e: self._rebuild_wavs())

        self.vol_row = tk.Frame(self.sound_card)
        self.vol_row.pack(fill="x", pady=(4, 0))
        self.vol_lbl = tk.Label(self.vol_row, text="", font=("Segoe UI", 8))
        self.vol_lbl.pack(side="left", padx=(0, 6))
        self.vol_scale = tk.Scale(
            self.vol_row, from_=0.1, to=1.0, resolution=0.05, orient="horizontal",
            variable=self._vol_var, showvalue=False, highlightthickness=0, bd=0,
            command=lambda _v: self._rebuild_wavs(),
        )
        self.vol_scale.pack(side="left", fill="x", expand=True)

        self.ov_card = tk.Frame(self, padx=10, pady=8, highlightthickness=1)
        self.ov_card.pack(fill="x", padx=10, pady=(0, 6))

        self.ov_title = tk.Label(self.ov_card, text="", font=("Segoe UI", 9, "bold"), anchor="w")
        self.ov_title.pack(fill="x", pady=(0, 4))

        self.ov_row = tk.Frame(self.ov_card)
        self.ov_row.pack(fill="x")
        self.ov_btns: dict[str, tk.Button] = {}
        for mode_id, lbl in (("off", "OFF"), ("snow", "Снег"), ("rain", "Дождь")):
            b = tk.Button(
                self.ov_row, text=lbl,
                command=lambda m=mode_id: self.set_overlay_mode(m),
                relief="flat", padx=10, pady=2, font=("Segoe UI", 8, "bold"), cursor="hand2",
            )
            b.pack(side="left", padx=(0, 4))
            self.ov_btns[mode_id] = b

        self.chk_ripple = tk.Checkbutton(
            self.ov_card, text="", variable=self._ripple_var,
            command=self._sync_ripple, font=("Segoe UI", 8), cursor="hand2", anchor="w",
        )
        self.chk_ripple.pack(fill="x", pady=(6, 2))

        self.dens_row = tk.Frame(self.ov_card)
        self.dens_row.pack(fill="x", pady=(2, 0))
        self.dens_lbl = tk.Label(self.dens_row, text="", font=("Segoe UI", 8))
        self.dens_lbl.pack(side="left", padx=(0, 6))
        self.dens_scale = tk.Scale(
            self.dens_row, from_=15, to=110, resolution=5, orient="horizontal",
            variable=self._density_var, showvalue=False, highlightthickness=0, bd=0,
        )
        self.dens_scale.pack(side="left", fill="x", expand=True)

        self.hint_lbl = tk.Label(self, text="", font=("Segoe UI", 7), justify="left", anchor="w", wraplength=380)
        self.hint_lbl.pack(fill="x", padx=12, pady=(2, 6))

    def _play_wav(self, data: bytes):
        if winsound is None or not data:
            return
        try:
            winsound.PlaySound(data, winsound.SND_MEMORY | winsound.SND_ASYNC | winsound.SND_NODEFAULT)
        except Exception:
            pass

    def _need_hooks(self) -> bool:
        return bool(self._key_sound_var.get() or self._mouse_sound_var.get() or self._ripple_var.get())

    def _sync_hooks(self):
        if sys.platform != "win32":
            return
        if self._need_hooks():
            if not self._hook_thread or not self._hook_thread.is_alive():
                self._hook_stop.clear()
                self._hook_thread = threading.Thread(target=self._hook_loop, daemon=True)
                self._hook_thread.start()
        else:
            self._hook_stop.set()

    def _sync_ripple(self):
        self._sync_hooks()
        self._ensure_or_close_overlay()

    def _hook_loop(self):
        user32 = ctypes.windll.user32
        kernel32 = ctypes.windll.kernel32
        LRESULT = ctypes.c_ssize_t
        HOOKPROC = ctypes.WINFUNCTYPE(LRESULT, ctypes.c_int, wintypes.WPARAM, wintypes.LPARAM)

        def kb_cb(nCode, wParam, lParam):
            if nCode >= 0 and wParam == WM_KEYDOWN and self._key_sound_var.get():
                self._play_wav(self._wav_key)
            return user32.CallNextHookEx(self._kb_hook, nCode, wParam, lParam)

        def ms_cb(nCode, wParam, lParam):
            if nCode >= 0 and wParam == WM_LBUTTONDOWN:
                if self._mouse_sound_var.get():
                    self._play_wav(self._wav_mouse)
                if self._ripple_var.get():
                    pt = wintypes.POINT()
                    user32.GetCursorPos(ctypes.byref(pt))
                    self.after(0, lambda x=pt.x, y=pt.y: self._add_ripple(x, y))
            return user32.CallNextHookEx(self._ms_hook, nCode, wParam, lParam)

        self._kb_proc = HOOKPROC(kb_cb)
        self._ms_proc = HOOKPROC(ms_cb)
        hmod = kernel32.GetModuleHandleW(None)
        self._kb_hook = user32.SetWindowsHookExW(WH_KEYBOARD_LL, self._kb_proc, hmod, 0)
        self._ms_hook = user32.SetWindowsHookExW(WH_MOUSE_LL, self._ms_proc, hmod, 0)

        msg = wintypes.MSG()
        while not self._hook_stop.is_set():
            while user32.PeekMessageW(ctypes.byref(msg), None, 0, 0, 1):
                user32.TranslateMessage(ctypes.byref(msg))
                user32.DispatchMessageW(ctypes.byref(msg))
            time.sleep(0.01)

        if self._kb_hook:
            user32.UnhookWindowsHookEx(self._kb_hook)
            self._kb_hook = None
        if self._ms_hook:
            user32.UnhookWindowsHookEx(self._ms_hook)
            self._ms_hook = None

    def set_overlay_mode(self, mode: str):
        self._overlay_mode.set(mode)
        self._particles.clear()
        self._refresh_ov_buttons()
        self._ensure_or_close_overlay()

    def _ensure_or_close_overlay(self):
        active = self._overlay_mode.get() != "off" or self._ripple_var.get()
        if not active:
            self._close_overlay()
            return
        if self._overlay is None or not self._overlay.winfo_exists():
            self._open_overlay()
        if self._ov_after is None:
            self._tick_overlay()

    def _open_overlay(self):
        sw = self.app.root.winfo_screenwidth()
        sh = self.app.root.winfo_screenheight()
        ov = tk.Toplevel(self.app.root)
        ov.overrideredirect(True)
        ov.attributes("-topmost", True)
        key_color = "#010203"
        ov.configure(bg=key_color)
        try:
            ov.wm_attributes("-transparentcolor", key_color)
        except tk.TclError:
            pass
        ov.geometry(f"{sw}x{sh}+0+0")
        cv = tk.Canvas(ov, width=sw, height=sh, bg=key_color, highlightthickness=0, bd=0)
        cv.pack(fill="both", expand=True)
        ov.update_idletasks()
        if sys.platform == "win32":
            try:
                hwnd = ctypes.windll.user32.GetParent(ov.winfo_id()) or ov.winfo_id()
                GWL_EXSTYLE = -20
                WS_EX_LAYERED = 0x00080000
                WS_EX_TRANSPARENT = 0x00000020
                WS_EX_TOOLWINDOW = 0x00000080
                WS_EX_NOACTIVATE = 0x08000000
                style = ctypes.windll.user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
                ctypes.windll.user32.SetWindowLongW(
                    hwnd, GWL_EXSTYLE,
                    style | WS_EX_LAYERED | WS_EX_TRANSPARENT | WS_EX_TOOLWINDOW | WS_EX_NOACTIVATE,
                )
            except Exception:
                pass
        self._overlay = ov
        self._ov_canvas = cv

    def _close_overlay(self):
        if self._ov_after is not None:
            try:
                self.after_cancel(self._ov_after)
            except Exception:
                pass
            self._ov_after = None
        if self._overlay is not None:
            try:
                self._overlay.destroy()
            except Exception:
                pass
        self._overlay = None
        self._ov_canvas = None
        self._particles.clear()
        self._ripples.clear()

    def _add_ripple(self, x: int, y: int):
        if self._ripple_var.get():
            self._ripples.append({"x": x, "y": y, "r": 6, "life": 12})

    def _tick_overlay(self):
        if self._ov_canvas is None or self._overlay is None or not self._overlay.winfo_exists():
            self._ov_after = None
            return
        cv = self._ov_canvas
        cv.delete("all")
        sw = cv.winfo_width() or 1280
        sh = cv.winfo_height() or 720
        mode = self._overlay_mode.get()
        target = int(self._density_var.get()) if mode != "off" else 0

        while len(self._particles) < target:
            self._particles.append({
                "x": random.uniform(0, sw),
                "y": random.uniform(-sh, sh),
                "s": random.uniform(2.0, 5.0) if mode == "snow" else random.uniform(10.0, 18.0),
                "v": random.uniform(1.4, 3.6) if mode == "snow" else random.uniform(11.0, 18.0),
                "d": random.uniform(-0.8, 0.8) if mode == "snow" else -2.2,
            })
        if len(self._particles) > target:
            self._particles = self._particles[:target]

        if mode == "snow":
            for p in self._particles:
                p["x"] += p["d"]
                p["y"] += p["v"]
                if p["y"] > sh + 10 or p["x"] < -10 or p["x"] > sw + 10:
                    p["x"] = random.uniform(0, sw)
                    p["y"] = random.uniform(-20, -2)
                r = p["s"] / 2
                cv.create_oval(p["x"] - r, p["y"] - r, p["x"] + r, p["y"] + r, fill="#F1F5F9", outline="")
        elif mode == "rain":
            for p in self._particles:
                p["x"] += p["d"]
                p["y"] += p["v"]
                if p["y"] > sh + 20 or p["x"] < -20:
                    p["x"] = random.uniform(0, sw + 120)
                    p["y"] = random.uniform(-40, -5)
                cv.create_line(p["x"], p["y"], p["x"] + p["d"] * 1.6, p["y"] + p["s"], fill="#7DD3FC", width=1)

        alive = []
        for rp in self._ripples:
            r = rp["r"]
            col = self.app.theme.get("accent", "#2563EB")
            cv.create_oval(rp["x"] - r, rp["y"] - r, rp["x"] + r, rp["y"] + r, outline=col, width=2)
            rp["r"] += 4
            rp["life"] -= 1
            if rp["life"] > 0:
                alive.append(rp)
        self._ripples = alive

        self._ov_after = self.after(30, self._tick_overlay)

    def _refresh_ov_buttons(self):
        t = self.app.theme
        cur = self._overlay_mode.get()
        for mid, b in self.ov_btns.items():
            if mid == cur:
                b.configure(bg=t["accent"], fg=t["btn_fg"], highlightbackground=t["accent"])
            else:
                b.configure(bg=t["bg"], fg=t["fg"], highlightbackground=t["border"])

    def stop(self):
        self._hook_stop.set()
        self._close_overlay()

    def apply_lang(self, lang: str):
        self.sound_title.config(text=ui_t("fx_sound_title", lang))
        self.chk_key.config(text=ui_t("fx_key_sound", lang))
        self.chk_mouse.config(text=ui_t("fx_mouse_sound", lang))
        self.style_lbl.config(text=ui_t("fx_style", lang))
        self.vol_lbl.config(text=ui_t("fx_vol", lang))
        self.ov_title.config(text=ui_t("fx_ov_title", lang))
        self.ov_btns["snow"].config(text=ui_t("fx_snow", lang))
        self.ov_btns["rain"].config(text=ui_t("fx_rain", lang))
        self.chk_ripple.config(text=ui_t("fx_ripple", lang))
        self.dens_lbl.config(text=ui_t("fx_density", lang))
        self.hint_lbl.config(text=ui_t("fx_hint", lang))

    def apply_theme(self, t: dict):
        self.configure(bg=t["bg"])
        for card in (self.sound_card, self.ov_card):
            card.configure(bg=t["surface"], highlightbackground=t["border"])
        for row in (self.style_row, self.vol_row, self.ov_row, self.dens_row):
            row.configure(bg=t["surface"])
        for lbl in (self.sound_title, self.ov_title, self.style_lbl, self.vol_lbl, self.dens_lbl):
            lbl.configure(bg=t["surface"], fg=t["fg"])
        self.hint_lbl.configure(bg=t["bg"], fg=t["muted"])
        for chk in (self.chk_key, self.chk_mouse, self.chk_ripple):
            chk.configure(
                bg=t["surface"], fg=t["fg"],
                activebackground=t["surface"], activeforeground=t["fg"],
                selectcolor=t["bg"],
            )
        for sc in (self.vol_scale, self.dens_scale):
            sc.configure(bg=t["surface"], troughcolor=t["bg"], activebackground=t["accent"])
        for b in self.ov_btns.values():
            b.configure(highlightthickness=1, activebackground=t["accent_soft"])
        self._refresh_ov_buttons()
        self.apply_lang(getattr(self.app, "lang", "ru"))

# ---------- Локализация интерфейса (ru / en) ----------

UI_TEXT = {
    "ru": {
        "search_hint": "Начните вводить название утилиты...",
        "search_empty": "Ничего не найдено",
        "view_translator": "Быстрый переводчик",
        "view_clicker": "Быстрый кликер",
        "view_fastai": "FastAI",
        "view_notes": "Быстрые заметки",
        "view_clipboard": "Быстрый буфер",
        "view_media": "Быстрый плеер",
        "view_browser": "Быстрый браузер",
        "view_blocker": "Быстрый блокер",
        "view_fastchat": "Быстрый чат",
                "view_effects": "Быстрые эффекты",
        "fx_sound_title": "Звуки клавиш и мыши",
        "fx_key_sound": "Звук нажатия клавиш",
        "fx_mouse_sound": "Звук клика мыши",
        "fx_style": "Стиль:",
        "fx_vol": "Громкость:",
        "fx_ov_title": "Эффекты поверх экрана",
        "fx_snow": "Снег",
        "fx_rain": "Дождь",
        "fx_ripple": "Круги при клике мыши",
        "fx_density": "Плотность:",
        "fx_hint": "Оверлей прозрачен для кликов — можно работать и играть.",
        "fc_title": "Telegram (локальный модуль)",
        "fc_setup": "Настроить аккаунты",
        "fc_refresh": "↻",
        "fc_acc_lbl": "Аккаунт:",
        "fc_to_lbl": "Кому (@username, контакт или группа):",
        "fc_msg_lbl": "Сообщение:",
        "fc_send": "Отправить",
        "fc_missing": "Файл fastchatlocal.py не найден рядом с программой.",
        "fc_on": "Подключён",
        "fc_off": "Не подключён",
        "view_settings": "Настройки",
        "bl_status_on": "🔔 Уведомления: ВКЛ",
        "bl_status_off": "🔕 Уведомления: ВЫКЛ",
        "bl_btn_mute": "Отключить все",
        "bl_btn_unmute": "Включить все",
        "bl_hint": "Программы работают в фоне — скрыты только всплывающие баннеры Windows.",
        "bl_timer": "Таймер:",
        "bl_apps": "Отдельные программы:",
        "bl_apps_empty": "Нет программ с уведомлениями.",
        "bl_app_on": "ON",
        "bl_app_muted": "OFF",
        # Settings
        "set_title": "Настройки приложения",
        "set_theme": "Тема:",
        "set_light": "Светлая (FsF)",
        "set_dark": "Тёмная (FsF)",
        "set_lang": "Язык:",
        "set_auto_tr": "Автоперевод сразу при вводе текста",
        "set_topmost": "Держать окно поверх других программ",
        "set_alpha": "Прозрачность:",
        "set_ai_title": "Ключи FastAI (выбор провайдера)",
        "set_ai_supported": "Поддержка: Gemini, Groq, OpenAI, DeepSeek, OpenRouter",
        "set_ai_empty": "Ключей пока нет — добавь ниже или через /key в FastAI.",
        "set_ai_active": "● активен",
        "set_ai_select": "Выбрать",
        "set_local_lbl": "Локальная (Ollama):",
        "set_info_lines": (
            "• Ctrl + Alt + T — открыть «Быстрый переводчик»",
            "• Ctrl + Alt + C — перевести выделенный текст",
            "• Ctrl + Alt + A — открыть «FastAI» из любой программы",
            "• RAlt — включить (ON) / выключить (OFF) «Быстрый кликер»",
        ),
        # FastAI
        "ai_cloud": "Облако (API)",
        "ai_local": "Локальный (Ollama)",
        "ai_clear": "Очистить",
        "ai_stop": "Стоп",
        "ai_photo": "📎 Фото",
        "ai_shot": "📋 Скрин",
        "ai_hint_paste": "Ctrl+V вставит скрин",
        "ai_setup_open": "1. Открыть сайт для ключа (Gemini)",
        "ai_setup_act": "Активировать",
        # Browser
        "br_go": "Перейти",
        "br_search": "Поиск:",
        "br_mini": "Открывать в мини-окне",
        "br_bm": "Закладки:",
        "br_bm_add": "+ Добавить",
        "br_recent": "Недавние:",
        "br_hint": "Введите сайт (youtube.com) или любой запрос.",
    },
    "en": {
        "search_hint": "Start typing a tool name...",
        "search_empty": "Nothing found",
        "view_translator": "Fast Translater",
        "view_clicker": "Fast Clicker",
        "view_fastai": "FastAI",
        "view_notes": "Fast Notes",
        "view_clipboard": "Fast Clipboard",
        "view_media": "Fast Media",
        "view_browser": "Fast Browser",
        "view_blocker": "Fast Blocker",
        "view_fastchat": "Fast Chat",
                "view_effects": "Fast Effects",
        "fx_sound_title": "Keyboard & mouse sounds",
        "fx_key_sound": "Keypress sound",
        "fx_mouse_sound": "Mouse click sound",
        "fx_style": "Style:",
        "fx_vol": "Volume:",
        "fx_ov_title": "Screen overlay effects",
        "fx_snow": "Snow",
        "fx_rain": "Rain",
        "fx_ripple": "Click ripple rings",
        "fx_density": "Density:",
        "fx_hint": "Overlay is click-through and won't block your mouse.",
        "fc_title": "Telegram (local module)",
        "fc_setup": "Setup accounts",
        "fc_refresh": "↻",
        "fc_acc_lbl": "Account:",
        "fc_to_lbl": "To (@username, contact or group):",
        "fc_msg_lbl": "Message:",
        "fc_send": "Send",
        "fc_missing": "fastchatlocal.py was not found next to the app.",
        "fc_on": "Connected",
        "fc_off": "Not connected",
        "view_settings": "Settings",
        "bl_status_on": "🔔 Alerts: ON",
        "bl_status_off": "🔕 Alerts: OFF",
        "bl_btn_mute": "Mute all",
        "bl_btn_unmute": "Unmute all",
        "bl_hint": "Apps keep running in the background — only Windows popups are hidden.",
        "bl_timer": "Timer:",
        "bl_apps": "Individual apps:",
        "bl_apps_empty": "No notifying apps found.",
        "bl_app_on": "ON",
        "bl_app_muted": "OFF",
        # Settings
        "set_title": "Application Settings",
        "set_theme": "Theme:",
        "set_light": "Light (FsF)",
        "set_dark": "Dark (FsF)",
        "set_lang": "Language:",
        "set_auto_tr": "Auto-translate as you type",
        "set_topmost": "Keep window always on top",
        "set_alpha": "Opacity:",
        "set_ai_title": "FastAI API Keys (provider selector)",
        "set_ai_supported": "Supported: Gemini, Groq, OpenAI, DeepSeek, OpenRouter",
        "set_ai_empty": "No keys yet — add one below or via /key in FastAI.",
        "set_ai_active": "● active",
        "set_ai_select": "Select",
        "set_local_lbl": "Local (Ollama):",
        "set_info_lines": (
            "• Ctrl + Alt + T — open Fast Translater",
            "• Ctrl + Alt + C — translate selected text",
            "• Ctrl + Alt + A — open FastAI from any app",
            "• RAlt — toggle Fast Clicker ON / OFF",
        ),
        # FastAI
        "ai_cloud": "Cloud (API)",
        "ai_local": "Local (Ollama)",
        "ai_clear": "Clear",
        "ai_stop": "Stop",
        "ai_photo": "📎 Photo",
        "ai_shot": "📋 Shot",
        "ai_hint_paste": "Ctrl+V pastes shot",
        "ai_setup_open": "1. Open key page (Gemini)",
        "ai_setup_act": "Activate",
        # Browser
        "br_go": "Go",
        "br_search": "Search:",
        "br_mini": "Open in mini-window",
        "br_bm": "Bookmarks:",
        "br_bm_add": "+ Add",
        "br_recent": "Recent:",
        "br_hint": "Enter a website (youtube.com) or any search query.",
    },
}


def ui_t(key: str, lang: str = "ru"):
    return UI_TEXT.get(lang, UI_TEXT["ru"]).get(key, UI_TEXT["ru"].get(key, key))


# ---------- Реестр утилит (правило имён: Быстрый/Fast) ----------

# ---------- Модуль 10: Быстрый чат (Fast Chat) ----------

class FastChatModule(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app

        self.card = tk.Frame(self, bd=1, relief="solid")
        self.card.pack(fill="x", padx=8, pady=(8, 6))

        top = tk.Frame(self.card)
        top.pack(fill="x", padx=8, pady=(6, 4))
        self.title_lbl = tk.Label(top, text=ui_t("fc_title", app.lang), font=("Segoe UI", 9, "bold"), anchor="w")
        self.title_lbl.pack(side="left", fill="x", expand=True)
        self.refresh_btn = tk.Button(top, text="↻", relief="flat", width=3, command=self.refresh_state, cursor="hand2")
        self.refresh_btn.pack(side="right", padx=(4, 0))
        self.setup_btn = tk.Button(top, text=ui_t("fc_setup", app.lang), relief="flat", command=self._open_setup, cursor="hand2", font=("Segoe UI", 8))
        self.setup_btn.pack(side="right")

        self.status_lbl = tk.Label(self.card, text="", font=("Segoe UI", 8), anchor="w", justify="left", wraplength=440)
        self.status_lbl.pack(fill="x", padx=8, pady=(0, 6))

        form = tk.Frame(self, bd=1, relief="solid")
        form.pack(fill="both", expand=True, padx=8, pady=(0, 8))
        self.form_card = form

        acc_row = tk.Frame(form)
        acc_row.pack(fill="x", padx=8, pady=(8, 4))
        self.acc_lbl = tk.Label(acc_row, text=ui_t("fc_acc_lbl", app.lang), font=("Segoe UI", 9))
        self.acc_lbl.pack(side="left")
        self.acc_var = tk.StringVar(value="1")
        self.acc_box = ttk.Combobox(acc_row, textvariable=self.acc_var, values=["1", "2"], width=4, state="readonly")
        self.acc_box.pack(side="left", padx=6)

        self.to_lbl = tk.Label(form, text=ui_t("fc_to_lbl", app.lang), font=("Segoe UI", 9), anchor="w")
        self.to_lbl.pack(fill="x", padx=8, pady=(2, 2))
        self.to_var = tk.StringVar()
        self.to_entry = tk.Entry(form, textvariable=self.to_var, relief="solid", bd=1, font=("Segoe UI", 9))
        self.to_entry.pack(fill="x", padx=8)

        self.msg_lbl = tk.Label(form, text=ui_t("fc_msg_lbl", app.lang), font=("Segoe UI", 9), anchor="w")
        self.msg_lbl.pack(fill="x", padx=8, pady=(6, 2))
        self.msg_text = tk.Text(form, height=4, wrap="word", relief="solid", bd=1, font=("Segoe UI", 9))
        self.msg_text.pack(fill="both", expand=True, padx=8)

        self.send_btn = tk.Button(form, text=ui_t("fc_send", app.lang), relief="flat", command=self._send, cursor="hand2", font=("Segoe UI", 9, "bold"))
        self.send_btn.pack(fill="x", padx=8, pady=8)

        self.result_lbl = tk.Label(form, text="", font=("Segoe UI", 8), anchor="w", justify="left", wraplength=440)
        self.result_lbl.pack(fill="x", padx=8, pady=(0, 6))

        self.refresh_state()

    def _open_setup(self):
        _ok, msg = open_fastchat_local_setup()
        self.result_lbl.config(text=msg)

    def _send(self):
        target = self.to_var.get().strip()
        body = self.msg_text.get("1.0", "end").strip()
        ok, msg = send_tg_local_with_confirm(self.app.root, self.acc_var.get(), target, body)
        self.result_lbl.config(text=msg)
        if ok:
            self.msg_text.delete("1.0", "end")

    def refresh_state(self):
        mod, _err = _load_fastchat_local()
        lang = self.app.lang
        if mod is None:
            self.status_lbl.config(text=ui_t("fc_missing", lang), fg="#B54A4A")
            return
        try:
            a1 = ui_t("fc_on", lang) if mod.get_account_status("1") else ui_t("fc_off", lang)
            a2 = ui_t("fc_on", lang) if mod.get_account_status("2") else ui_t("fc_off", lang)
            tel = "OK" if mod.is_telethon_available() else "нет telethon"
            self.status_lbl.config(text=f"1: {a1}  |  2: {a2}  |  telethon: {tel}", fg=self.app.theme["fg"])
        except Exception as exc:
            self.status_lbl.config(text=str(exc), fg="#B54A4A")

    def apply_lang(self, lang):
        self.title_lbl.config(text=ui_t("fc_title", lang))
        self.setup_btn.config(text=ui_t("fc_setup", lang))
        self.acc_lbl.config(text=ui_t("fc_acc_lbl", lang))
        self.to_lbl.config(text=ui_t("fc_to_lbl", lang))
        self.msg_lbl.config(text=ui_t("fc_msg_lbl", lang))
        self.send_btn.config(text=ui_t("fc_send", lang))
        self.refresh_state()

    def apply_theme(self, t):
        self.configure(bg=t["bg"])
        self.card.configure(bg=t["surface"], highlightbackground=t["border"], highlightthickness=0)
        self.form_card.configure(bg=t["surface"], highlightbackground=t["border"], highlightthickness=0)
        for w in (self.title_lbl, self.status_lbl, self.acc_lbl, self.to_lbl, self.msg_lbl, self.result_lbl):
            w.configure(bg=t["surface"], fg=t["fg"])
        for f in (self.title_lbl.master, self.acc_lbl.master):
            f.configure(bg=t["surface"])
        self.refresh_btn.configure(bg=t["surface_alt"], fg=t["fg"])
        self.setup_btn.configure(bg=t["surface_alt"], fg=t["fg"])
        self.send_btn.configure(bg=t["accent"], fg="#FFFFFF")
        self.to_entry.configure(bg=t["bg"], fg=t["fg"], insertbackground=t["fg"])
        self.msg_text.configure(bg=t["bg"], fg=t["fg"], insertbackground=t["fg"])
        self.refresh_state()


TOOLS_META = [
    {
        "id": "fastai",
        "title": "FastAI",
        "title_en": "FastAI",
        "subtitle": "5 чатов · /help · /export",
        "subtitle_en": "5 chats · /help · /export",
        "keywords": "ии ai fastai мини быстрый помощник перевод определение объясни команды help export chat",
        "pinned": True,
    },
    {
        "id": "translator",
        "title": "Быстрый переводчик",
        "title_en": "Fast Translater",
        "subtitle": "Fast Translater · Ctrl+Alt+T / C",
        "subtitle_en": "Ctrl+Alt+T / C · 16 langs",
        "keywords": "перевод быстрый translate языки текст deepl fast история",
    },
    {
        "id": "clicker",
        "title": "Быстрый кликер",
        "title_en": "Fast Clicker",
        "subtitle": "Fast Clicker · профили и запись",
        "subtitle_en": "Profiles & macro record",
        "keywords": "кликер быстрый clicker макрос комбо клавиши запись профиль fast",
    },
    {
        "id": "notes",
        "title": "Быстрые заметки",
        "title_en": "Fast Notes",
        "subtitle": "Fast Notes · стикеры",
        "subtitle_en": "Quick sticky notes",
        "keywords": "заметки стикеры notes быстрые список",
    },
    {
        "id": "clipboard",
        "title": "Быстрый буфер",
        "title_en": "Fast Clipboard",
        "subtitle": "Fast Clipboard · история",
        "subtitle_en": "Copy history",
        "keywords": "буфер история копирование clipboard",
    },
    {
        "id": "media",
        "title": "Быстрый плеер",
        "title_en": "Fast Media",
        "subtitle": "Fast Media · локальные файлы",
        "subtitle_en": "Local music & video",
        "keywords": "музыка видео плеер media music video local",
    },
    {
        "id": "browser",
        "title": "Быстрый браузер",
        "title_en": "Fast Browser",
        "subtitle": "Fast Browser · поиск и сайты",
        "subtitle_en": "Search & mini-window",
        "keywords": "браузер поиск ссылки сайты browser google yandex youtube fast",
    },
    {
        "id": "blocker",
        "title": "Быстрый блокер",
        "title_en": "Fast Blocker",
        "subtitle": "Fast Blocker · тишина и таймер",
        "subtitle_en": "Mute notifications & timer",
        "keywords": "блокер уведомления тишина silence mute discord telegram notifications blocker fast",
    },
    {
        "id": "fastchat",
        "title": "Быстрый чат",
        "title_en": "Fast Chat",
        "subtitle": "Fast Chat · Telegram (локально)",
        "subtitle_en": "Telegram local messaging",
        "keywords": "чат общение телеграм сообщения send telegram chat fast",
    },

        {
        "id": "effects",
        "title": "Быстрые эффекты",
        "title_en": "Fast Effects",
        "subtitle": "Fast Effects · звуки, снег, дождь",
        "subtitle_en": "Sounds, snow, rain & ripples",
        "keywords": "эффекты звуки клавиши клик снег дождь круги effects sounds rain snow fast",
    },
]


# ---------- Главное окно FastFirst Universal ----------

class FastFirstApp:
    def __init__(self):
        self.config = load_config()
        self.theme_key = self.config["window"].get("theme", "light")
        self.theme = THEMES[self.theme_key]
        self.lang = self.config["window"].get("lang", "ru")
        if self.lang not in ("ru", "en"):
            self.lang = "ru"

        self.root = tk.Tk()
        self.root._fasyfio_app = self
        self.root.title(APP_FULL_NAME)
        self.root.geometry(self.config["window"].get("geometry", "510x380+240+180"))
        self.root.minsize(285, 265)

        self.topmost = bool(self.config["window"].get("topmost", True))
        self.alpha = float(self.config["window"].get("alpha", 0.98))
        self.root.attributes("-topmost", self.topmost)
        self.root.attributes("-alpha", self.alpha)

        self._window_focused = False
        self._hotkey_stop = threading.Event()
        self._current_view = None
        self._previous_tool = "translator"
        self._search_open = False
        self._menu_open = False

        icon = get_app_icon_path()
        if icon:
            try:
                self.root.iconbitmap(icon)
            except tk.TclError:
                pass

        self.style = ttk.Style(self.root)
        try:
            self.style.theme_use("clam")
        except tk.TclError:
            pass

        self._build_shell()

        self.modules = {
            "translator": TranslatorModule(self.body, self),
            "clicker": ClickerModule(self.body, self),
            "fastai": FastAIModule(self.body, self),
            "notes": NotesModule(self.body, self),
            "clipboard": ClipboardModule(self.body, self),
            "media": MediaModule(self.body, self),
            "browser": BrowserModule(self.body, self),
            "blocker": BlockerModule(self.body, self),
            "fastchat": FastChatModule(self.body, self),
            "effects": EffectsModule(self.body, self),
            "settings": SettingsModule(self.body, self),
        }

        self.apply_theme()

        initial_tool = self.config["window"].get("last_tool", "fastai")
        if not get_active_ai_key(self.config) and not self.config.get("fastai", {}).get("chat_log_api"):
            initial_tool = "fastai"
        if initial_tool not in ("translator", "clicker", "fastai"):
            initial_tool = "translator"
        self.open_view(initial_tool)

        if sys.platform == "win32":
            self._start_global_hotkeys()

        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.root.bind("<Configure>", self._on_resize)
        self.root.bind("<FocusIn>", lambda _e: self._set_focus_flag(True))
        self.root.bind("<FocusOut>", lambda _e: self._set_focus_flag(False))
        self.root.bind_all("<MouseWheel>", self._on_global_mousewheel)

    def _build_shell(self):
        self.header = tk.Frame(self.root, padx=10, pady=6)
        self.header.pack(side="top", fill="x")

        self.brand_label = tk.Label(self.header, text=APP_FULL_NAME, font=("Segoe UI", 10, "bold"), cursor="hand2")
        self.brand_label.pack(side="left")
        self.brand_label.bind("<Button-1>", lambda _e: self.open_view(self._previous_tool))

        self.settings_btn = tk.Button(
            self.header, text="⚙", command=self.toggle_settings,
            relief="flat", width=3, pady=1, font=("Segoe UI Symbol", 11), cursor="hand2",
        )
        self.settings_btn.pack(side="right")

        self.search_btn = tk.Button(
            self.header, text="🔍", command=self.toggle_search,
            relief="flat", width=3, pady=1, font=("Segoe UI Symbol", 10), cursor="hand2",
        )
        self.search_btn.pack(side="right", padx=(0, 3))

        self.ai_btn = tk.Button(
            self.header, text="✦", command=self.toggle_fastai,
            relief="flat", width=3, pady=1, font=("Segoe UI Symbol", 11), cursor="hand2",
        )
        self.ai_btn.pack(side="right", padx=(0, 3))

        self.header_sep = tk.Frame(self.root, height=1)
        self.header_sep.pack(side="top", fill="x")

        self.nav_bar = tk.Frame(self.root, padx=8, pady=4)
        self.nav_bar.pack(side="top", fill="x")

        self.menu_btn = tk.Button(
            self.nav_bar, text="≡", command=self.toggle_menu,
            relief="flat", width=3, pady=0, font=("Segoe UI", 12, "bold"), cursor="hand2",
        )
        self.menu_btn.pack(side="left")

        self.current_tool_lbl = tk.Label(self.nav_bar, text="Быстрый переводчик", font=("Segoe UI", 9, "bold"), anchor="w")
        self.current_tool_lbl.pack(side="left", padx=(8, 0))

        self.clicker_dot_btn = tk.Button(
            self.nav_bar, text="● OFF", command=lambda: self.modules["clicker"].toggle_active(),
            relief="flat", padx=7, pady=1, font=("Segoe UI", 7, "bold"), cursor="hand2",
        )
        self.clicker_dot_btn.pack(side="right")

        self.search_bar = tk.Frame(self.root, padx=10, pady=6)
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *_: self._refresh_menu_list())
        self.search_entry = tk.Entry(self.search_bar, textvariable=self.search_var, relief="flat", font=("Segoe UI", 9))
        self.search_entry.pack(side="left", fill="x", expand=True, ipady=3)
        self.search_entry.bind("<Escape>", lambda _e: self.close_overlays())

        self.search_close_btn = tk.Button(
            self.search_bar, text="✕", command=self.close_overlays,
            relief="flat", padx=6, pady=1, font=("Segoe UI", 9), cursor="hand2",
        )
        self.search_close_btn.pack(side="right", padx=(6, 0))

        self.nav_sep = tk.Frame(self.root, height=1)
        self.nav_sep.pack(side="top", fill="x")

        self.menu_panel = tk.Frame(self.root)
        self.menu_canvas = tk.Canvas(self.menu_panel, highlightthickness=0, bd=0)
        self.menu_canvas.pack(fill="both", expand=True)
        self.menu_inner = tk.Frame(self.menu_canvas, padx=10, pady=8)
        self.menu_win = self.menu_canvas.create_window((0, 0), window=self.menu_inner, anchor="nw")
        self.menu_canvas.bind("<Configure>", lambda e: self.menu_canvas.itemconfigure(self.menu_win, width=e.width))
        self.menu_inner.bind("<Configure>", lambda _e: self.menu_canvas.configure(scrollregion=self.menu_canvas.bbox("all")))
        self.body = tk.Frame(self.root)
        self.body.pack(side="top", fill="both", expand=True)

    def _refresh_menu_list(self):
        for child in self.menu_inner.winfo_children():
            child.destroy()

        t = self.theme
        self.menu_canvas.configure(bg=t["bg"])
        self.menu_inner.configure(bg=t["bg"])
        query = self.search_var.get().strip().lower()

        if self._search_open and not query:
            tk.Label(
                self.menu_inner, text=ui_t("search_hint", self.lang),
                bg=t["bg"], fg=t["muted"], font=("Segoe UI", 9), pady=18,
            ).pack(fill="x")
            return

        matches = [
            item for item in TOOLS_META
            if not query
            or query in item["title"].lower()
            or query in item.get("title_en", "").lower()
            or query in item["subtitle"].lower()
            or query in item.get("subtitle_en", "").lower()
            or query in item["keywords"].lower()
        ]
        if not matches:
            tk.Label(
                self.menu_inner, text=ui_t("search_empty", self.lang),
                bg=t["bg"], fg=t["muted"], font=("Segoe UI", 9), pady=18,
            ).pack(fill="x")
            return

        for item in matches:
            is_active = item["id"] == self._current_view
            is_pinned = bool(item.get("pinned"))
            card_bg = t["accent_soft"] if is_active else t["surface"]
            card_border = t["accent"] if is_active else t["border"]
            parent_frame = self.menu_inner
            if is_pinned:
                zone_bg = "#DCE3EA" if self.theme_key == "light" else "#181E26"
                zone = tk.Frame(self.menu_inner, bg=zone_bg, padx=6, pady=6)
                zone.pack(fill="x", pady=(0, 6))
                parent_frame = zone
            row = tk.Frame(
                parent_frame,
                bg=card_bg,
                padx=11, pady=7, cursor="hand2",
                highlightthickness=1,
                highlightbackground=card_border,
            )
            row.pack(fill="x", pady=(0, 0 if is_pinned else 5))
            m_title = item.get("title_en", item["title"]) if self.lang == "en" else item["title"]
            m_sub = item.get("subtitle_en", item["subtitle"]) if self.lang == "en" else item["subtitle"]
            title = tk.Label(row, text=m_title, bg=row["bg"], fg=t["fg"], font=("Segoe UI", 9, "bold"), anchor="w", cursor="hand2")
            title.pack(fill="x")
            sub = tk.Label(row, text=m_sub, bg=row["bg"], fg=t["muted"], font=("Segoe UI", 7), anchor="w", cursor="hand2")
            sub.pack(fill="x")
            tid = item["id"]
            for w in (row, title, sub):
                w.bind("<Button-1>", lambda _e, tool_id=tid: self.open_view(tool_id))
        self.menu_canvas.yview_moveto(0)

    def toggle_menu(self):
        if self._menu_open and not self._search_open:
            self.close_overlays()
            return
        self._menu_open = True
        self._search_open = False
        self.search_bar.pack_forget()
        self.search_var.set("")
        self.body.pack_forget()
        self._refresh_menu_list()
        self.menu_panel.pack(side="top", fill="both", expand=True)

    def toggle_search(self):
        if self._search_open:
            self.close_overlays()
            return
        self._search_open = True
        self._menu_open = True
        self.search_var.set("")
        self.body.pack_forget()
        self.search_bar.pack(before=self.nav_sep, side="top", fill="x")
        self._refresh_menu_list()
        self.menu_panel.pack(side="top", fill="both", expand=True)
        self.search_entry.focus_set()

    def close_overlays(self):
        self._menu_open = False
        self._search_open = False
        self.search_bar.pack_forget()
        self.menu_panel.pack_forget()
        self.body.pack(side="top", fill="both", expand=True)

    def toggle_fastai(self):
        if self._current_view == "fastai":
            self.open_view("translator")
        else:
            self.open_view("fastai")

    def toggle_settings(self):
        if self._current_view == "settings":
            self.open_view(self._previous_tool)
        else:
            self.open_view("settings")

    def open_view(self, view_id: str):
        if view_id not in self.modules:
            return
        self.close_overlays()
        if self._current_view is not None:
            self.modules[self._current_view].pack_forget()
        if view_id in ("translator", "clicker", "fastai", "notes", "clipboard", "media", "browser", "blocker", "fastchat"):
            self._previous_tool = view_id
            self.config["window"]["last_tool"] = view_id

        self._current_view = view_id
        self.modules[view_id].pack(fill="both", expand=True)

        self.current_tool_lbl.config(text=ui_t(f"view_{view_id}", self.lang))
        self._update_header_active_icons()

        if view_id == "translator":
            self.root.after(10, self.modules["translator"].focus_input)
        elif view_id == "fastai":
            self.root.after(10, self.modules["fastai"].focus_input)

    def _update_header_active_icons(self):
        t = self.theme
        self.settings_btn.configure(
            bg=t["accent_soft"] if self._current_view == "settings" else t["header"],
            fg=t["accent"] if self._current_view == "settings" else t["fg"],
        )
        self.ai_btn.configure(
            bg=t["accent_soft"] if self._current_view == "fastai" else t["header"],
            fg=t["accent"] if self._current_view == "fastai" else t["fg"],
        )

    def update_clicker_indicator(self, active: bool):
        t = self.theme
        if active:
            self.clicker_dot_btn.configure(text="● ON", bg=t["accent_soft"], fg=t["result_fg"])
        else:
            self.clicker_dot_btn.configure(text="● OFF", bg=t["off_bg"], fg=t["off_fg"])

    def set_theme(self, theme_key: str):
        if theme_key not in THEMES:
            return
        self.theme_key = theme_key
        self.theme = THEMES[theme_key]
        self.config["window"]["theme"] = theme_key
        save_config(self.config)
        self.apply_theme()

    def set_lang(self, lang_code: str):
        if lang_code not in ("ru", "en"):
            return
        self.lang = lang_code
        self.config.setdefault("window", {})["lang"] = lang_code
        save_config(self.config)
        self.apply_lang()

    def apply_lang(self):
        for mod in self.modules.values():
            if hasattr(mod, "apply_lang"):
                mod.apply_lang(self.lang)
        if self._current_view:
            self.current_tool_lbl.config(text=ui_t(f"view_{self._current_view}", self.lang))
        if self._menu_open:
            self._refresh_menu_list()

    def apply_theme(self):
        t = self.theme
        self.root.configure(bg=t["bg"])
        self.style.configure(
            "FsF.TCombobox",
            fieldbackground=t["surface"],
            background=t["surface"],
            foreground=t["fg"],
            arrowcolor=t["fg"],
            bordercolor=t["border"],
            lightcolor=t["border"],
            darkcolor=t["border"],
            padding=3,
        )
        self.style.map(
            "FsF.TCombobox",
            fieldbackground=[("readonly", t["surface"])],
            selectbackground=[("readonly", t["surface"])],
            selectforeground=[("readonly", t["fg"])],
        )

        self.header.configure(bg=t["header"])
        self.brand_label.configure(bg=t["header"], fg=t["fg"])
        self.search_btn.configure(bg=t["header"], fg=t["fg"], activebackground=t["border"])
        self.ai_btn.configure(activebackground=t["border"])
        self.settings_btn.configure(activebackground=t["border"])
        self._update_header_active_icons()
        self.header_sep.configure(bg=t["border"])

        self.nav_bar.configure(bg=t["bg"])
        self.menu_btn.configure(
            bg=t["surface"], fg=t["fg"], activebackground=t["accent_soft"],
            highlightthickness=1, highlightbackground=t["border"],
        )
        self.current_tool_lbl.configure(bg=t["bg"], fg=t["fg"])
        self.nav_sep.configure(bg=t["border"])

        self.search_bar.configure(bg=t["surface"])
        self.search_entry.configure(
            bg=t["bg"], fg=t["fg"], insertbackground=t["fg"],
            highlightthickness=1, highlightbackground=t["accent"],
        )
        self.search_close_btn.configure(bg=t["surface"], fg=t["muted"], activebackground=t["border"])

        self.menu_panel.configure(bg=t["bg"], highlightthickness=0)
        self.body.configure(bg=t["bg"])

        for mod in self.modules.values():
            mod.apply_theme(t)

        self.update_clicker_indicator(self.modules["clicker"].active)
        if self._menu_open:
            self._refresh_menu_list()

    def set_topmost(self, value: bool):
        self.topmost = bool(value)
        self.root.attributes("-topmost", self.topmost)
        if "settings" in self.modules:
            self.modules["settings"].topmost_var.set(self.topmost)
        self.config["window"]["topmost"] = self.topmost
        save_config(self.config)

    def set_alpha(self, value: float):
        self.alpha = max(0.55, min(1.0, float(value)))
        self.root.attributes("-alpha", self.alpha)
        self.config["window"]["alpha"] = round(self.alpha, 2)
        save_config(self.config)

    def _set_focus_flag(self, focused: bool):
        self._window_focused = focused

    def is_window_focused(self) -> bool:
        try:
            return self.root.focus_displayof() is not None or self._window_focused
        except Exception:
            return self._window_focused

    def minimize_window(self):
        self.root.iconify()

    def bring_to_translator(self):
        def _show():
            self.root.deiconify()
            self.root.state("normal")
            if self.topmost:
                self.root.attributes("-topmost", True)
            self.root.lift()
            self.root.focus_force()
            self.open_view("translator")
            self.modules["translator"].focus_input()

        self.root.after(0, _show)

    def bring_to_fastai(self):
        def _show():
            self.root.deiconify()
            self.root.state("normal")
            if self.topmost:
                self.root.attributes("-topmost", True)
            self.root.lift()
            self.root.focus_force()
            self.open_view("fastai")
            self.modules["fastai"].focus_input()

        self.root.after(0, _show)

    def _capture_selection_and_translate(self):
        """Копирует выделенный текст из активной программы (Ctrl+Alt+C) и сразу переводит его."""
        # Отпускаем Alt, затем эмулируем Ctrl+C
        send_key(VK_MENU, key_up=True)
        time.sleep(0.06)
        send_key(VK_CONTROL, key_up=False)
        time.sleep(0.02)
        send_key(VK_C, key_up=False)
        time.sleep(0.03)
        send_key(VK_C, key_up=True)
        time.sleep(0.02)
        send_key(VK_CONTROL, key_up=True)
        time.sleep(0.14)

        def _read_and_go():
            self.root.deiconify()
            self.root.state("normal")
            if self.topmost:
                self.root.attributes("-topmost", True)
            self.root.lift()
            self.root.focus_force()
            self.open_view("translator")
            try:
                clip = self.root.clipboard_get().strip()
            except tk.TclError:
                clip = ""
            if clip:
                self.modules["translator"].translate_external_text(clip)

        self.root.after(0, _read_and_go)

    def _start_global_hotkeys(self):
        def _listen():
            reg_t = user32.RegisterHotKey(None, HOTKEY_TRANSLATE_ID, MOD_CONTROL | MOD_ALT, ord("T"))
            reg_c = user32.RegisterHotKey(None, HOTKEY_TRANSLATE_SEL_ID, MOD_CONTROL | MOD_ALT, ord("C"))
            reg_a = user32.RegisterHotKey(None, HOTKEY_FASTAI_ID, MOD_CONTROL | MOD_ALT, ord("A"))
            reg_v = user32.RegisterHotKey(None, HOTKEY_TRANSLATE_CLIP_ID, MOD_CONTROL | MOD_ALT, ord("V"))
            if not reg_t and not reg_c and not reg_a and not reg_v:
                return
            msg = wintypes.MSG()
            try:
                while not self._hotkey_stop.is_set():
                    res = user32.PeekMessageW(ctypes.byref(msg), None, 0, 0, 1)
                    if res:
                        if msg.message == WM_HOTKEY:
                            if msg.wParam == HOTKEY_TRANSLATE_ID:
                                self.bring_to_translator()
                            elif msg.wParam == HOTKEY_TRANSLATE_SEL_ID:
                                threading.Thread(
                                    target=self._capture_selection_and_translate, daemon=True
                                ).start()
                            elif msg.wParam == HOTKEY_FASTAI_ID:
                                self.bring_to_fastai()
                            elif msg.wParam == HOTKEY_TRANSLATE_CLIP_ID:
                                def _tr_clip():
                                    self.root.deiconify()
                                    self.root.lift()
                                    self.open_view("translator")
                                    try:
                                        c = self.root.clipboard_get().strip()
                                    except tk.TclError:
                                        c = ""
                                    if c:
                                        self.modules["translator"].translate_external_text(c)
                                self.root.after(0, _tr_clip)
                    else:
                        self._hotkey_stop.wait(0.08)
            finally:
                if reg_t:
                    user32.UnregisterHotKey(None, HOTKEY_TRANSLATE_ID)
                if reg_c:
                    user32.UnregisterHotKey(None, HOTKEY_TRANSLATE_SEL_ID)
                if reg_a:
                    user32.UnregisterHotKey(None, HOTKEY_FASTAI_ID)
                if reg_v:
                    user32.UnregisterHotKey(None, HOTKEY_TRANSLATE_CLIP_ID)

        threading.Thread(target=_listen, daemon=True).start()

    def _on_resize(self, event):
        if event.widget is not self.root:
            return
        if "translator" in self.modules:
            self.modules["translator"].update_layout(compact=(event.width < 495))

    def _on_global_mousewheel(self, event):
        if self._menu_open and event.delta:
            top_f, bot_f = self.menu_canvas.yview()
            if (bot_f - top_f) < 0.999:
                step = -1 if event.delta > 0 else 1
                self.menu_canvas.yview_scroll(step * 2, "units")
                return "break"
        mod = self.modules.get(self._current_view)
        if mod and hasattr(mod, "handle_mousewheel"):
            if mod.handle_mousewheel(event):
                return "break"
        return None

    def on_close(self):
        self.config["window"]["geometry"] = self.root.geometry()
        save_config(self.config)
        self._hotkey_stop.set()
        if "clicker" in self.modules:
            self.modules["clicker"].stop()
        if "effects" in self.modules:
            self.modules["effects"].stop()
        self.root.destroy()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    FastFirstApp().run()