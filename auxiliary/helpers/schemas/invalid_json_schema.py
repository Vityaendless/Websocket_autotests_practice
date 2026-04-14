from auxiliary.helpers.schemas import Schema


class InvalidJsonSchema(Schema):

    def __init__(self):
        super().__init__()
        self._structure = {
            "type": "object",
            "properties": {
                "event": {
                    "type": "string"
                },
                "channel": {
                    "type": "string"
                },
                "data": {
                    "type": "object",
                    "properties": {
                        "code": {
                            "type": ["null", "number", "string"]
                        },
                        "message": {
                            "type": "string"
                        }
                    },
                    "additionalProperties": False,
                    "required": ["code", "message"],
                }
            },
            "additionalProperties": False,
            "required": ["event", "channel", "data"]
        }
