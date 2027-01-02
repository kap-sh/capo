"""Generated from Smithy shape ``com.amazonaws.storagegateway#DescribeAvailabilityMonitorTestOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.availability_monitor_test_status
    import capo_storage_gateway.types.gateway_arn
    import capo_storage_gateway.types.time


class DescribeAvailabilityMonitorTestOutput(TypedDict, closed=True):
    gateway_arn: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]
    status: NotRequired[
        "capo_storage_gateway.types.availability_monitor_test_status.AvailabilityMonitorTestStatus"
    ]
    """<p>The status of the high availability monitoring test. If a test hasn't been performed, the value of this field is null.</p>"""
    start_time: NotRequired["capo_storage_gateway.types.time.Time"]
    """<p>The time the high availability monitoring test was started. If a test hasn't been performed, the value of this field is null.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAvailabilityMonitorTestOutput:
    out: DescribeAvailabilityMonitorTestOutput = {}  # type: ignore[typeddict-item]
    if data.get("GatewayARN") is not None:
        out["gateway_arn"] = data["GatewayARN"]
    if data.get("Status") is not None:
        import capo_storage_gateway.types.availability_monitor_test_status

        out["status"] = (
            capo_storage_gateway.types.availability_monitor_test_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StartTime") is not None:
        import capo_storage_gateway.types.time

        out["start_time"] = capo_storage_gateway.types.time._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    return out
