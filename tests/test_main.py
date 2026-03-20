"""
Ejemplo de test para la función main
"""
import pytest
from src.main import main

class TestMain:
    """Pruebas de la función principal"""
    
    def test_main_runs(self, capsys):
        """Verificar que main() se ejecuta sin errores"""
        main()
        captured = capsys.readouterr()
        assert "Aplicación iniciada" in captured.out
