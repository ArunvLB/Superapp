"""
run_all_flows.py
Runs all three Solwer flows sequentially in a single Appium session and
writes three separate Allure result entries so each flow appears as its
own test case in the combined report.

Usage:
    python run_all_flows.py

Then serve the report:
    npx allure serve reports\\recordings\\allure-results
"""
import shutil
import sys
from datetime import datetime
from pathlib import Path

if __package__ is None:
    sys.path.append(str(Path(__file__).resolve().parent))

from solwer_common import (  # type: ignore
    ALLURE_DIR,
    VIDEO_LOCAL_PATH,
    add_step,
    build_allure,
    create_driver,
    do_login,
    restart_app,
    start_screen_record,
    stop_screen_record,
    take_screenshot,
)

# Import the individual flow functions (not their main() entry points)
from flow_checkout_run import flow_checkout  # type: ignore
from flow_quick_quote_run import flow_quick_quote  # type: ignore
from flow_manage_vehicles_run import flow_manage_vehicles  # type: ignore


def main():
    # ── Clean previous results so they don't mix with this run ──────────
    if ALLURE_DIR.exists():
        shutil.rmtree(ALLURE_DIR)
    ALLURE_DIR.mkdir(parents=True, exist_ok=True)

    recorder = start_screen_record()
    driver = None

    try:
        driver, wait = create_driver()

        # ── Flow 1: Checkout ────────────────────────────────────────────
        run_started_1 = datetime.utcnow()
        screenshots_1, steps_1 = [], []
        print("\n" + "=" * 50)
        print("[runner] Starting Flow 1: Checkout")
        print("=" * 50)
        do_login(driver, wait, screenshots_1, steps_1)
        flow_checkout(driver, wait, screenshots_1, steps_1)
        print("[runner] Flow 1 complete")

        # ── Force-restart app before Flow 3 ──────────────────────────
        restart_app(driver)

        # ── Flow 3: Manage Vehicles ─────────────────────────────────────
        run_started_3 = datetime.utcnow()
        screenshots_3, steps_3 = [], []
        print("\n" + "=" * 50)
        print("[runner] Starting Flow 3: Manage Vehicles")
        print("=" * 50)
        do_login(driver, wait, screenshots_3, steps_3)
        flow_manage_vehicles(driver, wait, screenshots_3, steps_3)
        print("[runner] Flow 3 complete")

        # ── Force-restart app before Flow 2 ──────────────────────────
        restart_app(driver)

        # ── Flow 2: Quick Quote ─────────────────────────────────────────
        run_started_2 = datetime.utcnow()
        screenshots_2, steps_2 = [], []
        print("\n" + "=" * 50)
        print("[runner] Starting Flow 2: Quick Quote")
        print("=" * 50)
        do_login(driver, wait, screenshots_2, steps_2)
        flow_quick_quote(driver, wait, screenshots_2, steps_2)
        print("[runner] Flow 2 complete")

    finally:
        if driver:
            driver.quit()
        stop_screen_record(recorder)
        print(f"\n[runner] Video saved to: {VIDEO_LOCAL_PATH}")

    # ── Write Allure results (one entry per flow) ────────────────────────
    # The video is shared across all flows — each result will embed it.
    build_allure(run_started_1, screenshots_1, steps_1,
                 "Solwer Checkout Flow",        "solwer_checkout")
    build_allure(run_started_2, screenshots_2, steps_2,
                 "Solwer Quick Quote Flow",     "solwer_quick_quote")
    build_allure(run_started_3, screenshots_3, steps_3,
                 "Solwer Manage Vehicles Flow", "solwer_manage_vehicles")

    print("\n[runner] All flows finished. Serve the report with:")
    print(f"         npx allure serve {ALLURE_DIR}")


if __name__ == "__main__":
    main()
