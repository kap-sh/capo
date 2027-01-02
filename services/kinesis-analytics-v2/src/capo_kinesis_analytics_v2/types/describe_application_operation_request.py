"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#DescribeApplicationOperationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_name
    import capo_kinesis_analytics_v2.types.operation_id


class DescribeApplicationOperationRequest(TypedDict, closed=True):
    application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName"
    operation_id: "capo_kinesis_analytics_v2.types.operation_id.OperationId"


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeApplicationOperationRequest) -> dict:
    out: dict = {}
    out["ApplicationName"] = value["application_name"]
    out["OperationId"] = value["operation_id"]
    return out
