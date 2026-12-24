from pytest import CaptureFixture

from py_ci_template import main


def test_main(capsys: CaptureFixture[str]) -> None:
    main()
    assert capsys.readouterr().out == "Hello from py-ci-template!\n"
