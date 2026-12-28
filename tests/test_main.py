from pytest import CaptureFixture

from py_ci_template import hello_to_name, main


def test_hello_to_name() -> None:
    assert hello_to_name(user_name="Alice") == "Hello, Alice!"


def test_main(capsys: CaptureFixture[str]) -> None:
    main()
    assert capsys.readouterr().out == "Hello from py-ci-template!\n"
