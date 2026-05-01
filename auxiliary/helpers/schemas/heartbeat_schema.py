from auxiliary.helpers.schemas import Schema


class HeartbeatSuccessSchema(Schema):

    def __init__(self):
        super().__init__()
        self._structure = {
            "type": "object",
            "properties": {
                "event": {"type": "string"},
                "channel": {"type": "string"},
                "data": {
                    "type": "object",
                    "properties": {"status": {"type": "string"}}
                }
            },
            "additionalProperties": False,
            "required": ["event", "channel", "data"]
        }
