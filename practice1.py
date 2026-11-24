import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

@pytest.fixture()
def driver():

    dr = webdriver.Edge()
    dr.maximize_window()

    try:
        dr.get("https://www.saucedemo.com/")
        dr.find_elements(By.ID,"user-name").send