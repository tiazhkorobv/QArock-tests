import pytest
import sys

# 1️⃣ Полный пропуск теста (skip)
# @pytest.mark.skip(reason="Фича пока не реализована")
def test_always_skip():
    assert 1 == 2


# 2️⃣ Пропуск по условию (skipif)
# @pytest.mark.skipif(sys.platform == "win32", reason="Не работает на Windows")
def test_skip_on_windows():
    assert True


# 3️⃣ Пропуск во время выполнения (pytest.skip)
def test_dynamic_skip():
    # feature_status = "disabled"  # допустим, прочли из конфига или API
    # if feature_status == "disabled":
    #     pytest.skip("Фича отключена в конфиге")
    assert True
