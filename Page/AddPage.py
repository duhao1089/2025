from selenium import webdriver
from selenium.webdriver.common.by import By

from Page.BasePage import BasePage



hbgl=(By.CLASS_NAME,'active')
hbh=(By.ID,'domestic-flight-number')
cfcs=(By.XPATH,'//*[@id="domestic-departure"]')
ddcs=(By.XPATH,'//*[@id="domestic-arrival"]')
month=(By.XPATH,'//*[@id="domestic-date"]')
time=(By.XPATH,'//*[@id="domestic-date"]')
but=(By.XPATH,'//*[@id="domesticFlightForm"]/button')
dy=(By.XPATH,'//*[@id="domestic-message"]')



gjhb=(By.XPATH,'//*[@id="flight-management"]/div[1]/button[2]')
hbh2=(By.XPATH,'//*[@id="international-flight-number"]')
cfcs2=(By.XPATH,'//*[@id="international-departure"]')
ddcs2=(By.XPATH,'//*[@id="international-arrival"]')
month2=(By.XPATH,'//*[@id="international-date"]')
time2=(By.XPATH,'//*[@id="international-time"]')
gj=(By.XPATH,'//*[@id="international-country"]')
but2=(By.XPATH,'//*[@id="internationalFlightForm"]/button')
dy2=(By.XPATH,'//*[@id="international-message"]')



xg=(By.XPATH,'//*[@id="flight-management"]/div[1]/button[3]')
hbh3=(By.XPATH,'//*[@id="modify-flight-number"]')
month3=(By.XPATH,'//*[@id="new-date"]')
but3=(By.XPATH,'//*[@id="modifyFlightDateForm"]/button')
dy3=(By.XPATH,'//*[@id="modify-date-message"]')
class AddPage(BasePage):

    #国内
    def set_hbgl(self):
        self.cl_el(hbgl)
    def set_hbh(self,value):
        self.set_el(hbh,value)

    def set_cfcs(self,value):
        self.set_el(cfcs,value)
    def set_ddcs(self,value):
        self.set_el(ddcs,value)
    def set_month(self,value):
        self.set_el(month,value)

    def set_time(self,value):
        self.set_el(time,value)
    def cl_but(self):
        self.cl_el(but)
    def dy_dy(self):
        self.dy_el(dy)
    #国际
    def cl_gjhb(self):
        self.cl_el(gjhb)
    def set_hbh2(self,value):
        self.set_el(hbh2,value)

    def set_cfcs2(self,value):
        self.set_el(cfcs2,value)
    def set_ddcs2(self,value):
        self.set_el(ddcs2,value)
    def set_month2(self,value):
        self.set_el(month2,value)

    def set_time2(self,value):
        self.set_el(time2,value)

    def set_gj(self,value):
        self.set_el(gj,value)
    def cl_but2(self):
        self.cl_el(but2)
    def dy_dy2(self):
        self.dy_el(dy2)
    #修改
    def cl_xg(self):
        self.cl_el(xg)
    def set_hbh3(self, value):
        self.set_el(hbh, value)
    def set_month3(self,value):
        self.set_el(month,value)
    def cl_but3(self):
        self.cl_el(but3)
    def dy_dy3(self):
        self.dy_el(dy3)
