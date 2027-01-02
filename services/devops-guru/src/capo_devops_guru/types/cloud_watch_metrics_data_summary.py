"""Generated from Smithy shape ``com.amazonaws.devopsguru#CloudWatchMetricsDataSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.cloud_watch_metric_data_status_code
    import capo_devops_guru.types.timestamp_metric_value_pair_list


class CloudWatchMetricsDataSummary(TypedDict, closed=True):
    timestamp_metric_value_pair_list: NotRequired[
        "capo_devops_guru.types.timestamp_metric_value_pair_list.TimestampMetricValuePairList"
    ]
    """<p>This is a list of Amazon CloudWatch metric values at given timestamp.</p>"""
    status_code: NotRequired[
        "capo_devops_guru.types.cloud_watch_metric_data_status_code.CloudWatchMetricDataStatusCode"
    ]
    """<p>This is an enum of the status showing whether the metric value pair list has partial or complete data, or if there was an error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CloudWatchMetricsDataSummary:
    out: CloudWatchMetricsDataSummary = {}  # type: ignore[typeddict-item]
    if data.get("TimestampMetricValuePairList") is not None:
        import capo_devops_guru.types.timestamp_metric_value_pair_list

        out["timestamp_metric_value_pair_list"] = (
            capo_devops_guru.types.timestamp_metric_value_pair_list._deserialize_json(
                data["TimestampMetricValuePairList"]
            )
        )
    if data.get("StatusCode") is not None:
        import capo_devops_guru.types.cloud_watch_metric_data_status_code

        out["status_code"] = (
            capo_devops_guru.types.cloud_watch_metric_data_status_code._deserialize_json(
                data["StatusCode"]
            )
        )
    return out
