"""Generated from Smithy shape ``com.amazonaws.ssmsap#OperationIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.operation_id

OperationIdList: TypeAlias = list["capo_ssm_sap.types.operation_id.OperationId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> OperationIdList:
    return [item for item in data if item is not None]
