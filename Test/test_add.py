from datetime import datetime

import allure
import pytest
from selenium import webdriver
from Page.BasePage import BasePage
from Page.LoginPage import LoginPage
from Page.AddPage import AddPage
from time import sleep

@allure.feature("航班管理模块")
class TestFlightManage():
    @allure.story("添加国内航班")
    @allure.title("登录成功")

    def test_web_add_local_flight(self):
        with allure.step("打开浏览器"):
            driver=webdriver.Chrome()
            login=LoginPage(driver)
            add=AddPage(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录按钮"):
            login.cl_but()
        with allure.step("点击航班管理"):
            add.set_hbgl()
        with allure.step("输入航班号"):
            add.set_hbh("AD7845")
        with allure.step("输入出发城市"):
            add.set_cfcs("成都")
        with allure.step("输入到达城市"):
            add.set_cfcs("北京")
        with allure.step("输入日期"):
            add.set_month("0020260222")
        with allure.step("输入时间"):
            add.set_time("2222")
        with allure.step("点击添加按钮"):
            add.cl_but()
        sleep(2)
        with allure.step("断言"):
            assert "成功" in add.dy_dy()
        allure.attach(driver.get_screenshot_as_png(),datetime.now().strftime('%Y年%m月%d日 %H:%M:%S'),allure.attachment_type.PNG)
        driver.quit()

    @allure.story("添加国际航班")
    @allure.title("登录成功")
    def test_web_add_international_flight(self):
        with allure.step("打开浏览器"):
            driver = webdriver.Chrome()
            login = LoginPage(driver)
            add = AddPage(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录按钮"):
            login.cl_but()
        with allure.step("点击航班管理"):
            add.set_hbgl()
        with allure.step("点击国际航班"):
            add.cl_gjhb()
        with allure.step("输入航班号"):
            add.set_hbh2("AD7845")
        with allure.step("输入出发城市"):
            add.set_cfcs2("成都")
        with allure.step("输入到达城市"):
            add.set_cfcs2("北京")
        with allure.step("输入日期"):
            add.set_month2("0020260222")
        with allure.step("输入时间"):
            add.set_time2("2222")
        with allure.step("输入国家"):
            add.set_gj("美国")
        with allure.step("点击添加按钮"):
            add.cl_but2()
        sleep(2)
        with allure.step("断言"):
            assert "成功" in add.dy_dy2()
        allure.attach(driver.get_screenshot_as_png(), datetime.now().strftime('%Y年%m月%d日 %H:%M:%S'),
                      allure.attachment_type.PNG)
        driver.quit()

    @allure.story("修改航班")
    @allure.title("修改成功")
    def test_web_edit_flight_datetime(self):
        with allure.step("打开浏览器"):
            driver = webdriver.Chrome()
            login = LoginPage(driver)
            add = AddPage(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录按钮"):
            login.cl_but()
        with allure.step("点击航班管理"):
            add.set_hbgl()
        with allure.step("点击修改航班"):
            add.cl_xg()
        with allure.step("输入航班号"):
            add.set_hbh2("CA4533")
        with allure.step("输入日期"):
            add.set_month3("0020260222")
        with allure.step("点击添加按钮"):
            add.cl_but3()
        sleep(2)
        with allure.step("断言"):
            assert "成功" in add.dy_dy2()
        allure.attach(driver.get_screenshot_as_png(), datetime.now().strftime('%Y年%m月%d日 %H:%M:%S'),
                      allure.attachment_type.PNG)
        driver.quit()
