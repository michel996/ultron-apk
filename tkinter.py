"""Stub de tkinter. En Android no existe; solo permite importar ultron.py."""
import sys, types


def __getattr__(name):
    class _D:
        def __init__(self, *a, **k): pass
        def __getattr__(self, n): return lambda *a, **k: None
        def __call__(self, *a, **k): return None
    return _D


END = "end"; NORMAL = "normal"; DISABLED = "disabled"; BOTH = "both"
LEFT = "left"; RIGHT = "right"; X = "x"; Y = "y"; TOP = "top"; BOTTOM = "bottom"
FLAT = "flat"; MITER = "miter"; WORD = "word"

_fd = types.ModuleType("tkinter.filedialog")
_fd.askopenfilename = lambda **k: ""
_fd.asksaveasfilename = lambda **k: ""
sys.modules["tkinter.filedialog"] = _fd
filedialog = _fd

_itk = types.ModuleType("tkinter.ImageTk")


class PhotoImage:
    def __init__(self, *a, **k): pass


_itk.PhotoImage = PhotoImage
sys.modules["tkinter.ImageTk"] = _itk
ImageTk = _itk
