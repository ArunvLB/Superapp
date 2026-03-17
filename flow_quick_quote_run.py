from datetime import datetime
from pathlib import Path
import sys
import time
import random
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.support import expected_conditions as EC

sys.path.append(str(Path(__file__).resolve().parent))  # allow running as plain script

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


def flow_quick_quote(driver, wait, screenshots, test_steps):
    print("[flow 1] Quick Quote estimation")
    step_no = 1

    def step(name: str, func):
        nonlocal step_no
        print(f"[flow 1] STEP {step_no}: {name}")
        step_no += 1
        return func()

    def random_plate():
        # Format: TN00AZ0000 where zeros are randomized digits
        return f"TN{random.randint(10,99)}AZ{random.randint(1000,9999)}"

    step(
        "Open My Estimations",
        lambda: wait.until(
            EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("My Estimations")'))
        ).click(),
    )

    step(
        "Open Quick Quote",
        lambda: wait.until(
            EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Quick Quote")'))
        ).click(),
    )

    el7 = wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME, "android.widget.EditText")))
    plate_number = random_plate()
    print(f"[flow 1] Generated plate: {plate_number}")
    step("Enter plate", lambda: el7.send_keys(plate_number))

    step(
        "Continue",
        lambda: wait.until(
            EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Continue")'))
        ).click(),
    )
   
    step(
        "Open year dropdown",
        lambda: wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.XPATH, '//android.widget.TextView[@text="Year"]')
            )
        ).click(),
    )

    step("Select year 2024", lambda: wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "2024"))
    ).click())

    step("Open month dropdown", lambda: wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Month")'))
    ).click())

    step("Select month 04", lambda: wait.until(
        EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "04"))
    ).click())

    step("Open brand dropdown", lambda: wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Brand")'))
    ).click())

    step("Select brand AUDI", lambda: wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("AUDI")'))
    ).click())
    step("Open model dropdown", lambda: wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Model")'))
    ).click())

    step("Select model A6", lambda: wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("A6")'))
    ).click())

    step("Open variant dropdown", lambda: wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Variant")'))
    ).click())

    step("Select variant 45 TFSI PREMIUM PLUS", lambda: wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("45 TFSI PREMIUM PLUS")'))
    ).click())

    step("Open color dropdown", lambda: wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Color")'))
    ).click())

    step("Select color Aqua Tint", lambda: wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Aqua Tint")'))
    ).click())

    step("Open city dropdown", lambda: wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("RTO Location")'))
    ).click())

    step("Select city CHENNAI", lambda: wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("CHENNAI")'))
    ).click())

    step("KM", lambda: wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("KM Driven")')))
    ).send_keys("12000")
    # def enter_estimate():
    #     el23 = wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME, "android.widget.EditText")))
    #     el23.click()
    #     el23.send_keys("12000")
    

    def tap_continue_bottom():
        actions = ActionChains(driver)
        actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
        actions.w3c_actions.pointer_action.move_to_location(443, 1777)
        actions.w3c_actions.pointer_action.pointer_down()
        actions.w3c_actions.pointer_action.move_to_location(462, 525)
        actions.w3c_actions.pointer_action.release()
        actions.perform()

    step("Tap bottom continue", tap_continue_bottom)

    step(
        "Open ownership dropdown",
        lambda: wait.until(
            EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("No. of Owners")'))
        ).click(),
    )

    step(
        "Select 1st owner",
        lambda: wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("1")'))).click(),
    )
    actions = ActionChains(driver)
    actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
    actions.w3c_actions.pointer_action.move_to_location(549, 1738)
    actions.w3c_actions.pointer_action.pointer_down()
    actions.w3c_actions.pointer_action.move_to_location(530, 814)
    actions.w3c_actions.pointer_action.release()
    actions.perform()
    step("Start Estimation", lambda: wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Start Estimation")'))
    ).click())
    time.sleep(10)
    step(
        "Sell Now",
        lambda: wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Sell Now"))
        ).click(),
    )

    step("Sleep 10s post sell", lambda: time.sleep(10))

    step(
        "Open My Profile",
        lambda: wait.until(
            EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("My Profile")'))
        ).click(),
    )

    def swipe_profile():
        actions = ActionChains(driver)
        actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
        actions.w3c_actions.pointer_action.move_to_location(559, 1931)
        actions.w3c_actions.pointer_action.pointer_down()
        actions.w3c_actions.pointer_action.move_to_location(597, 616)
        actions.w3c_actions.pointer_action.release()
        actions.perform()

    step("Swipe profile", swipe_profile)

    step(
        "Logout",
        lambda: wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Logout"))
        ).click(),
    )

    step(
        "Confirm logout",
        lambda: wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, "Yes"))
        ).click(),
    )

    take_screenshot(driver, f"{len(screenshots)+1:02d}_quick_quote")
    print("[flow 1] completed")
    add_step(test_steps, "Quick Quote completed")


def main():
    run_started = datetime.utcnow()
    screenshots = []
    test_steps = []

    recorder = start_screen_record()
    driver = None
    try:
        driver, wait = create_driver()

        do_login(driver, wait, screenshots, test_steps)
        flow_quick_quote(driver, wait, screenshots, test_steps)
        print("[result] Quick Quote flow completed")
    finally:
        if driver:
            driver.quit()
        stop_screen_record(recorder)
        print(f"[report] Video: {VIDEO_LOCAL_PATH}")
        build_allure(run_started, screenshots, test_steps, "Solwer Quick Quote Flow", "solwer_quick_quote")


if __name__ == "__main__":
    main()
