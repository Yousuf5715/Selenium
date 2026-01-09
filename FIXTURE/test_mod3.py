import pytest


def test_five(setup):
    driver = setup
    driver.get("https://www.amazon.in/")


def test_six(setup):
    driver = setup
    driver.get("https://www.olacabs.com/")

