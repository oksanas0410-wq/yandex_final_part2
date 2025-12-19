import configuration
import requests
import data

# Создание заказа
def post_new_order(order_body):
	return requests.post(configuration.URL_SERVICE + configuration.CREATE_ORDER_PATH,
	                     json = order_body,
	                     headers = data.headers)

# Получение заказа по номеру трекера
def get_order (track):
	return requests.get(configuration.URL_SERVICE + configuration.GET_ORDER_PATH + str(track),
	                    headers = data.headers)

