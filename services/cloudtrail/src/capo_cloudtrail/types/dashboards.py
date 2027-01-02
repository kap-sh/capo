"""Generated from Smithy shape ``com.amazonaws.cloudtrail#Dashboards``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.dashboard_detail

Dashboards: TypeAlias = list["capo_cloudtrail.types.dashboard_detail.DashboardDetail"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Dashboards:
    import capo_cloudtrail.types.dashboard_detail

    out: Dashboards = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudtrail.types.dashboard_detail._deserialize_aws_json_1_1(item)
        )
    return out
