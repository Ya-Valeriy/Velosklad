from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging
import time
import url
import css_locators


# ФУНКЦИЯ ДЛЯ СТАРТА (Запускается один раз)

def start_browser():
    global driver
    options = webdriver.ChromeOptions()

    #options.add_argument("--headless=new") # Раскомментируйте, если нужен скрытый режим

    # ОБЯЗАТЕЛЬНО ДЛЯ HEADLESS:
    options.add_argument("--window-size=1920,1080")  # Задает стандартное FullHD разрешение
    options.add_argument("--disable-blink-features=AutomationControlled")  # Маскирует автоматизацию

    driver = webdriver.Chrome(options=options)
    driver.get(url.url_home_page)
    time.sleep(5)


# ФУНКЦИЯ ДЛЯ ЗАКРЫТИЯ (Запускается в самом конце)

def close_browser():
    if driver:
        driver.quit()


# ФУНКЦИЯ ЛОГИРОВАНИЯ
def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        # Добавляем аргументы filename и filemode
        filename='automation.log',
        filemode='w',  # 'a' — дополнять файл при каждом запуске, 'w' — перезаписывать
        format='%(asctime)s - %(levelname)s - %(message)s',
        encoding='utf-8'  # Защитит от кракозябр, если в логах будет русский текст
    )


# 1 --- ПРОВЕРКА ОТКРЫТИЯ ГЛАВНОЙ СТРАНИЦЫ ПО НАЛИЧИЮ ЗАГОЛОВКОВ

def test_home_page_open_successfully(words_to_find):

    # Заводим переменную с наименованием теста для передачи в журнал логов
    test_name = test_home_page_open_successfully.__name__

    # Ждем, пока body гарантированно появится на странице
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    # Получаем актуальный текст с открытой главной страницы сайта
    page_text = driver.find_element(By.TAG_NAME, "body").text.lower()

    # Ищем отсутствующие слова
    missing_words = [word for word in words_to_find if word.lower() not in page_text]

    # Проверяем результат
    if missing_words:
        logging.error(f"{test_name} - FAILED. Не найдены: {missing_words}")
        assert False, f"На странице не найдены слова: {missing_words}"

    logging.info(f"{test_name} - OK")


# 2 --- ПЕРЕХОД ПО ССЫЛКАМ ВЫПОЛНЯЕТСЯ УСПЕШНО

def following_links_successful(css_selector, expected_url):

    # Заводим переменную с наименованием теста для передачи в журнал логов
    test_name = following_links_successful.__name__

    # Ждем, пока body гарантированно появится на странице
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    try:
        wait = WebDriverWait(driver, 10)

        # Проверяем, что элемент вообще появился в коде (DOM)
        bikes_link = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, css_selector)))

        # Прокручиваем к нему страницу (в headless полезно сместить к верху 'start')
        driver.execute_script("arguments[0].scrollIntoView({block: 'start'});", bikes_link)

        # Модификация для HEADLESS: Ждем видимости элемента и кликаем через JavaScript
        wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, css_selector)))
        driver.execute_script("arguments[0].click();", bikes_link)

        # Умное ожидание смены URL
        wait.until(EC.url_contains(expected_url))

        # Проверяем, изменился ли URL на нужный адрес категории
        actual_url = driver.current_url
        assert expected_url in actual_url

        # Передаем в журнал логов инфу о успешном прохождении теста
        logging.info(f"{test_name}, {expected_url} - OK")
        return True

        # Сообщение в случае перехода на ложный URL
    except AssertionError as error:
        logging.error(f"{test_name} - FAILED. Ожидался URL: '{expected_url}', но получили: '{driver.current_url}'")
        return False

        # Сообщение в случае иной ошибки
    except Exception as e:
        logging.error(f"{test_name} - FAILED. Ошибка выполнения: {type(e).__name__} -> {e}")
        return False



# 3 --- ПЕРЕХОД ПО ССЫЛКАМ ДО ДОБАВЛЕНИЯ ТОВАРА В КОРЗИНУ

