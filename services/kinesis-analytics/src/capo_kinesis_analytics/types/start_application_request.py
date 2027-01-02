"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#StartApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.application_name
    import capo_kinesis_analytics.types.input_configurations


class StartApplicationRequest(TypedDict, closed=True):
    application_name: "capo_kinesis_analytics.types.application_name.ApplicationName"
    """<p>Name of the application.</p>"""
    input_configurations: (
        "capo_kinesis_analytics.types.input_configurations.InputConfigurations"
    )
    """<p>Identifies the specific input, by ID, that the application starts consuming. Amazon Kinesis Analytics starts reading the streaming source associated with the input. You can also specify where in the streaming source you want Amazon Kinesis Analytics to start reading.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartApplicationRequest) -> dict:
    out: dict = {}
    out["ApplicationName"] = value["application_name"]
    import capo_kinesis_analytics.types.input_configurations

    out["InputConfigurations"] = (
        capo_kinesis_analytics.types.input_configurations._serialize_aws_json_1_1(
            value["input_configurations"]
        )
    )
    return out
