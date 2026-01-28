def test_search_filter(driver):
    driver.get("https://www.flipkart.com/")
    driver.maximize_window()
    driver.find_element(
        By.XPATH,
        "//input[@placeholder='Search for Products, Brands and More']"
    ).send_keys("Poco X4 Pro 5g" + Keys.ENTER)
    filters_present=driver.find_elements(By.XPATH,"div[@class = 'ewzVkT _3DvUAf']")
#//div[@class = 'ewzVkT _3DvUAf' and @title = '6 GB']
    time.sleep(5)
    for filter_selection in filters_present:
        if filter_selection.text== "6 GB":
            filter_selection.click()
            time.sleep(30)