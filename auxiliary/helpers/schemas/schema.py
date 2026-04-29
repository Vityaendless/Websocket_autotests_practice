import json
from jsonschema import validate, ValidationError


class Schema:
    def __init__(self):
        self._structure = None

    def get_schema(self):
        return self._structure

    @staticmethod
    def validate_schema(msg, scheme=None, channel_type=None):
        print("CHECK DATA with scheme: " + msg)
        data = json.loads(msg)
        if channel_type:
            from .scheme_resolver import SchemaResolver
            s = SchemaResolver.get_scheme_by_channel_type(channel_type)
        else:
            s = scheme
        try:
            validate(instance=data, schema=s)
        except ValidationError as e:
            assert False, f"Bad schema: {e.message}, data={data}"
