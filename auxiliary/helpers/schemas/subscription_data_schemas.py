from auxiliary.helpers.schemas import Schema


class SubscribitionDataSchema(Schema):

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
