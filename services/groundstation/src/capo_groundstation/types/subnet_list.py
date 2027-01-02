"""Generated from Smithy shape ``com.amazonaws.groundstation#SubnetList``."""

from typing import TypeAlias

SubnetList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: SubnetList) -> list:
    return list(value)


def _deserialize_json(data: list) -> SubnetList:
    return [item for item in data if item is not None]
