"""
Flagstar Branch of the Future - Journey Cards
Native desktop applet (pywebview + WebView2), no browser required.
Frameless, borderless window - the card floats with no OS chrome
(styled like the Surface Monitor widget). Drag it by the bottom strip.
"""
import os
import sys
import webbrowser

import webview


def resource_path(name: str) -> str:
    """Resolve a bundled resource whether running from source or a PyInstaller exe."""
    base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base, name)


def load_html() -> str:
    with open(resource_path("journey_bundled.html"), "r", encoding="utf-8") as fh:
        return fh.read()


class Api:
    """Exposed to the page as window.pywebview.api."""

    def open_url(self, url):
        """Open a link in the user's default system browser."""
        webbrowser.open(url)
        return True


def main() -> None:
    webview.create_window(
        "Flagstar Journey",
        html=load_html(),
        js_api=Api(),
        width=330,
        height=340,
        min_size=(300, 280),
        frameless=True,
        easy_drag=True,
        background_color="#0a2540",
    )
    webview.start(gui="edgechromium")


if __name__ == "__main__":
    main()
