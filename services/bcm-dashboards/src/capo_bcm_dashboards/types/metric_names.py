"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#MetricNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_dashboards.types.metric_name

MetricNames: TypeAlias = list["capo_bcm_dashboards.types.metric_name.MetricName"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MetricNames) -> list:
    import capo_bcm_dashboards.types.metric_name

    out: list = []
    for item in value:
        out.append(capo_bcm_dashboards.types.metric_name._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> MetricNames:
    import capo_bcm_dashboards.types.metric_name

    out: MetricNames = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_dashboards.types.metric_name._deserialize_aws_json_1_0(item)
        )
    return out
