"""Generated from Smithy shape ``com.amazonaws.ssmsap#OperationEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.operation_event

OperationEventList: TypeAlias = list[
    "capo_ssm_sap.types.operation_event.OperationEvent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OperationEventList:
    import capo_ssm_sap.types.operation_event

    out: OperationEventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_sap.types.operation_event._deserialize_json(item))
    return out
