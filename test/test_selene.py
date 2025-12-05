from selene import have, browser


def test_form(config_browser):
    browser.open("/text-box")

    browser.element("#userName").type("Ivan")
    browser.element("#userEmail").type("ivan25@gmail.com")
    browser.element("#currentAddress").type("Moscow, st, Lenina, 38")
    browser.element("#permanentAddress").type("Moscow, st, Lenina, 38")
    browser.element("#submit").click()

    output = browser.element("#output")
    output.should(have.text("Name:Ivan"))
    output.should(have.text("Email:ivan25@gmail.com"))
    output.should(have.text("Current Address :Moscow"))
    output.should(have.text("Permananet Address :Moscow"))
