import datetime
import json
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys


def wish_birth(name):
    return "Happy Birthday " + name.split(" ")[0] + "!! 🎉"


def getJsonData(data, attr_ret, attr1, attr2, val1, val2):
    retv = []
    for i in data:
        if i[attr1] == val1 and i[attr2] == val2:
            retv.append(i[attr_ret])
    return retv


# Load JSON properly
with open("birthdays.json", "r") as file:
    data = json.load(file)

print("Script Running...")


# SAFE LOOP (no infinite hang)
namev = []
while True:
    now = datetime.datetime.now()

    namev = getJsonData(
        data,
        "name",
        "birth_month",
        "birth_date",
        str(now.month),
        str(now.day)
    )

    print("Checking birthdays... Found:", namev)

    if len(namev) > 0:
        break

    time.sleep(10)


# Chrome setup (FIXED)
options = webdriver.ChromeOptions()
options.add_argument("user-data-dir=YOUR_CHROME_PROFILE_PATH")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

driver.get("https://web.whatsapp.com/")
time.sleep(20)

print("WhatsApp Loaded")
print("Sending messages to:", namev)


# SEND MESSAGE
for contact in namev:
    try:
        search_box = driver.find_element(By.XPATH, '//div[@contenteditable="true"]')
        search_box.send_keys(contact)
        time.sleep(2)
        search_box.send_keys(Keys.ENTER)

        time.sleep(2)

        msg_box = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
        msg_box.send_keys(wish_birth(contact))
        msg_box.send_keys(Keys.ENTER)

        print("Message sent to:", contact)

    except Exception as e:
        print("Error:", e)

driver.quit()