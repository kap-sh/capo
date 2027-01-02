"""Generated from Smithy shape ``com.amazonaws.cloudhsm#AZList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudhsm.types.az

AZList: TypeAlias = list["capo_cloudhsm.types.az.AZ"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AZList:
    return [item for item in data if item is not None]
