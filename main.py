import pytest
import os

if __name__ == '__main__':
    pytest.main(["-sq","./Test","--clean-alluredir",'-alluredir=./allure/tmp'])
    os.system("allure generate ./allure/tmp -0 ./allure/report-c")