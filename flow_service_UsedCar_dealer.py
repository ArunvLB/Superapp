"""
Appium flow: Used Car dealer journey.
All steps preserved and sequenced with clear logging.
"""

from typing import Callable, Any
import time

from appium import webdriver
from appium.options.common.base import AppiumOptions
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


def _swipe(driver, start_x: int, start_y: int, end_x: int, end_y: int):
    """Perform a basic touch swipe."""
    actions = ActionChains(driver)
    actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
    actions.w3c_actions.pointer_action.move_to_location(start_x, start_y)
    actions.w3c_actions.pointer_action.pointer_down()
    actions.w3c_actions.pointer_action.move_to_location(end_x, end_y)
    actions.w3c_actions.pointer_action.release()
    actions.perform()


def run_flow():
    options = AppiumOptions()
    options.load_capabilities(
        {
            "platformName": "Android",
            "appium:automationName": "UiAutomator2",
            "appium:deviceName": "RZCW92AQ9WD",
            "appium:udid": "RZCW92AQ9WD",
            "appium:noReset": False,
            "appium:appActivity": "com.solwer.servicepartner.MainActivity",
            "appium:appPackage": "com.solwer.servicepartner",
            "appium:ensureWebviewsHavePages": True,
            "appium:nativeWebScreenshot": True,
            "appium:newCommandTimeout": 3600,
            "appium:connectHardwareKeyboard": True,
        }
    )

    driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
    wait = WebDriverWait(driver, 40)
    step_no = 1

    def log(msg: str) -> None:
        print(f"[flow] {msg}")

    def step(name: str, func: Callable[[], Any]):
        nonlocal step_no
        log(f"STEP {step_no}: {name}")
        step_no += 1
        return func()

    def tap(x: int, y: int, note: str = "") -> None:
        log(f"tap at ({x},{y}) {note}".strip())
        actions = ActionChains(driver)
        actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
        actions.w3c_actions.pointer_action.move_to_location(x, y)
        actions.w3c_actions.pointer_action.pointer_down()
        actions.w3c_actions.pointer_action.pause(0.1)
        actions.w3c_actions.pointer_action.release()
        actions.perform()

    def wait_clickable(locator):
        return wait.until(EC.element_to_be_clickable(locator))

    def wait_acc_id(acc_id: str):
        log(f"wait for accessibility id: {acc_id}")
        return wait_clickable((AppiumBy.ACCESSIBILITY_ID, acc_id))

    def wait_ui_automator(selector: str):
        log(f"wait for UIAutomator selector: {selector}")
        return wait_clickable((AppiumBy.ANDROID_UIAUTOMATOR, selector))

    def wait_class(cls: str):
        log(f"wait for class: {cls}")
        return wait_clickable((AppiumBy.CLASS_NAME, cls))

    def wait_text(text: str):
        log(f"wait for text: {text}")
        return wait_clickable((AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{text}")'))

    try:
        step("Allow permission", lambda: wait_clickable((AppiumBy.ID, "com.android.permissioncontroller:id/permission_allow_button")).click())
        step("Enter mobile number", lambda: wait_class("android.widget.EditText").send_keys("8825481068"))
        step("Select Used Car Dealer", lambda: wait_acc_id("Used Car Dealer").click())
        step("Click ViewGroup instance 17", lambda: wait_ui_automator('new UiSelector().className("android.view.ViewGroup").instance(17)').click())
        step("Tap 530,2172", lambda: tap(530, 2172))
        time.sleep(10)
        step("Tap 501,1483", lambda: tap(501, 1483))
        step("Tap 515,1498", lambda: tap(515, 1498))
        step("Tap 486,631", lambda: tap(486, 631))
        step("UI settle", lambda: time.sleep(5))
        step("Click Interested", lambda: wait_acc_id("Interested").click())
        step("Swipe 573,1902 -> 583,578", lambda: _swipe(driver, 573, 1902, 583, 578))
        step("Click Start Manual Inspection", lambda: wait_acc_id("Start Manual Inspection").click())
        step("Click Purchase Vehicle", lambda: wait_acc_id("Purchase Vehicle").click())
        time.sleep(10)
        step("Navigate up", lambda: wait_acc_id("Navigate up").click())
        step("Swipe 833,274 -> 246,279", lambda: _swipe(driver, 833, 274, 246, 279))
        step("Swipe 236,289 -> 891,284", lambda: _swipe(driver, 236, 289, 891, 284))
        step("Swipe 915,173 -> 289,183", lambda: _swipe(driver, 915, 173, 289, 183))
        step("Click Rejected", lambda: wait_acc_id("Rejected").click())
        step("Select Sold Out", lambda: wait_text("Sold Out").click())
        step("Open Profile", lambda: wait_text("Profile").click())
        step("Swipe 462,1763 -> 405,650", lambda: _swipe(driver, 462, 1763, 405, 650))
        step("Logout", lambda: wait_acc_id("Logout").click())
        step("Confirm Yes", lambda: wait_acc_id("Yes").click())

    except TimeoutException as e:
        log(f"TimeoutException at step: {e.msg}")
        try:
            driver.save_screenshot("flow_failure.png")
            log("Saved screenshot: flow_failure.png")
        except Exception as scr_err:
            log(f"Could not save screenshot: {scr_err}")
        raise
    finally:
        driver.quit()


if __name__ == "__main__":
    run_flow()
