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
    do_logout,
    start_screen_record,
    stop_screen_record,
    take_screenshot,
    tap,
)


def flow_checkout(driver, wait, screenshots, test_steps):
    print("[step] open category card")
    el4 = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.view.ViewGroup").instance(30)')
        )
    )
    el4.click()
    screenshots.append(take_screenshot(driver, f"{len(screenshots)+1:02d}_category_card"))
    add_step(test_steps, "Category card", screenshots[-1])

    print("[step] select Home")
    el5 = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Home")')))
    el5.click()

    print("[step] pick product")
    el6 = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.view.ViewGroup").instance(17)')
        )
    )
    el6.click()
    screenshots.append(take_screenshot(driver, f"{len(screenshots)+1:02d}_product_selected"))
    add_step(test_steps, "Product selected", screenshots[-1])

    print("[step] add to cart")
    el7 = wait.until(
        EC.element_to_be_clickable((AppiumBy.XPATH, '(//android.widget.TextView[@text="Add to Cart"])[1]'))
    )
    el7.click()
    screenshots.append(take_screenshot(driver, f"{len(screenshots)+1:02d}_add_to_cart"))
    add_step(test_steps, "Add to Cart", screenshots[-1])

    print("[step] go to cart")
    el8 = wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Go to Cart")'))
    )
    el8.click()

    print("[step] checkout")
    el9 = wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Checkout")'))
    )
    el9.click()
    screenshots.append(take_screenshot(driver, f"{len(screenshots)+1:02d}_checkout"))
    add_step(test_steps, "Checkout", screenshots[-1])

    print("[step] select date/time with swipes")
    tap(driver, 770, 506)
    tap(driver, 217, 954)
    screenshots.append(take_screenshot(driver, f"{len(screenshots)+1:02d}_date_time"))
    add_step(test_steps, "Date & time selection", screenshots[-1])

    print("[step] proceed to pay")
    el10 = wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Proceed to pay")'))
    )
    el10.click()

    print("[step] select Pay Later and RazorpayX")
    el1 = wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Pay Later")'))
    )
    el1.click()
    actions = ActionChains(driver)
    actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
    actions.w3c_actions.pointer_action.move_to_location(496, 1657)
    actions.w3c_actions.pointer_action.pointer_down()
    actions.w3c_actions.pointer_action.move_to_location(486, 732)
    actions.w3c_actions.pointer_action.release()
    actions.perform()

    el2 = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("RazorpayX Postpaid")')
        )
    )
    el2.click()
    time.sleep(10)
    actions = ActionChains(driver)
    actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
    actions.w3c_actions.pointer_action.move_to_location(896, 2100)
    actions.w3c_actions.pointer_action.pointer_down()
    actions.w3c_actions.pointer_action.pause(0.1)
    actions.w3c_actions.pointer_action.release()
    actions.perform()

    el3 = wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Success")'))
    )
    el3.click()
    el4 = wait.until(EC.element_to_be_clickable((AppiumBy.ID, "android:id/button1")))
    el4.click()
    el5 = wait.until(EC.element_to_be_clickable((AppiumBy.CLASS_NAME, "android.widget.ImageView")))
    el5.click()
    el6 = wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("My Profile")'))
    )
    el6.click()
    actions = ActionChains(driver)
    actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
    actions.w3c_actions.pointer_action.move_to_location(477, 1970)
    actions.w3c_actions.pointer_action.pointer_down()
    actions.w3c_actions.pointer_action.move_to_location(482, 742)
    actions.w3c_actions.pointer_action.release()
    actions.perform()

    el7 = wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Logout")'))
    )
    el7.click()
    el8 = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Yes")')))
    el8.click()
    add_step(test_steps, "Pay Later checkout completed")

    print("[flow checkout] completed")
    add_step(test_steps, "Flow checkout complete")


def main():
    run_started = datetime.utcnow()
    screenshots = []
    test_steps = []

    recorder = start_screen_record()
    driver = None
    try:
        driver, wait = create_driver()

        do_login(driver, wait, screenshots, test_steps)
        flow_checkout(driver, wait, screenshots, test_steps)
        print("[result] Checkout flow completed")
    finally:
        if driver:
            driver.quit()
        stop_screen_record(recorder)
        print(f"[report] Video: {VIDEO_LOCAL_PATH}")
        build_allure(run_started, screenshots, test_steps, "Solwer Checkout Flow", "solwer_checkout")


if __name__ == "__main__":
    main()
