import json
from jsonschema import validate, ValidationError


class Schema:
    def __init__(self):
        self._structure = None

    def get_schema(self):
        return self._structure

    @staticmethod
    def validate_schema(msg, schema):
        print("CHECK DATA with scheme: " + msg)
        data = json.loads(msg)
        try:
            validate(instance=data, schema=schema)
        except ValidationError as e:
            assert False, f"Bad schema: {e.message}, data={data}"
