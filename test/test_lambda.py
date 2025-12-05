from selene.support.shared import browser
from selene import have, be
import allure


def test_form(config_browser):
    with allure.step("Открываем страницу формы"):
        browser.open("/text-box")

    with allure.step("Заполняем поле Имя"):
        browser.element("#userName").type("Ivan")

    with allure.step("Заполняем поле Email"):
        browser.element("#userEmail").type("ivan25@gmail.com")

    with allure.step("Заполняем поле urrentAddress"):
        browser.element("#currentAddress").type("Moscow, st, Lenina, 38")

    with allure.step("Заполняем поле permanentAddress"):
        browser.element("#permanentAddress").type("Moscow, st, Lenina, 38")

    with allure.step("Нажимаем на кнопку submit"):
        browser.element("#submit").click()

    with allure.step("Проверяем заполняемость формы"):
        output = browser.element("#output")
        output.should(have.text("Name:Ivan"))
        output.should(have.text("Email:ivan25@gmail.com"))
        output.should(have.text("Current Address :Moscow"))
        output.should(have.text("Permananet Address :Moscow"))
