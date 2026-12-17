# === Stage 2: Проверка полей ===
# Project: HikeBook
import re

def normalize_text(value):
    text = str(value).strip()
    text = re.sub(r"\s+", " ", text)
    text = text.replace("’", "'")
    text = text.replace("–", "-")
    text = text.replace("…", "...")
    text = text.replace("№", "#")
    return text


def normalize_number(value):
    text = str(value).strip().replace(",", ".")
    text = re.sub(r"[^0-9.\-+eE]", "", text)
    try:
        return float(text) if text not in ("", "-", "+") else None
    except ValueError:
        return None


def normalize_difficulty(value):
    text = str(value).strip().lower()
    mapping = {
        "easy": "easy",
        "легко": "easy",
        "средний": "medium",
        "medium": "medium",
        "сложный": "hard",
        "hard": "hard",
        "difficult": "hard",
    }
    if text in mapping:
        return mapping[text]
    return None


def validate_hike(data):
    errors = {}

    if not data.get("name"):
        errors["name"] = "Название похода обязательно."

    if not data.get("region"):
        errors["region"] = "Регион обязателен."

    distance = normalize_number(data.get("distance"))
    if distance is None or distance <= 0:
        errors["distance"] = "Укажите корректное расстояние (число больше 0)."

    difficulty = normalize_difficulty(data.get("difficulty"))
    if difficulty is None:
        errors["difficulty"] = "Укажите сложность: easy, medium или hard."

    return errors
