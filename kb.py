from aiogram.types import (
    ReplyKeyboardMarkup,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    KeyboardButton
)
from pathlib import Path
import os

section = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='Выбрать скрипт', callback_data='select'),
        InlineKeyboardButton(text='Настройки', callback_data='settings')],
    ]
)

def get_scripts():
    res = []
    scripts_dir = Path(__file__).parent / 'scripts'
    for file in scripts_dir.glob('*.py'):
        name = file.name
        res.append([InlineKeyboardButton(text=name, callback_data=f'script_{name}')])
    res.append([InlineKeyboardButton(text='Назад', callback_data='exit')])
    return InlineKeyboardMarkup(inline_keyboard=res)