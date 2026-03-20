"""
Archivo de configuración para tests
"""
import pytest
from config.settings import TestingConfig

@pytest.fixture
def config():
    """Fixture para acceder a la configuración en tests"""
    return TestingConfig
