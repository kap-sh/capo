"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.kinesis_analytics_arn
    import capo_kinesis_analytics_v2.types.tag_keys


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: (
        "capo_kinesis_analytics_v2.types.kinesis_analytics_arn.KinesisAnalyticsARN"
    )
    """<p>The ARN of the Managed Service for Apache Flink application from which to remove the tags.</p>"""
    tag_keys: "capo_kinesis_analytics_v2.types.tag_keys.TagKeys"
    """<p>A list of keys of tags to remove from the specified application.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_kinesis_analytics_v2.types.tag_keys

    out["TagKeys"] = capo_kinesis_analytics_v2.types.tag_keys._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out
