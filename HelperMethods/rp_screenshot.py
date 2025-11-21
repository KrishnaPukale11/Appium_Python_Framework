import pytest
from selenium import webdriver
import os
from time import sleep


class RPHelper:

    def take_screenshot(driver, name="screenshot"):
        screenshot_path = f"{name}.png"
        driver.save_screenshot(screenshot_path)
        return screenshot_path

    def attach_screenshot_to_reportportal(screenshot_path):
        # Attach the screenshot to ReportPortal through pytest-reportportal plugin
        try:
            from reportportal_client import ReportPortalService
            from reportportal_client.helpers import ItemStatus

            # Initialize the ReportPortal client
            rp_service = ReportPortalService(
                endpoint="http://reportportal.refactorq.com",
                project="superadmin_personal",
                token="python-framework-admin-user-api-key_TBOxBBYaQuGjdlQcWr-3KR4QJSMRehgV_-ucW8Q03ZI3XNhp56JHTmlAjaP-zdsF",
                launch="Telegram Bot Automation"
            )

            with open(screenshot_path, 'rb') as screenshot_file:
                rp_service.log(
                    status=ItemStatus.PASSED,  # Or FAILED depending on the test result
                    message="Test completed successfully",
                    attachment=screenshot_file.read(),
                    attachment_type="image/png"
                )
            print(f"Screenshot uploaded to ReportPortal: {screenshot_path}")
        except Exception as e:
            print(f"Error uploading screenshot to ReportPortal: {e}")