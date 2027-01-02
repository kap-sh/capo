"""Generated from Smithy shape ``com.amazonaws.cloudhsm#HsmList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudhsm.types.hsm_arn

HsmList: TypeAlias = list["capo_cloudhsm.types.hsm_arn.HsmArn"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> HsmList:
    return [item for item in data if item is not None]
