import multiprocessing

from nicegui import ui


def main() -> None:
    multiprocessing.freeze_support()   # needed once the app is packaged as a .app (Phase 0 packaging test)
    ui.label("URL Keeper V2: placeholder")
    ui.run(title="URL Keeper", native=True, reload=False)
