"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#DescribeApplicationOperationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_operation_info_details


class DescribeApplicationOperationResponse(TypedDict, closed=True):
    application_operation_info_details: NotRequired[
        "capo_kinesis_analytics_v2.types.application_operation_info_details.ApplicationOperationInfoDetails"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeApplicationOperationResponse:
    out: DescribeApplicationOperationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationOperationInfoDetails") is not None:
        import capo_kinesis_analytics_v2.types.application_operation_info_details

        out["application_operation_info_details"] = (
            capo_kinesis_analytics_v2.types.application_operation_info_details._deserialize_aws_json_1_1(
                data["ApplicationOperationInfoDetails"]
            )
        )
    return out
