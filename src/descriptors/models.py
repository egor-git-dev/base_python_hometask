from typing import Any, TypeAlias

JSON: TypeAlias = dict[str, Any]


class Model:
    def __init__(self, payload: JSON):
        self.payload = payload


class Field:
    def __init__(self, path) -> None:
        self.path = path

    def __get__(self, instance, owner):
        if instance is None:
            return self
        keys = self.path.split(".")
        data = instance.payload
        for key in keys:
            if key not in data:
                return None
            data = data[key]
        return data
    
    def __set__(self, instance, value):
        keys = self.path.split(".")
        data = instance.payload
        for key in keys[:-1]:
            data = data[key]
        data[keys[-1]] = value
