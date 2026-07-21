from aiogram import Router, F
from aiogram.filters import Command, CommandStart
from aiogram.filters.state import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery
import kb
from states import *
import subprocess
from pathlib import Path

router = Router()

@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(text=f'Начальное состояние', reply_markup=kb.section)

@router.callback_query(StateFilter(None), F.data == "select")
async def select_handler(callback: CallbackQuery):
    await callback.message.answer(text=f'Доступные скрипты:', reply_markup=kb.get_scripts())
    await callback.answer()

@router.callback_query(F.data.startswith('script_'))
async def invoke_script_handler(callback: CallbackQuery):
    script_name = callback.data.split('_', 1)[1]
    script_path = Path(__file__).parent / 'scripts' / script_name

    if not script_path.exists():
        await callback.message.answer('Скрипт не найден.')
        await callback.answer()
        return

    try:
        result = subprocess.run(
            ['python', str(script_path)],
            capture_output=True,
            text=True,
            timeout=30
        )
        output = result.stdout or result.stderr
        await callback.message.answer(f'Скрипт {script_name} выполнен. Вывод:\n{output}')
    except subprocess.TimeoutExpired:
        await callback.message.answer('Скрипт превысил время исполнения.')
    except Exception as e:
        await callback.message.answer(f'При выполнении скрипта возникла ошибка: {e}')

    await callback.message.answer(text=f'Начальное состояние', reply_markup=kb.section)
    await callback.answer()