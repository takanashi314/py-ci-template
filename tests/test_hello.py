from pytest import CaptureFixture

from py_ci_template.hello import hello_to_name


def test_hello_to_name(capsys: CaptureFixture[str]) -> None:
    hello_to_name(name="Alice")
    assert capsys.readouterr().out == "Hello, Alice!\n"
