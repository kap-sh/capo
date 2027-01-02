"""Generated from Smithy shape ``com.amazonaws.ssmsap#InstanceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.instance_id

InstanceList: TypeAlias = list["capo_ssm_sap.types.instance_id.InstanceId"]


# --- restJson1 ser/de ---
def _serialize_json(value: InstanceList) -> list:
    return list(value)
