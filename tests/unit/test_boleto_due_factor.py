"""Boleto due-date factor (fator de vencimento).

FEBRABAN: the factor counts days from 1997-10-07 and reached 9999 on 2025-02-21. On 2025-02-22 it restarted at 1000
and repeats every 9000 days. Reference values below come from that rule.
"""

import importlib.util
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("boleto_barcode", ROOT / "services/boleto-service/app/barcode.py")
barcode = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(barcode)


def test_factor_before_the_restart():
    assert barcode.format_due_date_factor(date(2000, 7, 3)) == "1000"
    assert barcode.format_due_date_factor(date(2025, 2, 21)) == "9999"


def test_factor_restarts_at_1000_on_2025_02_22():
    assert barcode.format_due_date_factor(date(2025, 2, 22)) == "1000"
    assert barcode.format_due_date_factor(date(2025, 2, 23)) == "1001"
    assert barcode.format_due_date_factor(date(2026, 12, 1)) == "1647"


def test_factor_to_date_picks_the_cycle_around_today():
    today = date(2026, 12, 1)
    assert barcode.due_date_from_factor(1000, today=today) == date(2025, 2, 22)
    assert barcode.due_date_from_factor(1647, today=today) == date(2026, 12, 1)
    assert barcode.due_date_from_factor(9999, today=today) == date(2025, 2, 21)
    # an old boleto read back in its own time still resolves to the first cycle
    assert barcode.due_date_from_factor(1000, today=date(2000, 7, 1)) == date(2000, 7, 3)


def test_factor_zero_means_no_due_date():
    assert barcode.due_date_from_factor(0, today=date(2026, 12, 1)) is None


def test_round_trip_for_every_day_of_a_cycle_window():
    today = date(2026, 12, 1)
    for offset in range(-2000, 5000, 7):
        due = date.fromordinal(today.toordinal() + offset)
        factor = int(barcode.format_due_date_factor(due))
        assert 1000 <= factor <= 9999
        assert barcode.due_date_from_factor(factor, today=today) == due


def test_parse_digitable_line_uses_the_new_cycle():
    params = barcode.BoletoParams(bank_code="341", currency_code="9", amount=123.45, due_date=date(2026, 12, 10),
                                  beneficiary_branch="1234", beneficiary_account="12345", our_number="12345678")
    line = barcode.generate_digitable_line(barcode.generate_barcode(params))
    parsed = barcode.parse_digitable_line(line)
    assert parsed["due_date"] == "2026-12-10"
    assert parsed["amount"] == 123.45
