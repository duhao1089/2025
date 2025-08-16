from datetime import datetime

import allure
import pytest
from selenium import webdriver
from Page.BasePage import BasePage
from Page.LoginPage import LoginPage
from Page.OperatePage import OperatePage
from time import sleep

@allure.feature("登机牌模块")
class TestUserLogin():
    @allure.story("申请登记牌测试")
    @allure.title("申请成功")


    def test_web_boarding_pass_apply(self):
        with allure.step("打开浏览器"):
            driver=webdriver.Chrome()
            login=LoginPage(driver)
            oper=OperatePage(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录按钮"):
            login.cl_but()
        with allure.step("点击登机牌申请"):
            oper.set_djpgl()
        with allure.step("输入乘客姓名"):
            oper.set_ckname("江家伍")
        with allure.step("输入航班号"):
            oper.set_hbh("CA4533")
        with allure.step("点击申请"):
            oper.cl_but()
        sleep(2)
        with allure.step("断言"):
            assert oper.dy_dy() in "成功"
        allure.attach(driver.get_screenshot_as_png(),datetime.now().strftime('%Y年%m月%d日 %H:%M:%S'),allure.attachment_type.PNG)
        driver.quit()

    def test_web_boarding_pass_cancel(self):
        with allure.step("打开浏览器"):
            driver = webdriver.Chrome()
            login = LoginPage(driver)
            oper = OperatePage(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录按钮"):
            login.cl_but()
        with allure.step("点击取消登机牌申请"):
            oper.cl_quxiao()
        with allure.step("输入登机牌编号"):
            oper.set_bianhao("BP010")
        with allure.step("点击取消"):
            oper.cl_but2()
        sleep(2)
        with allure.step("断言"):
            assert oper.dy_dy2() in "取消"
        allure.attach(driver.get_screenshot_as_png(), datetime.now().strftime('%Y年%m月%d日 %H:%M:%S'),
                      allure.attachment_type.PNG)
        driver.quit()

    def test_web_luggage_pass_apply(self):
        with allure.step("打开浏览器"):
            driver = webdriver.Chrome()
            login = LoginPage(driver)
            oper = OperatePage(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录按钮"):
            login.cl_but()
        with allure.step("点击申请行李牌"):
            oper.cl_xlp()
        with allure.step("输入乘客姓名"):
            oper.set_bianhao("江家伍")
        with allure.step("输入重量"):
            oper.set_bianhao("10")
        with allure.step("点击申请"):
            oper.cl_but3()
        sleep(2)
        with allure.step("断言"):
            assert oper.dy_dy3() in "成功"
        allure.attach(driver.get_screenshot_as_png(), datetime.now().strftime('%Y年%m月%d日 %H:%M:%S'),
                      allure.attachment_type.PNG)
        driver.quit()

    def test_web_transfer_search(self):
        with allure.step("打开浏览器"):
            driver = webdriver.Chrome()
            login = LoginPage(driver)
            oper = OperatePage(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录按钮"):
            login.cl_but()
        with allure.step("点击转机查询"):
            oper.cl_zjcx()
        with allure.step("输入乘客姓名"):
            oper.set_ckname3("江家伍")
        with allure.step("输入出发点"):
            oper.set_cfd("成都")
        with allure.step("输入目的地"):
            oper.set_md("上海")
        with allure.step("点击申请"):
            oper.cl_but4()
        sleep(2)
        with allure.step("断言"):
            assert oper.dy_dy4() in "转机信息查询结果"
        allure.attach(driver.get_screenshot_as_png(), datetime.now().strftime('%Y年%m月%d日 %H:%M:%S'),
                      allure.attachment_type.PNG)
        driver.quit()
