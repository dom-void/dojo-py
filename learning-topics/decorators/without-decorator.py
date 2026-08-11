def logowanie(func):
    def wrapper():
        print("Uruchamiam funkcję")
        func()
        print("Koniec")
    return wrapper


def hello():
    print("Hello!")


hello = logowanie(hello)

hello()
