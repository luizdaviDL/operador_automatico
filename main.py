import webview
from tkinter import Tk
from controller.controller import Controller
api = Controller()

window = webview.create_window('', './view/main.html', width=600, height=430, js_api=api, resizable=False)
webview.start(debug=False)
 