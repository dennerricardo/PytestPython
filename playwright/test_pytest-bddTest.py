import pytest
from pytest_bdd import given, when, then, parsers, scenarios

from pageObject.login import LoginPage
from utils.apiBaseFramework import APIUtils

scenarios('features/orderTransaction.feature')

@pytest.fixture()
def shared_data():
    return {}

@given(parsers.parse('place the item order twith {username} and {password}'))
def place_item_order(playwright, username, password, shared_data ):
    user_credentials = {}
    user_credentials["userEmail"] = username
    user_credentials["password"] = password
    api_utils = APIUtils()
    orderId = api_utils.createOrder(playwright, user_credentials)
    shared_data['order_id'] = orderId

@given('the user is on landing page')
def user_on_landing_page(browserInstance, shared_data):
    loginPg = LoginPage(browserInstance)  # object for LoginPage class
    loginPg.navigate()
    shared_data['login_page'] = loginPg


@when(parsers.parse('I login to portal with {username} and {password}'))
def login_to_portal(username, password, shared_data ):
    loginPg = shared_data['login_page']
    dashboardPg = loginPg.login(username, password)
    shared_data['dashboard_page'] = dashboardPg


@when('navigate to orders page')
def navigate_to_orders_page(shared_data):
    dashboardPg = shared_data['dashboard_page']
    orderHistoryPg = dashboardPg.selectOrdersNavLink()
    shared_data['orderHistory_page'] = orderHistoryPg


@when('select the orderId')
def select_order_id(shared_data):
    orderHistoryPg = shared_data['orderHistory_page']
    orderId = shared_data['order_id']
    ordersDetailsPg = orderHistoryPg.selectOrder(orderId)
    shared_data['orderDetails_page'] = ordersDetailsPg


@then('order message is successfully displayed')
def order_message_successfully_displayed(shared_data):
    ordersDetailsPg = shared_data['orderDetails_page']
    ordersDetailsPg.verifyOrdersMessage()
