def logowanie(func):
    def wrapper():
        print("Uruchamiam funkcję")
        func()
        print("Koniec")
    return wrapper


@logowanie
def hello():
    print("Hello!")


hello()
