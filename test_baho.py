import pytest
from baho import baho_hisobla


def test_alo_baho():
    assert baho_hisobla(92) == (5, "A'lo")


def test_yaxshi_baho():
    assert baho_hisobla(75) == (4, "Yaxshi")


def test_qoniqarli_baho():
    assert baho_hisobla(60) == (3, "Qoniqarli")


def test_qoniqarsiz_baho():
    assert baho_hisobla(40) == (2, "Qoniqarsiz")


def test_chegaraviy_qiymatlar():
    assert baho_hisobla(86)[0] == 5
    assert baho_hisobla(85)[0] == 4
    assert baho_hisobla(71)[0] == 4
    assert baho_hisobla(70)[0] == 3
    assert baho_hisobla(56)[0] == 3
    assert baho_hisobla(55)[0] == 2


def test_notogri_ball():
    with pytest.raises(ValueError):
        baho_hisobla(150)
    with pytest.raises(ValueError):
        baho_hisobla(-1)
