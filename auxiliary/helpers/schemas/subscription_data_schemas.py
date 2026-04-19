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
                        "timestamp": {"type": "string", "pattern": "^[0-9]+$"},
                        "microtimestamp": {"type": "string", "pattern": "^[0-9]+$"},
                        "bids": {
                            "type": "array",
                            "items": {
                                "type": "array",
                                "minItems": 2,
                                "maxItems": 2,
                                "items": {"type": "string", "pattern": "^[0-9]+(\\.[0-9]+)?$"}
                            }
                        }
                    },
                    "required": ["timestamp", "microtimestamp", "bids"]
                },
                "channel": {"type": "string"},
                "event": {"type": "string"}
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
                        "id": {"type": "integer"},
                        "timestamp": {"type": "string", "pattern": "^[0-9]+$"},
                        "amount": {"type": "number"},
                        "amount_str": {"type": "string"},
                        "price": {"type": "number"},
                        "price_str": {"type": "string"},
                        "type": {"type": "integer"},
                        "microtimestamp": {"type": "string", "pattern": "^[0-9]+$"},
                        "buy_order_id": {"type": "integer"},
                        "sell_order_id": {"type": "integer"}
                    },
                    "required": ["id", "timestamp", "amount", "amount_str", "price", "price_str", "type",
                                 "microtimestamp", "buy_order_id", "sell_order_id"]
                },
                "channel": {"type": "string"},
                "event": {"type": "string"}
            },
            "additionalProperties": False,
            "required": ["data", "channel", "event"]
        }


class SubscribitionLiveOrdersDataSchema(Schema):

    def __init__(self):
        super().__init__()
        self._structure = {
            "type": "object",
            "properties": {
                "data": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "integer"},
                        "id_str": {"type": "string"},
                        "order_type": {"type": "integer"},
                        "order_subtype": {"type": "integer"},
                        "datetime": {"type": "string"},
                        "microtimestamp": {"type": "string", "pattern": "^[0-9]+$"},
                        "amount": {"type": "number"},
                        "amount_str": {"type": "string"},
                        "amount_traded": {"type": "string"},
                        "amount_at_create": {"type": "string"},
                        "price": {"type": "number"},
                        "price_str": {"type": "string"},
                        "is_liquidation": {"type": "boolean"}
                    },
                    "required": ["id", "id_str", "order_type", "order_subtype", "datetime", "microtimestamp", "amount",
                                 "amount_str", "amount_traded", "amount_at_create", "price", "price_str",
                                 "is_liquidation"],
                },
                "channel": {"type": "string"},
                "event": {"type": "string"},
                "event_id": {"type": "string"},
                "pre_event_id": {"type": "string"},
                "order_source": {"type": "string"}
            },
            "required": ["data", "channel", "event"],
            "additionalProperties": False
        }


class SubscribitionDetailOrderBookDataSchema(Schema):

    def __init__(self):
        super().__init__()
        self._structure = {
            "type": "object",
            "properties": {
                "data": {
                    "type": "object",
                    "properties": {
                        "timestamp": {"type": "string", "pattern": "^[0-9]+$"},
                        "microtimestamp": {"type": "string", "pattern": "^[0-9]+$"},
                        "bids": {
                            "type": "array",
                            "items": {
                                "type": "array",
                                "minItems": 3,
                                "maxItems": 3,
                                "prefixItems": [
                                    {"type": "string", "pattern": "^[0-9]+(\\.[0-9]+)?$"},
                                    {"type": "string", "pattern": "^[0-9]+(\\.[0-9]+)?$"},
                                    {"type": "string", "pattern": "^[0-9]+$"}
                                ]
                            }
                        },
                        "asks": {
                            "type": "array",
                            "items": {
                                "type": "array",
                                "minItems": 3,
                                "maxItems": 3,
                                "prefixItems": [
                                    {"type": "string", "pattern": "^[0-9]+(\\.[0-9]+)?$"},
                                    {"type": "string", "pattern": "^[0-9]+(\\.[0-9]+)?$"},
                                    {"type": "string", "pattern": "^[0-9]+$"}
                                ]
                            }
                        }
                    },
                    "required": ["timestamp", "microtimestamp", "bids", "asks"]
                },
                "channel": {"type": "string"},
                "event": {"type": "string"}
            },
            "additionalProperties": False,
            "required": ["data", "channel", "event"]
        }


class SubscribitionDiffOrderBookDataSchema(Schema):

    def __init__(self):
        super().__init__()
        self._structure = {
            "type": "object",
            "properties": {
                "data": {
                    "type": "object",
                    "properties": {
                        "timestamp": {"type": "string", "pattern": "^[0-9]+$"},
                        "microtimestamp": {"type": "string", "pattern": "^[0-9]+$"},
                        "bids": {
                            "type": "array",
                            "items": {
                                "type": "array",
                                "minItems": 2,
                                "maxItems": 2,
                                "prefixItems": [
                                    {"type": "string", "pattern": "^[0-9]+(\\.[0-9]+)?$"},
                                    {"type": "string", "pattern": "^[0-9]+(\\.[0-9]+)?$"}
                                ]
                            }
                        },
                        "asks": {
                            "type": "array",
                            "items": {
                                "type": "array",
                                "minItems": 2,
                                "maxItems": 2,
                                "prefixItems": [
                                    {"type": "string", "pattern": "^[0-9]+(\\.[0-9]+)?$"},
                                    {"type": "string", "pattern": "^[0-9]+(\\.[0-9]+)?$"}
                                ]
                            }
                        }
                    },
                    "required": ["timestamp", "microtimestamp", "bids", "asks"]
                },
                "channel": {"type": "string"},
                "event": {"type": "string"}
            },
            "additionalProperties": False,
            "required": ["data", "channel", "event"]
        }


class SubscribitionFundingRateDataSchema(Schema):

    def __init__(self):
        super().__init__()
        self._structure = {
            "type": "object",
            "properties": {
                "data": {
                    "type": "object",
                    "properties": {
                        "market": {"type": "string"},
                        "mark_price": {"type": "string", "pattern": "^[0-9]+(\\.[0-9]+)?$"},
                        "index_price": {"type": "string", "pattern": "^[0-9]+(\\.[0-9]+)?$"},
                        "funding_rate": {"type": "string", "pattern": "^-?[0-9]+(\\.[0-9]+)?$"},
                        "timestamp": {"type": "string", "pattern": "^[0-9]+$"},
                        "next_funding_time": {"type": "string", "pattern": "^[0-9]+$"}
                    },
                    "required": ["market", "mark_price", "index_price", "funding_rate", "timestamp", "next_funding_time"]
                },
                "channel": {"type": "string"},
                "event": {"type": "string"}
            },
            "required": ["data", "channel", "event"],
            "additionalProperties": False
        }
