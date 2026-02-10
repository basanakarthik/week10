from my_advanced_lib.core.context_managers import SafeFileHandler


def test_safe_file(tmp_path):
    file = tmp_path / "test.txt"

    with SafeFileHandler(file, "w") as f:
        f.write("hello")

    with SafeFileHandler(file, "r") as f:
        assert f.read() == "hello"
