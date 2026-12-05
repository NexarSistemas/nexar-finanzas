import os
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

from models import get_db, init_db
from services import get_investment_summary
from tempdir_compat import make_temp_dir


class InvestmentReturnsTests(unittest.TestCase):
    def setUp(self):
        temp_dir = make_temp_dir()
        self.addCleanup(temp_dir.cleanup)
        self.db_path = str(Path(temp_dir.name) / "investments.db")
        with patch.dict(os.environ, {"NEXAR_TESTING": "1"}):
            init_db(self.db_path)

    def add_position(self, name, currency, cost, quote_currency, quote):
        with closing(get_db(self.db_path)) as conn, conn:
            conn.execute(
                """INSERT INTO investments
                   (asset_type, asset_name, transaction_type, quantity, price, currency, date)
                   VALUES ('Acciones', ?, 'buy', 2, ?, ?, '2026-12-05')""",
                (name, cost, currency),
            )
            conn.execute(
                "INSERT INTO precios_mercado (asset_name, moneda, precio_actual) VALUES (?, ?, ?)",
                (name, quote_currency, quote),
            )

    def test_same_currency_preserves_returns(self):
        self.add_position("Acción local", "ARS", 50_000, "ARS", 60_000)

        summary = get_investment_summary(self.db_path)
        position = summary["positions"][0]
        self.assertEqual(position["valor_mercado"], 120_000)
        self.assertEqual(position["ganancia_neta"], 20_000)
        self.assertEqual(position["rendimiento_pct"], 20)
        self.assertEqual(summary["totals"]["ARS"]["ganancia_total"], 20_000)

    def test_different_currencies_without_exchange_rate(self):
        self.add_position("Acción extranjera", "ARS", 50_000, "USD", 50)

        summary = get_investment_summary(self.db_path)
        position = summary["positions"][0]
        self.assertIsNone(position["rendimiento_pct"])
        self.assertIsNone(position["ganancia_neta"])
        self.assertIsNone(position["valor_mercado"])
        self.assertEqual(position["precio_actual"], 50)
        self.assertEqual(position["precio_moneda"], "USD")
        totals = summary["totals"]["ARS"]
        self.assertEqual(totals["total_invertido"], 100_000)
        self.assertIsNone(totals["valor_mercado_total"])
        self.assertIsNone(totals["ganancia_total"])

    def test_dashboard_rates_do_not_define_a_conversion_for_investments(self):
        self.add_position("Acción extranjera", "ARS", 50_000, "USD", 50)
        self.add_position("Acción local", "ARS", 200, "ARS", 250)
        with closing(get_db(self.db_path)) as conn, conn:
            conn.execute(
                """INSERT INTO usd_rate (id, oficial, blue, updated_at)
                   VALUES (1, 1000, 1200, datetime('now','localtime'))"""
            )

        summary = get_investment_summary(self.db_path)
        self.assertIsNone(summary["positions"][0]["rendimiento_pct"])
        totals = summary["totals"]["ARS"]
        self.assertEqual(totals["valor_mercado_total"], 500)
        self.assertEqual(totals["ganancia_total"], 100)
        self.assertTrue(totals["valoracion_parcial"])
