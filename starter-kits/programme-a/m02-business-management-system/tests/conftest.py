import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from services.business_system import BusinessSystem  # noqa: E402


@pytest.fixture
def data_dir(tmp_path):
    return str(tmp_path / "storage")


@pytest.fixture
def system(data_dir):
    return BusinessSystem(data_dir)


@pytest.fixture
def stocked(system):
    system.register_customer("C-101", "Thandi Dlamini", "thandi@example.test")
    system.create_product("P-1", "Claw hammer", 189.00, 10)
    system.create_product("P-2", "Wood screws box", 89.00, 50)
    return system
