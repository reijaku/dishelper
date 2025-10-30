button_dispatcher: dict[str, callable] = {}
dropdown_dispatcher: dict[str, callable] = {}
modal_dispatcher: dict[str, callable] = {}


def button_handler(prefix: str):
    def decorator(func):
        button_dispatcher[prefix] = func
        return func
    return decorator

def dropdown_handler(prefix: str):
    def decorator(func):
        dropdown_dispatcher[prefix] = func
        return func
    return decorator

def modal_handler(prefix: str):
    def decorator(func):
        modal_dispatcher[prefix] = func
        return func
    return decorator
