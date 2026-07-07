import url
from tests_velosklad import (start_browser,
                             close_browser, setup_logging,

                             following_links_successful,
                             test_home_page_open_successfully,
                             test_clicking_before_adding_item_cart,
                             test_item_added_cart)
import css_locators
import words_to_find

# 1. Запускаем браузер один раз перед всеми тестами
start_browser()
# 2 Запускаем логирование
setup_logging()
try:
    # Проверка открытия главной страницы по факту открытия заголовков
    test_home_page_open_successfully(words_to_find.words_to_find)
    #
    # Проверка перехода по ссылке "Велосипеды"
    following_links_successful(css_locators.button_velosipedy, url.url_button_velosipedy)
    #
    # Проверка перехода по ссылке "Самокаты"
    following_links_successful(css_locators.button_samokat, url.url_button_samokat)
    #
    # Проверка перехода по ссылке "Аксессуары"
    following_links_successful(css_locators.button_accessory, url.url_button_accessory)
    #
    # Проверка по ссылке "Экипировка"
    following_links_successful(css_locators.button_ekipirovka, url.url_button_ekipirovka)
    #
    # Проверка перехода по ссылке "Запчасти"
    following_links_successful(css_locators.button_parts, url.url_button_parts)

    # #Переход по ссылкам до добавления отвара в корзину
    test_clicking_before_adding_item_cart()

    # Добавлени товара в корзину
    test_item_added_cart()

finally:
    # 3. Закрываем браузер после выполнения всех тестов
    close_browser()



