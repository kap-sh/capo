"""Generated from Smithy shape ``com.amazonaws.dlm#PolicyIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dlm.types.policy_id

PolicyIdList: TypeAlias = list["capo_dlm.types.policy_id.PolicyId"]


# --- restJson1 ser/de ---
def _serialize_json(value: PolicyIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> PolicyIdList:
    return [item for item in data if item is not None]
