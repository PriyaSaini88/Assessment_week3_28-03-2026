
from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

driver = webdriver.Chrome()
driver.get('https://www.vogue.in/')
driver.maximize_window()
sleep(2)

action = ActionChains(driver)
sleep(3)

driver.find_element(By.XPATH, '//a[text()="Shopping"]').click()
sleep(2)

Olive_crest = driver.find_element(By.ID, 'upc_69845cc157840edfb23334e7')
action.scroll_to_element(Olive_crest).perform()
sleep(2)

driver.find_element(By.ID, '69845d11f76d9d30fc58a64a').click()
sleep(2)

all_windows = driver.window_handles

driver.switch_to.window(all_windows[-1])
sleep(2)
name = driver.find_element(By.XPATH, '//h1[contains(text(),"Olive Crest (Wings)")]').text
price = driver.find_element(By.XPATH, '//div[@class="d-flex align-items-center"]/descendant::span[@class="money buckscc-money"][1]').text
print(f'{name}:{price}')

driver.quit()


