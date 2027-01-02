"""Generated from Smithy shape ``com.amazonaws.ssm#MaintenanceWindowFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.maintenance_window_filter

MaintenanceWindowFilterList: TypeAlias = list[
    "capo_ssm.types.maintenance_window_filter.MaintenanceWindowFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MaintenanceWindowFilterList) -> list:
    import capo_ssm.types.maintenance_window_filter

    out: list = []
    for item in value:
        out.append(
            capo_ssm.types.maintenance_window_filter._serialize_aws_json_1_1(item)
        )
    return out
