from selenium import webdriver
from selenium.webdriver.common.by import By

from Page.BasePage import BasePage



name=(By.XPATH,'//*[@id="username"]')
pas=(By.XPATH,'//*[@id="password"]')
but=(By.XPATH,'//*[@id="loginForm"]/button')
dy=(By.XPATH,'//*[@id="main-section"]/header/h1')

class LoginPage(BasePage):
    def set_name(self,value):
        self.set_el(name,value)

    def set_pas(self,value):
        self.set_el(pas,value)

    def cl_but(self):
        self.cl_el(but)
    def dy_dy(self):
        self.dy_el(dy)

