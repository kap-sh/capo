"""Generated from Smithy shape ``com.amazonaws.ssmsap#ComponentArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.ssm_sap_arn

ComponentArnList: TypeAlias = list["capo_ssm_sap.types.ssm_sap_arn.SsmSapArn"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ComponentArnList:
    return [item for item in data if item is not None]
