"""Generated from Smithy shape ``com.amazonaws.cleanroomsml#AccountIdList``."""

from typing import TypeAlias

AccountIdList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: AccountIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AccountIdList:
    return [item for item in data if item is not None]
