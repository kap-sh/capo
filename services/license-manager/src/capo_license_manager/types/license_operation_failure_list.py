"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseOperationFailureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.license_operation_failure

LicenseOperationFailureList: TypeAlias = list[
    "capo_license_manager.types.license_operation_failure.LicenseOperationFailure"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LicenseOperationFailureList:
    import capo_license_manager.types.license_operation_failure

    out: LicenseOperationFailureList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.license_operation_failure._deserialize_aws_json_1_1(
                item
            )
        )
    return out
