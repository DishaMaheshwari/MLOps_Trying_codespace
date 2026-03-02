from hello import hello, hi


def test_hello():
    assert "Hello" == hello()


def test_hi():
    assert "Hi" == hi()
