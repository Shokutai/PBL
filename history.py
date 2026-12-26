history = []

def record(expr, result):
    history.append(f"{expr} = {result}")

def get_all():
    return history[::]

def clear1():
    history.clear()