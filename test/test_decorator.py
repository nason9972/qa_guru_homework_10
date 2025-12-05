from selene import have, browser
import allure


def test_decorator_steps():
    open_page()
    fill_form(
        "Ivan", "ivan25@gmail.com", "Moscow, st, Lenina, 38", "Moscow, st, Lenina, 38"
    )
    should_form(
        "Ivan", "ivan25@gmail.com", "Moscow, st, Lenina, 38", "Moscow, st, Lenina, 38"
    )


@allure.step("открываес страницу")
def open_page():
    browser.config.base_url = "https://demoqa.com"
    browser.open("/text-box")


@allure.step("Заполняем поле формы")
def fill_form(name, email, currentAddress, permanentAddress):
    browser.element("#userName").type(name)
    browser.element("#userEmail").type(email)
    browser.element("#currentAddress").type(currentAddress)
    browser.element("#permanentAddress").type(permanentAddress)
    browser.element("#submit").click()


@allure.step("Проверка заполнения формы")
def should_form(name, email, currentAddress, permanentAddress):
    output = browser.element("#output")
    output.should(have.text(f"Name:{name}"))
    output.should(have.text(f"Email:{email}"))
    output.should(have.text(f"Current Address :{currentAddress}"))
    output.should(have.text(f"Permananet Address :{permanentAddress}"))
