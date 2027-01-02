"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#DescribeApplicationVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_detail


class DescribeApplicationVersionResponse(TypedDict, closed=True):
    application_version_detail: NotRequired[
        "capo_kinesis_analytics_v2.types.application_detail.ApplicationDetail"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeApplicationVersionResponse:
    out: DescribeApplicationVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationVersionDetail") is not None:
        import capo_kinesis_analytics_v2.types.application_detail

        out["application_version_detail"] = (
            capo_kinesis_analytics_v2.types.application_detail._deserialize_aws_json_1_1(
                data["ApplicationVersionDetail"]
            )
        )
    return out
