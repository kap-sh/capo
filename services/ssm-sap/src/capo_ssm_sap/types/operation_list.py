"""Generated from Smithy shape ``com.amazonaws.ssmsap#OperationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.operation

OperationList: TypeAlias = list["capo_ssm_sap.types.operation.Operation"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OperationList:
    import capo_ssm_sap.types.operation

    out: OperationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_sap.types.operation._deserialize_json(item))
    return out
