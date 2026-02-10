from click.testing import CliRunner
from my_advanced_lib.cli import main


def test_cli():
    runner = CliRunner()

    result = runner.invoke(main)

    assert result.exit_code == 0
