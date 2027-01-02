"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#DeleteApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_name
    import capo_kinesis_analytics_v2.types.timestamp


class DeleteApplicationRequest(TypedDict, closed=True):
    application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName"
    """<p>The name of the application to delete.</p>"""
    create_timestamp: "capo_kinesis_analytics_v2.types.timestamp.Timestamp"
    """<p>Use the <code>DescribeApplication</code> operation to get this value.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteApplicationRequest) -> dict:
    out: dict = {}
    out["ApplicationName"] = value["application_name"]
    import capo_kinesis_analytics_v2.types.timestamp

    out["CreateTimestamp"] = (
        capo_kinesis_analytics_v2.types.timestamp._serialize_aws_json_1_1(
            value["create_timestamp"]
        )
    )
    return out
