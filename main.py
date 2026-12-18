from app.view import App
from app.model import Banco
from app.controller import Controller

if __name__ == "__main__":
    banco=Banco()
    app=App()
    controller=Controller(app, banco)
    app.mainloop()

    