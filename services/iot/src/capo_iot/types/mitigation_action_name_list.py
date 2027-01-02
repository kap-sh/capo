"""Generated from Smithy shape ``com.amazonaws.iot#MitigationActionNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.mitigation_action_name

MitigationActionNameList: TypeAlias = list[
    "capo_iot.types.mitigation_action_name.MitigationActionName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MitigationActionNameList) -> list:
    return list(value)


def _deserialize_json(data: list) -> MitigationActionNameList:
    return [item for item in data if item is not None]
