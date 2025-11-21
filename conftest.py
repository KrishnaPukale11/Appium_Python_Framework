import configparser
import datetime
import inspect
import logging
import os
import re
import shutil
import sys
import time
from pathlib import Path
from urllib import request
from Config import global_var

# import allure
import pytest
# from allure_commons.types import AttachmentType
from reportportal_client import RPLogger, RPLogHandler
from _pytest.runner import TestReport

# from SiteConfig import global_var
# from Utils.allure_envi_parser import AllureEnvironmentParser

"""Log messages into reportportal report"""
import platform

if platform.system() == "Windows":
    path_divider = "\\"
else:
    path_divider = "/"


@pytest.fixture(scope="session")
def rp_logger():
    logger = logging.getLogger(__name__)
    logging.basicConfig(level=logging.INFO, format='%(message)s')
    logger = RPLogger(name="ReportPortalLogger")
    return logger


def pytest_addoption(parser):
    # parser.addoption("--browse", action="store", default="chrome", help="browser")
    # parser.addoption("--environment", action="store", default="QAEnvironment", help="environment")
    # parser.addoption("--url", action="store", default="https://google.com", help="url")
    # parser.addoption("--headless", action="store", default="false", help="headless")
    # parser.addoption("--allureReport", action="store", default="true", help="Enable allure report generation")
    # parser.addoption("--checkMail", action="store", default="false", help="check email notifications")
    parser.addini("rp_uuid", 'help', type="pathlist")
    parser.addini("rp_endpoint", 'help', type="pathlist")
    parser.addini("rp_project", 'help', type="pathlist")
    parser.addini("rp_launch", 'help', type="pathlist")
    parser.addini("rp_enable",'help', type="pathlist")


"""Retrieve the value of the command-line option"""


# @pytest.fixture()
# def browse(request):
#     return request.config.getoption("--browse")
#
#
# @pytest.fixture()
# def environment(request):
#     return request.config.getoption("--environment")
#
#
# @pytest.fixture()
# def url(request):
#     return request.config.getoption("--url")
#
#
# @pytest.fixture()
# def headless(request):
#     return request.config.getoption("--headless")
#
#
# @pytest.fixture(autouse=True)
# def allureReport(request):
#     return request.config.getoption("--allureReport")
#
#
# @pytest.fixture(autouse=True)
# def checkMail(request):
#     return request.config.getoption("--checkMail")


""" Check command line argument then generate report"""


@pytest.hookimpl()
def pytest_configure(config):
    # allureReport = config.getoption("allureReport")
    # category_name = config.getoption('-m')
    config._inicache["rp_endpoint"] = "http://reportportal.refactorq.com"
    config._inicache["rp_project"] = "superadmin_personal"
    config._inicache["rp_api_key"] = "python-framework-admin-user-api-key_TBOxBBYaQuGjdlQcWr-3KR4QJSMRehgV_-ucW8Q03ZI3XNhp56JHTmlAjaP-zdsF"
    config._inicache["rp_launch"] = "Telegram Bot Automation"
    


# @pytest.fixture(autouse=True)
# # fetch brows kind and base url then writes a dictionary of key-value pair into allure's environment.properties file
# def write_allure_enviorment(request):
#     yield
#     allureReport = request.config.getoption("allureReport")
#     if allureReport == "true":
#         browser = request.config.getoption("--browse")
#         headless = request.config.getoption("--headless")
#         env_parser = AllureEnvironmentParser("environment.properties")
#         env_parser.write_to_allure_env({"browser": browser, "headless": headless})


""" If any test case fails attach screenshot to reports"""






