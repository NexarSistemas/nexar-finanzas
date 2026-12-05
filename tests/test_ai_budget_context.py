import os
import unittest
from contextlib import closing
from datetime import date
from pathlib import Path
from unittest.mock import patch

from ai_service import construir_contexto_financiero
from models import get_db, init_db
from tempdir_compat import make_temp_dir


class AIBudgetContextTests(unittest.TestCase):
    def setUp(self):
        temp_dir = make_temp_dir()
        self.addCleanup(temp_dir.cleanup)
        self.db_path = str(Path(temp_dir.name) / "finanzas.db")
        with patch.dict(os.environ, {"NEXAR_TESTING": "1"}):
            init_db(self.db_path)

    def test_base_nueva_sin_presupuestos(self):
        contexto = construir_contexto_financiero(self.db_path)

        self.assertIn("PRESUPUESTOS:\n  (Sin presupuestos configurados)", contexto)
        self.assertIn("RESUMEN DEL MES:", contexto)
        self.assertNotIn("Error al obtener datos financieros", contexto)

    def test_presupuestos_y_gastos_del_mes_actual(self):
        hoy = date.today()
        fecha_actual = hoy.isoformat()
        fecha_otro_anio = date(hoy.year - 1, hoy.month, 1).isoformat()
        with closing(get_db(self.db_path)) as conn, conn:
            conn.execute("INSERT INTO categories (name, type) VALUES ('Prueba IA', 'expense')")
            categoria = conn.execute(
                "SELECT id FROM categories WHERE name='Prueba IA' AND type='expense'"
            ).fetchone()["id"]
            conn.executemany(
                "INSERT INTO budgets (category_id, amount, month, year) VALUES (?, ?, ?, ?)",
                [(categoria, 1000, hoy.month, hoy.year),
                 (categoria, 9000, hoy.month, hoy.year - 1)],
            )
            conn.executemany(
                "INSERT INTO transactions (type, amount, category_id, date) VALUES (?, ?, ?, ?)",
                [('expense', 250, categoria, fecha_actual),
                 ('expense', 100, categoria, fecha_actual),
                 ('income', 500, categoria, fecha_actual),
                 ('expense', 700, categoria, fecha_otro_anio)],
            )

        contexto = construir_contexto_financiero(self.db_path)
        presupuestos = contexto.split("PRESUPUESTOS:\n", 1)[1].split("\nINVERSIONES ABIERTAS:", 1)[0]

        self.assertIn("- Prueba IA: $350.00 / $1,000.00 (35%)", presupuestos)
        self.assertNotIn("9,000.00", presupuestos)
        self.assertNotIn("Error al obtener datos financieros", contexto)
