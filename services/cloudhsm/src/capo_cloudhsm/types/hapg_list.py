"""Generated from Smithy shape ``com.amazonaws.cloudhsm#HapgList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudhsm.types.hapg_arn

HapgList: TypeAlias = list["capo_cloudhsm.types.hapg_arn.HapgArn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HapgList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> HapgList:
    return [item for item in data if item is not None]
