"""
Author: Carol Deng
Project: Playwright + Pytest Capstone
File: test_cart_rules.py
Purpose: Cart business rules: max per item for non-member vs member.
"""

import pytest


MAX_PER_ITEM_NON_MEMBER = 3
MAX_PER_ITEM_MEMBER = 10


class Cart:
    def __init__(self, is_member=False):
        self.is_member = is_member
        self.items = {}

    @property
    def max_per_item(self):
        return MAX_PER_ITEM_MEMBER if self.is_member else MAX_PER_ITEM_NON_MEMBER

    def add(self, item, quantity=1):
        new_quantity = self.items.get(item, 0) + quantity
        if new_quantity > self.max_per_item:
            raise ValueError(
                f"Limit reached: max {self.max_per_item} per item "
                f"for {'members' if self.is_member else 'non-members'}"
            )
        self.items[item] = new_quantity
        return self.items[item]


def test_non_member_can_add_up_to_max():
    cart = Cart(is_member=False)
    assert cart.add("Sauce Labs Backpack", 3) == 3


def test_non_member_blocked_over_max():
    cart = Cart(is_member=False)
    cart.add("Sauce Labs Backpack", 3)
    with pytest.raises(ValueError, match="Limit reached"):
        cart.add("Sauce Labs Backpack", 1)


def test_non_member_limit_is_per_item():
    cart = Cart(is_member=False)
    cart.add("Sauce Labs Backpack", 3)
    assert cart.add("Sauce Labs Bike Light", 3) == 3


def test_member_has_higher_max():
    cart = Cart(is_member=True)
    assert cart.add("Sauce Labs Backpack", 10) == 10
    with pytest.raises(ValueError, match="Limit reached"):
        cart.add("Sauce Labs Backpack", 1)
