"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ListAnomaliesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.anomalies
    import capo_cloudwatch_logs.types.next_token


class ListAnomaliesResponse(TypedDict, closed=True):
    anomalies: NotRequired["capo_cloudwatch_logs.types.anomalies.Anomalies"]
    """<p>An array of structures, where each structure contains information about one anomaly that a log anomaly detector has found.</p>"""
    next_token: NotRequired["capo_cloudwatch_logs.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAnomaliesResponse:
    out: ListAnomaliesResponse = {}  # type: ignore[typeddict-item]
    if data.get("anomalies") is not None:
        import capo_cloudwatch_logs.types.anomalies

        out["anomalies"] = (
            capo_cloudwatch_logs.types.anomalies._deserialize_aws_json_1_1(
                data["anomalies"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
