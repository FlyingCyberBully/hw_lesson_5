from pathlib import Path

from selene import browser, have


def test_form():
    # Открытие страницы
    browser.open('/automation-practice-form')

    # Основные поля
    browser.element('#firstName').type('John')
    browser.element('#lastName').type('Doe')
    browser.element('#userEmail').type('john.doe@example.com')

    # Пол
    browser.element('label[for="gender-radio-1"]').click()

    # Телефон
    browser.element('#userNumber').type('1234567890')

    # Дата рождения
    browser.element('#dateOfBirthInput').click()
    browser.element('.react-datepicker__month-select').click()
    browser.element('.react-datepicker__month-select option[value="0"]').click()
    browser.element('.react-datepicker__year-select').click()
    browser.element('.react-datepicker__year-select option[value="1990"]').click()
    browser.element('[aria-label="Choose Tuesday, January 23rd, 1990"]').click()

    # Предметы
    browser.element('#subjectsInput').type('Maths').press_enter()

    # Хобби
    browser.element('label[for="hobbies-checkbox-1"]').click()

    # Загрузка файла 
    picture_path = str(Path(__file__).parent.joinpath('resources', "test.jpg").resolve())
    browser.element('#uploadPicture').set_value(picture_path)

    # Адрес
    browser.element('#currentAddress').type('Some Street 1')

    # Штат и город
    browser.element('#state').click()
    browser.all('[id^="react-select-3-option"]').element_by(have.text('NCR')).click()
    browser.element('#city').click()
    browser.all('[id^="react-select-4-option"]').element_by(have.text('Delhi')).click()

    # Отправка
    browser.element('#submit').click()

    # Проверка
    browser.element('#example-modal-sizes-title-lg').should(
        have.text('Thanks for submitting the form')
    )

    browser.all('.modal-content table tbody tr td:nth-child(2)').should(
        have.exact_texts(
            'John Doe',
            'john.doe@example.com',
            'Male',
            '1234567890',
            '23 January,1990',
            'Maths',
            'Sports',
            'test.jpg',
            'Some Street 1',
            'NCR Delhi'
        )
    )
