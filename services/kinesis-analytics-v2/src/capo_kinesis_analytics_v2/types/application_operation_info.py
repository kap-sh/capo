"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ApplicationOperationInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.operation
    import capo_kinesis_analytics_v2.types.operation_id
    import capo_kinesis_analytics_v2.types.operation_status
    import capo_kinesis_analytics_v2.types.timestamp


class ApplicationOperationInfo(TypedDict, closed=True):
    operation: NotRequired["capo_kinesis_analytics_v2.types.operation.Operation"]
    operation_id: NotRequired[
        "capo_kinesis_analytics_v2.types.operation_id.OperationId"
    ]
    start_time: NotRequired["capo_kinesis_analytics_v2.types.timestamp.Timestamp"]
    """<p>The timestamp that indicates when the operation was created.</p>"""
    end_time: NotRequired["capo_kinesis_analytics_v2.types.timestamp.Timestamp"]
    """<p>The timestamp that indicates when the operation finished.</p>"""
    operation_status: NotRequired[
        "capo_kinesis_analytics_v2.types.operation_status.OperationStatus"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ApplicationOperationInfo:
    out: ApplicationOperationInfo = {}  # type: ignore[typeddict-item]
    if data.get("Operation") is not None:
        out["operation"] = data["Operation"]
    if data.get("OperationId") is not None:
        out["operation_id"] = data["OperationId"]
    if data.get("StartTime") is not None:
        import capo_kinesis_analytics_v2.types.timestamp

        out["start_time"] = (
            capo_kinesis_analytics_v2.types.timestamp._deserialize_aws_json_1_1(
                data["StartTime"]
            )
        )
    if data.get("EndTime") is not None:
        import capo_kinesis_analytics_v2.types.timestamp

        out["end_time"] = (
            capo_kinesis_analytics_v2.types.timestamp._deserialize_aws_json_1_1(
                data["EndTime"]
            )
        )
    if data.get("OperationStatus") is not None:
        import capo_kinesis_analytics_v2.types.operation_status

        out["operation_status"] = (
            capo_kinesis_analytics_v2.types.operation_status._deserialize_aws_json_1_1(
                data["OperationStatus"]
            )
        )
    return out
