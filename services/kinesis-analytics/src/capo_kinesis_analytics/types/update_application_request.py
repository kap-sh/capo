"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#UpdateApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.application_name
    import capo_kinesis_analytics.types.application_update
    import capo_kinesis_analytics.types.application_version_id


class UpdateApplicationRequest(TypedDict, closed=True):
    application_name: "capo_kinesis_analytics.types.application_name.ApplicationName"
    """<p>Name of the Amazon Kinesis Analytics application to update.</p>"""
    current_application_version_id: (
        "capo_kinesis_analytics.types.application_version_id.ApplicationVersionId"
    )
    """<p>The current application version ID. You can use the <a href="https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html">DescribeApplication</a> operation to get this value.</p>"""
    application_update: (
        "capo_kinesis_analytics.types.application_update.ApplicationUpdate"
    )
    """<p>Describes application updates.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateApplicationRequest) -> dict:
    out: dict = {}
    out["ApplicationName"] = value["application_name"]
    out["CurrentApplicationVersionId"] = value["current_application_version_id"]
    import capo_kinesis_analytics.types.application_update

    out["ApplicationUpdate"] = (
        capo_kinesis_analytics.types.application_update._serialize_aws_json_1_1(
            value["application_update"]
        )
    )
    return out
