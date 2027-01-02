"""Generated from Smithy shape ``com.amazonaws.devopsguru#AnomalousLogGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.log_anomaly_showcases
    import capo_devops_guru.types.log_group_name
    import capo_devops_guru.types.number_of_log_lines_scanned
    import capo_devops_guru.types.timestamp


class AnomalousLogGroup(TypedDict, closed=True):
    log_group_name: NotRequired["capo_devops_guru.types.log_group_name.LogGroupName"]
    """<p> The name of the CloudWatch log group. </p>"""
    impact_start_time: NotRequired["capo_devops_guru.types.timestamp.Timestamp"]
    """<p> The time the anomalous log events began. The impact start time indicates the time of the first log anomaly event that occurs. </p>"""
    impact_end_time: NotRequired["capo_devops_guru.types.timestamp.Timestamp"]
    """<p> The time the anomalous log events stopped. </p>"""
    number_of_log_lines_scanned: (
        "capo_devops_guru.types.number_of_log_lines_scanned.NumberOfLogLinesScanned"
    )
    """<p> The number of log lines that were scanned for anomalous log events. </p>"""
    log_anomaly_showcases: NotRequired[
        "capo_devops_guru.types.log_anomaly_showcases.LogAnomalyShowcases"
    ]
    """<p> The log anomalies in the log group. Each log anomaly displayed represents a cluster of similar anomalous log events. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnomalousLogGroup:
    out: AnomalousLogGroup = {}  # type: ignore[typeddict-item]
    if data.get("LogGroupName") is not None:
        out["log_group_name"] = data["LogGroupName"]
    if data.get("ImpactStartTime") is not None:
        import capo_devops_guru.types.timestamp

        out["impact_start_time"] = capo_devops_guru.types.timestamp._deserialize_json(
            data["ImpactStartTime"]
        )
    if data.get("ImpactEndTime") is not None:
        import capo_devops_guru.types.timestamp

        out["impact_end_time"] = capo_devops_guru.types.timestamp._deserialize_json(
            data["ImpactEndTime"]
        )
    if data.get("NumberOfLogLinesScanned") is not None:
        out["number_of_log_lines_scanned"] = data["NumberOfLogLinesScanned"]
    else:
        out["number_of_log_lines_scanned"] = 0
    if data.get("LogAnomalyShowcases") is not None:
        import capo_devops_guru.types.log_anomaly_showcases

        out["log_anomaly_showcases"] = (
            capo_devops_guru.types.log_anomaly_showcases._deserialize_json(
                data["LogAnomalyShowcases"]
            )
        )
    return out
