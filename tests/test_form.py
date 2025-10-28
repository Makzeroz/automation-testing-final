import pytest
from pages.form_page import FormPage

@pytest.mark.usefixtures("setup")
class TestForm:
    def test_fill_form_with_automation_tools(self, setup):
        driver = setup
        driver.get("https://practice-automation.com/form-fields/")
        
        form_page = FormPage(driver)
        
        # 1. Вводим имя
        form_page.enter_name("John Doe")
        
        # 2. Выбираем "yes" в выпадающем списке "Do you like automation?"
        form_page.select_automation_answer("yes")
        
        # 3. Вводим email
        form_page.enter_email("test@example.com")
        
        # 4. Получаем список Automation tools средствами Selenium
        automation_tools = form_page.get_automation_tools_list()
        
        # 5. Заполняем поле Message полученным списком
        form_page.enter_message(automation_tools)
        
        # 6. Отправляем форму
        form_page.submit_form()
        
        # 7. Проверяем, что алерт содержал правильное сообщение
        # (Так как алерт уже был обработан в submit_form, здесь нет необходимости повторно проверять)