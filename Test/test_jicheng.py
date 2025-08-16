from datetime import datetime

import allure
import ddt
import pytest
from selenium import webdriver
from Page.BasePage import BasePage
from Page.LoginPage import LoginPage
from Page.JichengPage import JichengPage
from time import sleep
@ddt.ddt
@allure.feature("集成测试模块")
class TestUserLogin():
    data=[{"djp":"BP8001","zwh":"32A","ass":"登机牌 BP8001 的座位信息已从 15A 修改为 32A！"},
          {"djp":"BP8002","zwh":"16B","ass":"登机牌 BP8002 的座位信息已从 15A 修改为 16B！"},
          {"djp":"BP8003","zwh":"32Z","ass":"座位号格式不正确！应为数字加字母（A-F）的组合。"},
          {"djp":"BP8004","zwh":"55D","ass":"登机牌 BP8004 的座位信息已从 15A 修改为 55D！"},
          {"djp":"BP8005","zwh":"  ","ass":"座位号格式不正确！应为数字加字母（A-F）的组合。"}]
    @allure.story("申请登机牌后修改座位信息测试")
    @allure.title("申请登机牌后修改座位信息成功、失败")
    @pytest.mark.parametrize("case",data)
    def test_web_integration_boarding_pass_apply_and_edit(self,case):
        with allure.step("打开浏览器"):
            driver=webdriver.Chrome()
            login=LoginPage(driver)
            jc=JichengPage(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录按钮"):
            login.cl_but()
        with allure.step("点击集成测试"):
            jc.cl_jicheng()
        with allure.step("输入登机牌编号"):
            jc.set_bianhao(case["djp"])
        with allure.step("输入新座位"):
            jc.set_bianhao(case['zwh'])
        with allure.step("点击确定"):
            jc.cl_but()

        sleep(2)
        with allure.step("断言"):
            assert jc.dy_dy()== case["ass"]
        allure.attach(driver.get_screenshot_as_png(),datetime.now().strftime('%Y年%m月%d日 %H:%M:%S'),allure.attachment_type.PNG)
        driver.quit()

    data2 = [{"xlp": "LP5001", "zjhb": "CX345", "ass": "行李牌 LP5001 的转机信息已添加！转机航班：CX345，转机时间：22:22"},
            {"djp": "LP5002", "zjhb": "CX9999999 ", "ass": "转机航班号格式不正确！应为2-3个大写字母加1-4个数字。"},
            {"djp": "LP5003", "zjhb": "ES101 ", "ass": "行李牌 LP5003 的转机信息已添加！转机航班：ES101，转机时间：22:22"},
            {"djp": "LP5004", "zjhb": "   ", "ass": "转机航班号格式不正确！应为2-3个大写字母加1-4个数字。"}]

    @allure.story("申请登机牌后修改座位信息测试")
    @allure.title("申请登机牌后修改座位信息成功、失败")
    @pytest.mark.parametrize("case", data2)
    def test_web_integration_boarding_pass_apply_and_edit(self, case):
        with allure.step("打开浏览器"):
            driver = webdriver.Chrome()
            login = LoginPage(driver)
            jc = JichengPage(driver)
        with allure.step("输入用户名"):
            login.set_name("admin")
        with allure.step("输入密码"):
            login.set_pas("123456")
        with allure.step("点击登录按钮"):
            login.cl_but()
        with allure.step("点击集成测试"):
            jc.cl_jicheng()
        with allure.step("点击转机航班"):
            jc.zjxx()
        with allure.step("输入行李编号"):
            jc.set_bianhao2(case["xlp"])
        with allure.step("输入航班号"):
            jc.set_hbh(case['zjhb'])
        with allure.step("输入转机时间"):
            jc.set_hbh("2222")
        with allure.step("点击确定"):
            jc.cl_but2()
        sleep(2)
        with allure.step("断言"):
            assert jc.dy_dy2() == case["ass"]
        allure.attach(driver.get_screenshot_as_png(), datetime.now().strftime('%Y年%m月%d日 %H:%M:%S'),
                      allure.attachment_type.PNG)
        driver.quit()