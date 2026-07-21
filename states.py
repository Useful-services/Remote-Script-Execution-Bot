from aiogram.fsm.state import State, StatesGroup


class Select(StatesGroup):
    chosen_script = State()