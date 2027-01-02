"""Generated from Smithy shape ``com.amazonaws.licensemanager#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.filter

FilterList: TypeAlias = list["capo_license_manager.types.filter.Filter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterList) -> list:
    import capo_license_manager.types.filter

    out: list = []
    for item in value:
        out.append(capo_license_manager.types.filter._serialize_aws_json_1_1(item))
    return out
