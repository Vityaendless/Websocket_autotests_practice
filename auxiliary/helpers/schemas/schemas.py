from .subscription_succeeded_schemas import SubscribitionSucceededSchema as SubscribeSS
from .subscription_data_schemas import SubscribitionDataSchema as SubscribeDS
from .wrong_json_schema import WrongJsonSchema


success_subscribe_schema = SubscribeSS()
subscribe_data_schema = SubscribeDS()
wrong_json_schema = WrongJsonSchema()

schemas = {
    "subscribe_success_schema": success_subscribe_schema.get_schema(),
    "subscribe_data_schema": subscribe_data_schema.get_schema(),
    "wrong_json_schema": wrong_json_schema.get_schema()
}
