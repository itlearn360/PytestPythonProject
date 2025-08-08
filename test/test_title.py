def test_homepage_title():
    from selenium import webdriver
    driver = webdriver.Chrome()
    driver.get("https://demo.itlearn360.com/")
    expected_title = "Online Training – Courses & Certification | ITLearn360"
    assert driver.title == expected_title
    driver.quit()