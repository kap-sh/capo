"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#AddApplicationInputRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_name
    import capo_kinesis_analytics_v2.types.application_version_id
    import capo_kinesis_analytics_v2.types.input


class AddApplicationInputRequest(TypedDict, closed=True):
    application_name: "capo_kinesis_analytics_v2.types.application_name.ApplicationName"
    """<p>The name of your existing application to which you want to add the streaming source.</p>"""
    current_application_version_id: (
        "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId"
    )
    """<p>The current version of your application. You must provide the <code>ApplicationVersionID</code> or the <code>ConditionalToken</code>.You can use the <a>DescribeApplication</a> operation to find the current application version.</p>"""
    input: "capo_kinesis_analytics_v2.types.input.Input"
    """<p>The <a>Input</a> to add.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddApplicationInputRequest) -> dict:
    out: dict = {}
    out["ApplicationName"] = value["application_name"]
    out["CurrentApplicationVersionId"] = value["current_application_version_id"]
    import capo_kinesis_analytics_v2.types.input

    out["Input"] = capo_kinesis_analytics_v2.types.input._serialize_aws_json_1_1(
        value["input"]
    )
    return out
