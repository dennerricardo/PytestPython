import json
import pytest

from playwright.sync_api import Playwright, expect
from pageObject.login import LoginPage
from utils.apiBaseFramework import APIUtils

#Json file -> util -> access into test.
with open('C:/Users/Denner Ricardo/PycharmProjects/PytestPython/playwright/data/credentials.json') as f:
    test_data = json.load(f)
    print(test_data)
    user_credentials_list = test_data['user_credentials']

@pytest.mark.parametrize('user_credentials', user_credentials_list)
def test_e2e_web_api(playwright: Playwright, browserInstance, user_credentials):
    user_email = user_credentials['userEmail']
    user_password = user_credentials['password']

    #create order -> orderId
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)

    #login
    loginPg = LoginPage(browserInstance) # object for LoginPage class
    loginPg.navigate()
    dashboardPg = loginPg.login(user_email,user_password)

    #dashboar page
    orderHistoryPg = dashboardPg.selectOrdersNavLink()
    ordersDetailsPg = orderHistoryPg.selectOrder(orderId)

    ordersDetailsPg.verifyOrdersMessage()

    # context.close()
