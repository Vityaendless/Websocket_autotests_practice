import json


class MessageFunctions:
    @staticmethod
    def create_success_msg(event, channel=None):
        msg = {"event": event}
        if channel:
            msg["data"] = {"channel": channel}
        return json.dumps(msg)

    @staticmethod
    def parse_msg(msg):
        return json.loads(msg)

    @staticmethod
    def get_field(msg, *keys):
        data = MessageFunctions.parse_msg(msg)
        for key in keys:
            data = data.get(key, {})
        return data

    @staticmethod
    def has_field_in_msgs(msgs, value, *keys):
        return any(MessageFunctions.get_field(msg, *keys) == value for msg in msgs)
