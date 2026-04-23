import json
import random
import os

_last_index = [-1]
_characters = []


def load_characters(json_path: str = None) -> list:
    """Загружает персонажей из JSON-файла."""
    global _characters
    if json_path is None:
        base = os.path.dirname(os.path.abspath(__file__))
        json_path = os.path.join(base, "characters.json")
    with open(json_path, encoding="utf-8") as f:
        _characters = json.load(f)
    return _characters


def get_random_character() -> dict:
    """Возвращает случайного персонажа, не повторяя предыдущего."""
    if not _characters:
        raise RuntimeError("Персонажи не загружены. Вызови load_characters() сначала.")
    idx = _last_index[0]
    while idx == _last_index[0]:
        idx = random.randint(0, len(_characters) - 1)
    _last_index[0] = idx
    return _characters[idx]


def is_trigger(text: str, phrase: str) -> bool:
    """Проверяет, начинается ли введённый текст с триггерной фразы."""
    return text.strip().lower().startswith(phrase.lower())
