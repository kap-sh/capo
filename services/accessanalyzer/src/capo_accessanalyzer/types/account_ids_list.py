"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#AccountIdsList``."""

from typing import TypeAlias

AccountIdsList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: AccountIdsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AccountIdsList:
    return [item for item in data if item is not None]
