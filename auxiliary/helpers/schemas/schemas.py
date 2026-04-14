from .subscription_succeeded_schemas import SubscribitionSucceededSchema as SubscribeSS
from .subscription_data_schemas import SubscribitionDataSchema as SubscribeDS
from .invalid_json_schema import InvalidJsonSchema


success_subscribe_schema = SubscribeSS()
subscribe_data_schema = SubscribeDS()
invalid_json_schema = InvalidJsonSchema()

schemas = {
    "subscribe_success_schema": success_subscribe_schema.get_schema(),
    "subscribe_data_schema": subscribe_data_schema.get_schema(),
    "invalid_json_schema": invalid_json_schema.get_schema()
}
