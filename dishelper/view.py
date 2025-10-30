from disnake.ui import View, Item
from urllib.parse import quote_plus, unquote_plus

class CustomID(dict):
    def __init__(self, mapping: dict):
        super().__init__(mapping)
        for k, v in mapping.items():
            # автоконвертация owner_id в int
            if k == 'owner_id':
                try:
                    v = int(v)
                except:
                    pass
            setattr(self, k, v)

def _enc(x) -> str:
    return quote_plus(str(x))

def _dec(x) -> str:
    return unquote_plus(x)

def make_custom_id(**kwargs) -> str:
    return ';'.join(f'{_enc(k)}={_enc(v)}' for k, v in kwargs.items())

def parse_custom_id(custom_id: str) -> CustomID:
    raw = {}
    for part in custom_id.split(';'):
        if '=' in part:
            k, v = part.split('=', 1)
            raw[_dec(k)] = _dec(v)
    return CustomID(raw)


class CView(View):
    def __init__(self, *args, **kwargs):
        # Сохраняем аргументы которые относятся к View
        view_kwargs = {}
        for key in ('timeout', 'children'):
            view_kwargs[key] = kwargs.pop(key, None)

        super().__init__(*args, **{k: v for k, v in view_kwargs.items() if v is not None})

        # базовые параметры для custom_id
        self.base = kwargs

    def add_item(self, item: Item, *, action: str = None):
        # Если action не передан и custom_id уже есть, оставляем как есть
        if getattr(item, 'custom_id', None) and not action:
            return super().add_item(item)

        params = self.base.copy()
        if action:
            params['action'] = action

        item.custom_id = make_custom_id(**params)
        super().add_item(item)

