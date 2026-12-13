# SPDX-License-Identifier: GPL-3.0-or-later
"""Nautilus 4 public menu provider: open two local items in existing Meld."""
import gettext
import shutil
import subprocess
from urllib.parse import unquote, urlsplit
from gi.repository import GObject, Nautilus

_ = gettext.gettext

def local_paths(files):
    if len(files) != 2:
        return None
    paths = []
    for item in files:
        uri = urlsplit(item.get_uri())
        if uri.scheme != 'file' or uri.netloc not in ('', 'localhost'):
            return None
        path = unquote(uri.path)
        if not path.startswith('/') or '\0' in path:
            return None
        paths.append(path)
    if files[0].is_directory() != files[1].is_directory():
        return None
    return paths

class MightyCompare(GObject.GObject, Nautilus.MenuProvider):
    def get_file_items(self, files):
        paths = local_paths(files)
        binary = shutil.which('meld')
        if paths is None or binary is None:
            return []
        import locale
        es = (locale.getlocale()[0] or '').startswith('es')
        item = Nautilus.MenuItem(name='MightyCompare::compare',
            label='Comparar con Meld' if es else 'Compare with Meld',
            tip='Comparar los dos elementos seleccionados' if es else 'Compare the two selected items')
        item.connect('activate', self.compare, binary, tuple(paths))
        return [item]

    def compare(self, _item, binary, paths):
        try:
            subprocess.Popen((binary, '--', *paths), stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        except OSError:
            # The desktop owns Meld's UI; a disappeared executable must not crash Files.
            return
