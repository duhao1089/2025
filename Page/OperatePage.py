from selenium import webdriver
from selenium.webdriver.common.by import By

from Page.BasePage import BasePage



djpgl=(By.XPATH,'//*[@id="main-section"]/nav/ul/li[3]/a')
hbh=(By.XPATH,'//*[@id="boarding-flight"]')
ckname=(By.XPATH,'//*[@id="boarding-passenger"]')
zwh=(By.XPATH,'//*[@id="boarding-seat"]')
but=(By.XPATH,'//*[@id="domesticFlightForm"]/button')
dy=(By.XPATH,'//*[@id="apply-boarding-message"]')

quxiao=(By.XPATH,'//*[@id="boarding-pass"]/div[1]/button[2]')
bianhao=(By.XPATH,'//*[@id="cancel-boarding-id"]')
but2=(By.XPATH,'//*[@id="cancelBoardingPassForm"]/button')
dy2=(By.XPATH,'//*[@id="cancel-boarding-message"]')


sqxlp=(By.XPATH,'//*[@id="boarding-pass"]/div[1]/button[3]')
ckname2=(By.XPATH,'//*[@id="luggage-passenger"]')
kg=(By.XPATH,'//*[@id="luggage-weight"]')
but3=(By.XPATH,'//*[@id="applyLuggageTagForm"]/button')
dy3=(By.XPATH,'//*[@id="apply-luggage-message"]')

zjcx=(By.XPATH,'//*[@id="boarding-pass"]/div[1]/button[4]')
ckname3=(By.XPATH,'//*[@id="transfer-passenger"]')
cfd=(By.XPATH,'//*[@id="transfer-origin"]')
md=(By.XPATH,'//*[@id="transfer-destination"]')
but4=(By.XPATH,'//*[@id="transferQueryForm"]/button')
dy4=(By.XPATH,'//*[@id="transfer-query-result"]/h4')
class OperatePage(BasePage):

    #申请
    def set_djpgl(self):
        self.cl_el(djpgl)
    def set_hbh(self,value):
        self.set_el(hbh,value)
    def set_ckname(self,value):
        self.set_el(ckname,value)
    def set_zwh(self,value):
        self.set_el(zwh,value)
    def cl_but(self):
        self.cl_el(but)
    def dy_dy(self):
        self.dy_el(dy)
    #取消
    def cl_quxiao(self):
        self.cl_el(quxiao)
    def set_bianhao(self,value):
        self.set_el(bianhao,value)
    def cl_but2(self):
        self.cl_el(but2)
    def dy_dy2(self):
        self.dy_el(dy2)
    #申请
    def cl_xlp(self):
        self.cl_el(sqxlp)
    def set_ckname2(self,value):
        self.set_el(ckname2,value)
    def set_kg(self,value):
        self.set_el(kg,value)
    def cl_but3(self):
        self.cl_el(but3)
    def dy_dy3(self):
        self.dy_el(dy3)
    #转机
    def cl_zjcx(self):
        self.cl_el(zjcx)
    def set_ckname3(self,value):
        self.set_el(ckname3,value)
    def set_cfd(self,value):
        self.set_el(cfd,value)
    def set_md(self,value):
        self.set_el(md,value)
    def cl_but4(self):
        self.cl_el(but3)
    def dy_dy4(self):
        self.dy_el(dy3)