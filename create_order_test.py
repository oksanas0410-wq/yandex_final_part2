import data
import sendor_stand_request


#тест создания заказа и получения данных о заказе
def test_get_new_order_success_responce ():
    current_order_body = data.order_body.copy()
    create_order_responce = sendor_stand_request.post_new_order (current_order_body)
    track = create_order_responce.json()["track"]
    get_order_responce = sendor_stand_request.get_order (track)
    assert get_order_responce.status_code == 200


#тест получения данных о несуществующего заказе
def test_get_non_existent_order ():
    get_order_responce = sendor_stand_request.get_order (93487)
    assert get_order_responce.status_code == 404  

# Оксана Булыгина, 38-я когорта - спринт финальный проект




    