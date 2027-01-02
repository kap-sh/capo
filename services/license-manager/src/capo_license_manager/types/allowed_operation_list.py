"""Generated from Smithy shape ``com.amazonaws.licensemanager#AllowedOperationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.allowed_operation

AllowedOperationList: TypeAlias = list[
    "capo_license_manager.types.allowed_operation.AllowedOperation"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AllowedOperationList) -> list:
    import capo_license_manager.types.allowed_operation

    out: list = []
    for item in value:
        out.append(
            capo_license_manager.types.allowed_operation._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AllowedOperationList:
    import capo_license_manager.types.allowed_operation

    out: AllowedOperationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.allowed_operation._deserialize_aws_json_1_1(item)
        )
    return out
