import data
import sendor_stand_request



def positive_assertion ():
    current_order_body = data.order_body.copy()
    create_order_responce = sendor_stand_request.post_new_order (current_order_body)
    track = create_order_responce.json()["track"]
    get_order_responce = sendor_stand_request.get_order (track)
    assert get_order_responce.status_code == 200

 
def negative_assertion (track) :
    get_order_responce = sendor_stand_request.get_order (track)
    assert get_order_responce.status_code == 404   


def test_get_new_order_success_responce ():
    positive_assertion ()

def test_get_non_existent_order ():
    negative_assertion (93487)

# Оксана Булыгина, 38-я когорта - спринт финальный проект




    