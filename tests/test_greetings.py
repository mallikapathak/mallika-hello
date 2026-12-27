from mallika_hello import hello, greet


def test_hello(capsys):
    hello()
    captured = capsys.readouterr()
    assert captured.out == "Hello World!\n"


def test_greet(capsys):
    greet("Mallika")
    captured = capsys.readouterr()
    assert captured.out == "Hello, Mallika!\n"