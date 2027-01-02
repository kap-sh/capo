"""Generated from Smithy shape ``com.amazonaws.licensemanager#FilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.filter_value

FilterValues: TypeAlias = list["capo_license_manager.types.filter_value.FilterValue"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterValues) -> list:
    return list(value)
