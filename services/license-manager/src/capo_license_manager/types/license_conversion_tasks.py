"""Generated from Smithy shape ``com.amazonaws.licensemanager#LicenseConversionTasks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.license_conversion_task

LicenseConversionTasks: TypeAlias = list[
    "capo_license_manager.types.license_conversion_task.LicenseConversionTask"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LicenseConversionTasks:
    import capo_license_manager.types.license_conversion_task

    out: LicenseConversionTasks = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.license_conversion_task._deserialize_aws_json_1_1(
                item
            )
        )
    return out
