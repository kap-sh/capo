"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#ManagedPolicyList``."""

from typing import TypeAlias

ManagedPolicyList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: ManagedPolicyList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ManagedPolicyList:
    return [item for item in data if item is not None]
