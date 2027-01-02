"""Generated from Smithy shape ``com.amazonaws.licensemanager#ArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.arn

ArnList: TypeAlias = list["capo_license_manager.types.arn.Arn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ArnList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ArnList:
    return [item for item in data if item is not None]
