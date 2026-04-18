from auxiliary.helpers.schemas import Schema


class SubscribitionOrderBookDataSchema(Schema):

    def __init__(self):
        super().__init__()
        self._structure = {
            "type": "object",
            "properties": {
                "data": {
                    "type": "object",
                    "properties": {
                        "timestamp": {
                            "type": "string",
                            "pattern": "^[0-9]+$"
                        },
                        "microtimestamp": {
                            "type": "string",
                            "pattern": "^[0-9]+$"
                        },
                        "bids": {
                            "type": "array",
                            "items": {
                                "type": "array",
                                "minItems": 2,
                                "maxItems": 2,
                                "items": {
                                    "type": "string",
                                    "pattern": "^[0-9]+(\\.[0-9]+)?$"
                                }
                            }
                        }
                    },
                    "required": ["timestamp", "microtimestamp", "bids"]
                },
                "channel": {
                    "type": "string"
                },
                "event": {
                    "type": "string"
                }
            },
            "additionalProperties": False,
            "required": ["data", "channel", "event"]
        }


class SubscribitionLiveTradesDataSchema(Schema):

    def __init__(self):
        super().__init__()
        self._structure = {
            "type": "object",
            "properties": {
                "data": {
                    "type": "object",
                    "properties": {
                        "id": {
                            "type": "integer"
                        },
                        "timestamp": {
                            "type": "string",
                            "pattern": "^[0-9]+$"
                        },
                        "amount": {
                            "type": "number"
                        },
                        "amount_str": {
                            "type": "string"
                        },
                        "price": {
                            "type": "number"
                        },
                        "price_str": {
                            "type": "string"
                        },
                        "type": {
                            "type": "integer"
                        },
                        "microtimestamp": {
                            "type": "string",
                            "pattern": "^[0-9]+$"
                        },
                        "buy_order_id": {
                            "type": "integer"
                        },
                        "sell_order_id": {
                            "type": "integer"
                        }
                    },
                    "required": ["id", "timestamp", "amount", "amount_str", "price", "price_str", "type",
                                 "microtimestamp", "buy_order_id", "sell_order_id"]
                },
                "channel": {
                    "type": "string"
                },
                "event": {
                    "type": "string"
                }
            },
            "additionalProperties": False,
            "required": ["data", "channel", "event"]
        }
