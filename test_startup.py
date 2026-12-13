"""Run from the project root without a secrets file or tenant."""
from streamlit.testing.v1 import AppTest

app = AppTest.from_file("app.py", default_timeout=45).run()
assert not app.exception, app.exception
assert app.button, "Expected the start screen to offer actions"
