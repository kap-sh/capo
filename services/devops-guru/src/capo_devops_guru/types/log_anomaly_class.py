"""Generated from Smithy shape ``com.amazonaws.devopsguru#LogAnomalyClass``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.explanation
    import capo_devops_guru.types.log_anomaly_token
    import capo_devops_guru.types.log_anomaly_type
    import capo_devops_guru.types.log_event_id
    import capo_devops_guru.types.log_stream_name
    import capo_devops_guru.types.number_of_log_lines_occurrences
    import capo_devops_guru.types.timestamp


class LogAnomalyClass(TypedDict, closed=True):
    log_stream_name: NotRequired["capo_devops_guru.types.log_stream_name.LogStreamName"]
    """<p> The name of the Amazon CloudWatch log stream that the anomalous log event belongs to. A log stream is a sequence of log events that share the same source. </p>"""
    log_anomaly_type: NotRequired[
        "capo_devops_guru.types.log_anomaly_type.LogAnomalyType"
    ]
    """<p> The type of log anomaly that has been detected. </p>"""
    log_anomaly_token: NotRequired[
        "capo_devops_guru.types.log_anomaly_token.LogAnomalyToken"
    ]
    """<p> The token where the anomaly was detected. This may refer to an exception or another location, or it may be blank for log anomalies such as format anomalies. </p>"""
    log_event_id: NotRequired["capo_devops_guru.types.log_event_id.LogEventId"]
    """<p> The ID of the log event. </p>"""
    explanation: NotRequired["capo_devops_guru.types.explanation.Explanation"]
    """<p> The explanation for why the log event is considered an anomaly. </p>"""
    number_of_log_lines_occurrences: "capo_devops_guru.types.number_of_log_lines_occurrences.NumberOfLogLinesOccurrences"
    """<p> The number of log lines where this anomalous log event occurs. </p>"""
    log_event_timestamp: NotRequired["capo_devops_guru.types.timestamp.Timestamp"]
    """<p> The time of the first occurrence of the anomalous log event. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LogAnomalyClass:
    out: LogAnomalyClass = {}  # type: ignore[typeddict-item]
    if data.get("LogStreamName") is not None:
        out["log_stream_name"] = data["LogStreamName"]
    if data.get("LogAnomalyType") is not None:
        import capo_devops_guru.types.log_anomaly_type

        out["log_anomaly_type"] = (
            capo_devops_guru.types.log_anomaly_type._deserialize_json(
                data["LogAnomalyType"]
            )
        )
    if data.get("LogAnomalyToken") is not None:
        out["log_anomaly_token"] = data["LogAnomalyToken"]
    if data.get("LogEventId") is not None:
        out["log_event_id"] = data["LogEventId"]
    if data.get("Explanation") is not None:
        out["explanation"] = data["Explanation"]
    if data.get("NumberOfLogLinesOccurrences") is not None:
        out["number_of_log_lines_occurrences"] = data["NumberOfLogLinesOccurrences"]
    else:
        out["number_of_log_lines_occurrences"] = 0
    if data.get("LogEventTimestamp") is not None:
        import capo_devops_guru.types.timestamp

        out["log_event_timestamp"] = capo_devops_guru.types.timestamp._deserialize_json(
            data["LogEventTimestamp"]
        )
    return out
