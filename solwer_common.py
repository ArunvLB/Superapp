import json
import shutil
import subprocess
import time
import uuid
from datetime import datetime
from pathlib import Path

from appium import webdriver
from appium.options.common.base import AppiumOptions
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput


DEVICE_UDID = "RZCW92AQ9WD"
APP_URL = "http://127.0.0.1:4723"
OUTPUT_DIR = Path("reports/recordings")
VIDEO_DEVICE_PATH = "/sdcard/solwer_run.mp4"
VIDEO_LOCAL_PATH = OUTPUT_DIR / "solwer_run.mp4"
ALLURE_DIR = OUTPUT_DIR / "allure-results"


def start_screen_record():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    cmd = [
        "adb",
        "-s",
        DEVICE_UDID,
        "shell",
        "screenrecord",
        "--time-limit=300",
        VIDEO_DEVICE_PATH,
    ]
    return subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def stop_screen_record(proc: subprocess.Popen):
    subprocess.run(["adb", "-s", DEVICE_UDID, "shell", "pkill", "-l2", "screenrecord"], check=False)
    time.sleep(1.5)

    if proc and proc.poll() is None:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()

    subprocess.run(["adb", "-s", DEVICE_UDID, "pull", VIDEO_DEVICE_PATH, str(VIDEO_LOCAL_PATH)], check=False)
    subprocess.run(["adb", "-s", DEVICE_UDID, "shell", "rm", VIDEO_DEVICE_PATH], check=False)


def take_screenshot(driver, name: str):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / f"{name}.png"
    driver.save_screenshot(str(path))
    print(f"[screenshot] {path}")
    return path


def tap(driver, x, y):
    actions = ActionChains(driver)
    actions.w3c_actions = ActionBuilder(driver, mouse=PointerInput(interaction.POINTER_TOUCH, "touch"))
    actions.w3c_actions.pointer_action.move_to_location(x, y)
    actions.w3c_actions.pointer_action.pointer_down()
    actions.w3c_actions.pointer_action.pause(0.1)
    actions.w3c_actions.pointer_action.release()
    actions.perform()


def add_step(steps: list, name: str, attachment=None):
    steps.append({"name": name, "attachment": attachment, "time": datetime.utcnow().isoformat() + "Z"})


def do_login(driver, wait, screenshots, test_steps):
    print("[step] enter phone")
    el1 = wait.until(EC.presence_of_element_located((AppiumBy.CLASS_NAME, "android.widget.EditText")))
    el1.send_keys("8825481068")
    screenshots.append(take_screenshot(driver, f"{len(screenshots)+1:02d}_phone_entered"))
    add_step(test_steps, "Phone entered", screenshots[-1])

    print("[step] tap login")
    el2 = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.view.ViewGroup").instance(12)')
        )
    )
    el2.click()
    screenshots.append(take_screenshot(driver, f"{len(screenshots)+1:02d}_login_tapped"))
    add_step(test_steps, "Login tapped", screenshots[-1])

    print("[step] wait 10s and tap Get OTP")
    time.sleep(10)
    el3 = wait.until(EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Get OTP")')))
    el3.click()
    screenshots.append(take_screenshot(driver, f"{len(screenshots)+1:02d}_get_otp"))
    add_step(test_steps, "Get OTP", screenshots[-1])
    time.sleep(10)
    print("[step] tap spacer (coordinate)")
    tap(driver, 477, 1483)
    add_step(test_steps, "Spacer tapped")


def do_logout(driver, wait, screenshots, test_steps):
    print("[step] logout")
    logout_wait = WebDriverWait(driver, wait._timeout, ignored_exceptions=(StaleElementReferenceException,))
    el17 = logout_wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Logout")'))
    )
    el17.click()
    el18 = logout_wait.until(
        EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Yes")'))
    )
    el18.click()
    shots_name = f"{len(screenshots)+1:02d}_logout_done"
    screenshots.append(take_screenshot(driver, shots_name))
    add_step(test_steps, "Logout done", screenshots[-1])


def restart_app(driver):
    """Hard restart the app using ADB to ensure no background processes remain."""
    package = "com.solwer.customer"
    activity = "com.solwer.customer.MainActivity"
    
    print(f"[runner] Force-stopping {package}...")
    subprocess.run(["adb", "-s", DEVICE_UDID, "shell", "am", "force-stop", package], check=False)
    time.sleep(2)
    
    print(f"[runner] starting {package}...")
    subprocess.run(["adb", "-s", DEVICE_UDID, "shell", "am", "start", "-n", f"{package}/{activity}"], check=False)
    time.sleep(5) # Wait for app to initialize
    print("[runner] App restarted.")


def create_driver():
    options = AppiumOptions()
    options.load_capabilities(
        {
            "platformName": "Android",
            "appium:automationName": "UiAutomator2",
            "appium:deviceName": DEVICE_UDID,
            "appium:udid": DEVICE_UDID,
            "appium:appPackage": "com.solwer.customer",
            "appium:appActivity": "com.solwer.customer.MainActivity",
            "appium:noReset": True,
            "appium:newCommandTimeout": 3600,
            "appium:connectHardwareKeyboard": True,
        }
    )
    driver = webdriver.Remote(APP_URL, options=options)
    wait = WebDriverWait(driver, 40)
    return driver, wait


def build_allure(run_started: datetime, screenshots, test_steps, result_name: str, history_id: str):
    ALLURE_DIR.mkdir(parents=True, exist_ok=True)

    attachments = []
    shot_map = {}

    if VIDEO_LOCAL_PATH.exists():
        video_name = f"{uuid.uuid4()}.mp4"
        video_copy = ALLURE_DIR / video_name
        shutil.copyfile(VIDEO_LOCAL_PATH, video_copy)
        attachments.append({"name": "Screenrecord", "source": video_name, "type": "video/mp4"})

    for shot in screenshots:
        if shot and Path(shot).exists():
            shot_name = f"{uuid.uuid4()}.png"
            shot_copy = ALLURE_DIR / shot_name
            shutil.copyfile(shot, shot_copy)
            attachments.append({"name": Path(shot).name, "source": shot_name, "type": "image/png"})
            shot_map[shot] = shot_name

    result = {
        "uuid": str(uuid.uuid4()),
        "historyId": history_id,
        "fullName": result_name,
        "name": result_name,
        "status": "passed",
        "stage": "finished",
        "start": int(run_started.timestamp() * 1000),
        "stop": int(datetime.utcnow().timestamp() * 1000),
        "steps": [],
        "attachments": attachments,
    }

    for step in test_steps:
        step_entry = {
            "name": step["name"],
            "status": "passed",
            "stage": "finished",
            "attachments": [],
        }
        if step.get("attachment") and step["attachment"] in shot_map:
            step_entry["attachments"].append(
                {"name": Path(step["attachment"]).name, "source": shot_map[step["attachment"]], "type": "image/png"}
            )
        result["steps"].append(step_entry)

    result_path = ALLURE_DIR / f"{result['uuid']}-result.json"
    with result_path.open("w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)

    print(f"[allure] Raw results ready at {ALLURE_DIR}. Run: allure serve {ALLURE_DIR}")
