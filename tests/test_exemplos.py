"""Executa cada exemplo do livro. As verificações (assert) estão nos arquivos."""
import runpy
import sys
from pathlib import Path

import pytest

PASTA = Path(__file__).resolve().parent.parent / "exemplos"
sys.path.insert(0, str(PASTA))
ARQUIVOS = sorted(PASTA.glob("*.py"))


@pytest.mark.parametrize("arquivo", ARQUIVOS, ids=lambda p: p.stem)
def test_exemplo(arquivo):
    runpy.run_path(str(arquivo), run_name="exemplo")
