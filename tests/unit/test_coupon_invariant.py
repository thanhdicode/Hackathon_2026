"""Unit tests for the SAVE10 coupon business invariant."""

from autoqa_orchestrator.invariants import (
    COUPON_CODE,
    expected_discount,
    expected_total,
    expected_values,
    validate_checkout,
    format_vnd,
)


def test_expected_discount_10_percent() -> None:
    assert expected_discount(200000) == 20000
    assert expected_discount(100000) == 10000
    assert expected_discount(50000) == 5000
    assert expected_discount(0) == 0


def test_expected_total() -> None:
    assert expected_total(200000) == 180000
    assert expected_total(100000) == 90000


def test_expected_values() -> None:
    v = expected_values(200000)
    assert v.subtotal_vnd == 200000
    assert v.discount_vnd == 20000
    assert v.total_vnd == 180000


def test_validate_checkout_correct() -> None:
    assert validate_checkout(200000, 20000, 180000) is True


def test_validate_checkout_wrong_discount() -> None:
    assert validate_checkout(200000, 10000, 190000) is False


def test_validate_checkout_wrong_total() -> None:
    assert validate_checkout(200000, 20000, 170000) is False


def test_format_vnd() -> None:
    assert format_vnd(200000) == "200,000 VND"
    assert format_vnd(0) == "0 VND"


def test_integer_money_no_float_errors() -> None:
    subtotal = 150000
    discount = expected_discount(subtotal)
    assert discount == 15000
    assert subtotal - discount == 135000
    assert validate_checkout(subtotal, discount, subtotal - discount) is True
