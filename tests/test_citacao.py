import builtins
import runpy


def run_script_with_input(monkeypatch, user_input):
    """Execute the script with mocked input and capture stdout via pytest."""
    inputs = iter([user_input])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    runpy.run_path("python/citacao.py", run_name="__main__")


def test_citacao_formata_nome(monkeypatch, capsys):
    run_script_with_input(monkeypatch, "Joao Pedro Silva")
    captured = capsys.readouterr()
    assert captured.out.strip() == "SILVA, Joao P."


def test_citacao_ignora_espacos_extras(monkeypatch, capsys):
    run_script_with_input(monkeypatch, "  Ana   Maria   Souza  ")
    captured = capsys.readouterr()
    assert captured.out.strip() == "SOUZA, Ana M."
