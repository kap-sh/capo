"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListOfLFTagValues``."""

from typing import TypeAlias

ListOfLFTagValues: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfLFTagValues) -> list:
    return list(value)


def _deserialize_json(data: list) -> ListOfLFTagValues:
    return [item for item in data if item is not None]
