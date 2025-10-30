def load_token() -> str:
    try:
        with open("token.txt", "r", encoding="utf-8") as f:
            token_txt = f.read().strip()
            if not token_txt:
                raise ValueError("Файл token.txt пуст")
            return token_txt
    except Exception as e:
        raise RuntimeError(f"Ошибка при чтении токена: {e}")