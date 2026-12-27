from dotenv import load_dotenv
from playwright.sync_api import expect, TimeoutError as PlaywrightTimeoutError
import os
import pytest

load_dotenv()
BASE_URL=os.getenv("BASE_URL")

def accept_cookies(page):
    try:
        page.get_by_role("button", name="да все привыкли").click(timeout=3000)
    except PlaywrightTimeoutError:
        pass


class TestOrder:
    def test_successful_order(self, page):
        page.goto(BASE_URL+"/order")
        accept_cookies(page)
        page.get_by_role("textbox", name="* Имя").fill("Мария")
        page.get_by_role("textbox", name="* Фамилия").fill("Петрова")
        page.get_by_role("textbox", name="* Адрес: куда привезти заказ").fill("ул. Красная 1")
        page.get_by_placeholder("* Станция метро").fill("Сокольники")
        page.get_by_text("Сокольники", exact=True).click()
        page.get_by_role("textbox", name="* Телефон: на него позвонит курьер").fill("+79009009090")
        page.get_by_role("button", name="Далее").click()
        date_field = page.get_by_role("textbox", name="* Когда привезти самокат")
        date_field.fill("30.12.2026")
        date_field.press("Enter")
        page.locator(".Dropdown-control").click()
        page.get_by_text("сутки", exact=True).click()
        page.get_by_role("textbox", name="Комментарий для курьера").fill("Комментарий")
        page.locator(".Order_Buttons__1xGrp").get_by_role("button", name="Заказать").click()
        page.get_by_role("button", name="Да").click()
        expect(page.get_by_role("button", name="Посмотреть статус")).to_be_visible(timeout=20000)
    
    def test_empty_required_field(self, page):
        page.goto(BASE_URL+"/order")
        accept_cookies(page)
        page.get_by_role("textbox", name="* Имя").fill("")
        page.get_by_role("textbox", name="* Фамилия").fill("Петрова")
        page.get_by_role("textbox", name="* Адрес: куда привезти заказ").fill("ул. Красная 1")
        page.get_by_placeholder("* Станция метро").fill("Сокольники")
        page.get_by_text("Сокольники", exact=True).click()
        page.get_by_role("textbox", name="* Телефон: на него позвонит курьер").fill("+79009009090")
        page.get_by_role("button", name="Далее").click()
        expect(page.get_by_text("Введите корректное имя")).to_be_visible()
        
    def test_invalid_phone_format(self, page):
        page.goto(BASE_URL+"/order")
        accept_cookies(page)
        page.get_by_role("textbox", name="* Имя").fill("Мария")
        page.get_by_role("textbox", name="* Фамилия").fill("Петрова")
        page.get_by_role("textbox", name="* Адрес: куда привезти заказ").fill("ул. Красная 1")
        page.get_by_placeholder("* Станция метро").fill("Сокольники")
        page.get_by_text("Сокольники", exact=True).click()
        page.get_by_role("textbox", name="* Телефон: на него позвонит курьер").fill("1234")
        page.get_by_role("button", name="Далее").click()
        expect(page.get_by_text("Введите корректный номер")).to_be_visible()
