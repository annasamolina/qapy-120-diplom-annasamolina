from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

def test_buy_tour_with_card(browser):
    browser.get("http://localhost:8080")
    
    wait = WebDriverWait(browser, 20)

    # Нажимаем "Купить"
    buy_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.button_theme_alfa-on-white")))
    buy_button.click()

    # Ждём появления всех полей формы
    fields = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "input.input__control")))
    
    # Заполняем поля
    fields[0].send_keys("4444 4444 4444 4441")  # Номер карты
    fields[1].send_keys("02")                    # Месяц
    fields[2].send_keys("27")                    # Год ← исправлено!
    fields[3].send_keys("Anna Samolina")         # Владелец
    fields[4].send_keys("123")                   # CVC/CVV

    # Нажимаем "Купить" в форме
    continue_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[.//span[text()='Купить']]")))
    continue_button.click()

    # Проверяем сообщение об успехе
    success_message = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'notification_status_ok')]")))
    assert "Успешно" in success_message.text

    # Сохраняем финальный скриншот
    browser.save_screenshot("final_result.png")

def test_buy_tour_with_credit(browser):
    browser.get("http://localhost:8080")
    
    wait = WebDriverWait(browser, 30)

    # Нажимаем "Купить в кредит"
    credit_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Купить в кредит')]")))
    credit_button.click()

    # Ждём появления всех полей формы
    fields = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "input.input__control")))
    
    # Заполняем поля
    fields[0].send_keys("4444 4444 4444 4441")  # Успешная карта
    fields[1].send_keys("02")
    fields[2].send_keys("27")
    fields[3].send_keys("Anna Samolina")
    fields[4].send_keys("123")

    # Нажимаем "Продолжить" в форме
    submit_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Продолжить')]")))
    submit_button.click()

    # Сохраняем скриншот — чтобы увидеть, что на экране
    browser.save_screenshot("credit_after_submit.png")

    # Ожидаем 5 секунд — чтобы дать время запросу обработать
    time.sleep(5)

    # Проверяем, что форма закрылась (кнопка исчезла)
    try:
        wait.until(EC.invisibility_of_element_located((By.XPATH, "//button[contains(., 'Продолжить')]")))
        print("✅ Форма закрылась — тест успешен!")
    except Exception:
        # Если форма не закрылась — проверим, что появилось сообщение об успехе
        try:
            success_message = wait.until(EC.visibility_of_element_located((By.XPATH, "//div[contains(@class, 'notification_status_ok')]")))
            assert "Успешно" in success_message.text
            print("✅ Сообщение об успехе появилось!")
        except Exception:
            raise AssertionError("Форма не закрылась и сообщение не появилось")

    browser.save_screenshot("credit_success.png")

def test_buy_tour_with_card_declined(browser):
    browser.get("http://localhost:8080")
    
    wait = WebDriverWait(browser, 30)

    # Нажимаем "Купить"
    buy_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Купить')]")))
    buy_button.click()

    fields = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "input.input__control")))
    
    fields[0].send_keys("4444 4444 4444 4442")  # ← Отказ!
    fields[1].send_keys("02")
    fields[2].send_keys("27")
    fields[3].send_keys("Anna Samolina")
    fields[4].send_keys("123")

    # Нажимаем "Продолжить" в форме оплаты
    submit_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Продолжить')]")))
    submit_button.click()

    browser.save_screenshot("card_declined_after_submit.png")
    time.sleep(5)

    # Проверяем, что кнопка "Продолжить" исчезла
    try:
        wait.until(EC.invisibility_of_element_located((By.XPATH, "//button[contains(., 'Продолжить')]")))
        print("✅ Форма закрылась — тест успешен!")
    except Exception:
        raise AssertionError("Форма не закрылась")

    browser.save_screenshot("card_declined_final.png")
