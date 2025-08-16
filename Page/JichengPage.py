from selenium import webdriver
from selenium.webdriver.common.by import By
from Page.BasePage import BasePage



jicheng=(By.XPATH,'//*[@id="main-section"]/nav/ul/li[4]/a')
bianhao=(By.XPATH,'//*[@id="modify-seat-boarding-id"]')
zwh=(By.XPATH,'//*[@id="new-seat"]')
but=(By.XPATH,'//*[@id="modifySeatForm"]/button')
dy=(By.XPATH,'//*[@id="modify-seat-message"]')


zjxx=(By.XPATH,'//*[@id="integration-test"]/div[1]/button[2]')
bianhao2=(By.XPATH,'//*[@id="transfer-luggage-id"]')
hbh=(By.XPATH,'//*[@id="transfer-flight"]')
time=(By.XPATH,'//*[@id="transfer-time"]')
but2=(By.XPATH,'//*[@id="addTransferInfoForm"]/button')
dy2=(By.XPATH,'//*[@id="add-transfer-message"]')
class JichengPage(BasePage):
    def cl_jicheng(self):
        self.cl_el(jicheng)
    def set_bianhao(self,value):
        self.set_el(bianhao,value)
    def set_zwh(self,value):
        self.set_el(zwh,value)
    def cl_but(self):
        self.cl_el(but)
    def dy_dy(self):
        self.dy_el(dy)

    def zjxx(self):
        self.cl_el(zjxx)
    def set_bianhao2(self,value):
        self.set_el(bianhao2,value)
    def set_hbh(self,value):
        self.set_el(hbh,value)

    def set_time(self, value):
        self.set_el(time, value)
    def cl_but2(self):
        self.cl_el(but2)
    def dy_dy2(self):
        self.dy_el(dy2)

