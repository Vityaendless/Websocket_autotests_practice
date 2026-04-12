from auxiliary.helpers.schemas import Schema


class SubscribitionSucceededSchema(Schema):

    def __init__(self):
        super().__init__()
        self._structure = {
            "type": "object",
            "properties": {
                "event": {
                    "type": "string",
                    "const": "bts:subscription_succeeded"
                },
                "channel": {
                    "type": "string"
                },
                "data": {
                    "type": "object",
                    "const": {}
                }
            },
            "required": ["event", "channel", "data"]
        }
