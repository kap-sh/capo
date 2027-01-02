"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#StatusReasonList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.status_reason

StatusReasonList: TypeAlias = list[
    "capo_bcm_dashboards.types.status_reason.StatusReason"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> StatusReasonList:
    import capo_bcm_dashboards.types.status_reason

    out: StatusReasonList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_dashboards.types.status_reason._deserialize_aws_json_1_0(item)
        )
    return out
