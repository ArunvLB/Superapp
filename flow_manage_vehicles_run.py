from datetime import datetime
from pathlib import Path
import sys
import time

from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.support import expected_conditions as EC

if __package__ is None:  # allow running as plain script
    sys.path.append(str(Path(__file__).resolve().parent))

from solwer_common import (  # type: ignore
    VIDEO_LOCAL_PATH,
    add_step,
    build_allure,
    create_driver,
    do_login,
    start_screen_record,
    stop_screen_record,
    take_screenshot,
)


def flow_manage_vehicles(driver, wait, screenshots, test_steps):
    print("[flow 2] Manage vehicles")
    el40 = driver.find_element(by=AppiumBy.ANDROID_UIAUTOMATOR, value='new UiSelector().text("My Profile")')
    el40.click()
    actions = ActionChains(driver)
    actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
    actions.w3c_actions.pointer_action.move_to_location(515, 2003)
    actions.w3c_actions.pointer_action.pointer_down()
    actions.w3c_actions.pointer_action.move_to_location(520, 703)
    actions.w3c_actions.pointer_action.release()
    actions.perform()

    el41 = driver.find_element(by=AppiumBy.ANDROID_UIAUTOMATOR, value='new UiSelector().text("Manage Vehicles")')
    el41.click()
    el42 = driver.find_element(by=AppiumBy.ANDROID_UIAUTOMATOR, value='new UiSelector().text("Add New Vehicle")')
    el42.click()
    el43 = driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value="Maruti Suzuki")
    el43.click()
    el44 = driver.find_element(by=AppiumBy.ANDROID_UIAUTOMATOR, value='new UiSelector().text("Next")')
    el44.click()
    el45 = driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value="800")
    el45.click()
    el46 = driver.find_element(by=AppiumBy.ANDROID_UIAUTOMATOR, value='new UiSelector().text("Next")')
    el46.click()
    el47 = driver.find_element(by=AppiumBy.CLASS_NAME, value="android.widget.EditText")
    el47.send_keys("TN35AS9776")
    el48 = driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value="Manual")
    el48.click()
    actions = ActionChains(driver)
    actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
    actions.w3c_actions.pointer_action.move_to_location(525, 1893)
    actions.w3c_actions.pointer_action.pointer_down()
    actions.w3c_actions.pointer_action.move_to_location(510, 1137)
    actions.w3c_actions.pointer_action.release()
    actions.perform()

    el49 = driver.find_element(by=AppiumBy.ACCESSIBILITY_ID, value="Petrol")
    el49.click()
    el50 = driver.find_element(by=AppiumBy.ANDROID_UIAUTOMATOR, value='new UiSelector().text("Next")')
    el50.click()
    time.sleep(5)
    actions = ActionChains(driver)
    actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
    actions.w3c_actions.pointer_action.move_to_location(77, 217)
    actions.w3c_actions.pointer_action.pointer_down()
    actions.w3c_actions.pointer_action.pause(0.1)
    actions.w3c_actions.pointer_action.release()
    actions.perform()
    take_screenshot(driver, f"{len(screenshots)+1:02d}_manage_vehicle")
    el51 = wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("My Profile")'))
    )
    el51.click()
    actions = ActionChains(driver)
    actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
    actions.w3c_actions.pointer_action.move_to_location(477, 1970)
    actions.w3c_actions.pointer_action.pointer_down()
    actions.w3c_actions.pointer_action.move_to_location(482, 742)
    actions.w3c_actions.pointer_action.release()
    actions.perform()

    el52 = wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Logout")'))
    )
    el52.click()

    el53 = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Yes")')))
    el53.click()
    print("[flow 2] completed")
    add_step(test_steps, "Manage vehicles completed")


def main():
    run_started = datetime.utcnow()
    screenshots = []
    test_steps = []

    recorder = start_screen_record()
    driver = None
    try:
        driver, wait = create_driver()

        do_login(driver, wait, screenshots, test_steps)
        flow_manage_vehicles(driver, wait, screenshots, test_steps)
        print("[result] Manage Vehicles flow completed")
    finally:
        if driver:
            driver.quit()
        stop_screen_record(recorder)
        print(f"[report] Video: {VIDEO_LOCAL_PATH}")
        build_allure(run_started, screenshots, test_steps, "Solwer Manage Vehicles Flow", "solwer_manage_vehicles")


if __name__ == "__main__":
    main()