def test_clicking_before_adding_item_cart():
    # Заводим переменную с наименованием теста для передачи в журнал логов
    test_name = test_clicking_before_adding_item_cart.__name__

    try:
        wait = WebDriverWait(driver, 10)

        # Клик по вкладке Велосипеды на главной странице
        bikes_link = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, css_locators.button_velosipedy)))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", bikes_link)
        wait.until(EC.visibility_of(bikes_link))
        driver.execute_script("arguments[0].click();", bikes_link)

        # Клик по вкладке Горные на странице Велосипеды
        bikes_gorniye = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, css_locators.button_velosipedy_gorniye)))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", bikes_gorniye)
        wait.until(EC.visibility_of(bikes_gorniye))
        driver.execute_script("arguments[0].click();", bikes_gorniye)

        # Клик по чекбоксу "В наличии"
        checkbox = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, css_locators.checkbox_in_stock)))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", checkbox)
        wait.until(EC.visibility_of(checkbox))

        # Проверяем состояние и кликаем через JS, чтобы избежать перехвата клика шапкой
        if not checkbox.is_selected(): driver.execute_script("arguments[0].click();", checkbox)

        # Клик по наименованию товара на странице
        product_name = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, css_locators.button_velosiped_name_Forward_Flash_CX_26)))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", product_name)
        wait.until(EC.visibility_of(product_name))
        driver.execute_script("arguments[0].click();", product_name)

        # Клик по строке выбора ростовки и цвета (выпадающий список)
        dropdown = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, css_locators.button_drop_down_list)))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", dropdown)
        wait.until(EC.visibility_of(dropdown))
        driver.execute_script("arguments[0].click();", dropdown)

        # Клик по варианту цвета и размера в выпадающем списке
        select_size = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, css_locators.button_select_size_color)))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", select_size)
        wait.until(EC.visibility_of(select_size))
        driver.execute_script("arguments[0].click();", select_size)

        # Если все шаги выполнились без ошибок:
        logging.info(f"{test_name} - OK")

    except Exception as e:
        # Пишем в лог ошибку выполнения
        logging.error(f"{test_name} - FAILED. Ошибка выполнения: {e}")
        return False



# 4 --- ДОБАВЛЕНИЕ ТОВАРА В КОРЗИНУ

def test_item_added_cart():

    # Заводим переменную с наименованием теста для передачи в журнал логов
    test_name = test_item_added_cart.__name__

    try:
        # Переходим на страницу с карточкой товара
        driver.get(url.url_page_bike_forward_26)

        # Клик по кнопке добавления товара в корзину
        button_add_basket = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, css_locators.button_add_basket)))
        driver.execute_script("arguments[0].click();", button_add_basket)
        time.sleep(2)

        # Клик на Перейти в корзину
        button_open_basket = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, css_locators.button_open_basket)))
        driver.execute_script("arguments[0].click();", button_open_basket)
        time.sleep(2)
        #WebDriverWait(driver, 10).until(EC.url_contains(url.url_button_basket))

        # Находим элемент счетчика товара в корзине по CSS-селектору
        quantity_input = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, css_locators.basket_counter)))

        # Забираем значение из атрибута value и сохраняем в переменную
        quantity_value = quantity_input.get_attribute("value")

        # Проверяем, что в корзину добавилась именно 1 штука товара
        assert quantity_value == "1"

        # Если проверка прошла успешно, пишем в лог
        logging.info(f"{test_name} - OK")

    except AssertionError as error:
        # Пишем в лог ошибку, если количество товара в корзине не совпало со значением "1"
        logging.error(f"{test_name} - FAILED. Ожидалось количество: '1', но в корзине: '{quantity_value}'")
        return False

    except Exception as e:
        # Пишем в лог техническую ошибку (например, если элемент не нашелся)
        logging.error(f"{test_name} - FAILED. Ошибка выполнения: {e}")
        return False


























