import pytest
from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import QApplication, QLabel

from git_oolho.main import main


@pytest.fixture(scope="session")
def qapp():
    app = QApplication.instance() or QApplication(["git-oolho"])
    yield app


@pytest.fixture(autouse=True)
def _cleanup_widgets(qapp):
    yield
    for w in qapp.topLevelWidgets():
        w.close()


def run_main_and_inspect(qapp, inspector):
    results = {}

    def check_and_quit():
        inspector(qapp, results)
        qapp.quit()

    QTimer.singleShot(0, check_and_quit)
    main()
    return results


def test_main_is_callable():
    assert callable(main)


def test_main_creates_window_with_title(qapp):
    def inspect(app, results):
        widgets = [w for w in app.topLevelWidgets() if w.windowTitle()]
        results["titles"] = [w.windowTitle() for w in widgets]

    results = run_main_and_inspect(qapp, inspect)

    assert results["titles"] == ["Git Oolho"]


def test_window_contains_hello_world_label(qapp):
    def inspect(app, results):
        widgets = [w for w in app.topLevelWidgets() if w.windowTitle()]
        labels = widgets[0].findChildren(QLabel)
        results["label_texts"] = [label.text() for label in labels]

    results = run_main_and_inspect(qapp, inspect)

    assert results["label_texts"] == ["Hello, World!"]
