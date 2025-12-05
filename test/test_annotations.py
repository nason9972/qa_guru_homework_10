import allure
import json
import allure
from allure import attachment_type
from selene import browser, have
from allure_commons.types import Severity



@allure.tag("web")
@allure.severity(Severity.NORMAL)
@allure.label("owner", "Nasonov")
@allure.feature("Формы")
@allure.story("Заполнение формы Text Box")
@allure.link("https://demoqa.com/text-box", name="Demo QA Text Box")
@allure.title("Проверка заполнения формы Text Box")
@allure.description("""
Этот тест проверяет функционал формы Text Box:
1. Открытие страницы с формой
2. Заполнение всех полей формы
3. Отправка формы
4. Проверка отображения введенных данных
""")

def test_attacments():
    allure.attach("Text content", name="Text", attachment_type=attachment_type.TEXT)
    allure.attach("<h1>Hello, world</h1>", name="Html", attachment_type=attachment_type.HTML)
    allure.attach(json.dumps({"first": 1, "second": 2}), name="Json", attachment_type=attachment_type.JSON)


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