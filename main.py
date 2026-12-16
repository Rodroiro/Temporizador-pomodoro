import os
import sys
import webview

class WindowAPI:
    def __init__(self):
        self._window = None

    def set_window(self, window):
        self._window = window

    def close_window(self):
        if self._window:
            self._window.destroy()

    def minimize_window(self):
        if self._window:
            self._window.minimize()

    def set_compact(self, is_compact):
        if self._window:
            if is_compact:
                self._window.resize(260, 260)
            else:
                self._window.resize(400, 505)

def resource_path(relative_path):
    base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)

if __name__ == '__main__':
    api = WindowAPI()
    html_file = resource_path('index.html')
    window = webview.create_window(
        'Temporizador Comodoro',
        url=html_file,
        width=400,
        height=505,
        resizable=False,
        frameless=True,
        easy_drag=False,
        transparent=True,
        on_top=True,
        js_api=api
    )
    api.set_window(window)
    webview.start()
