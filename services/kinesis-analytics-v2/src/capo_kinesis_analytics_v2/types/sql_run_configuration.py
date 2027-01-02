"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#SqlRunConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.id
    import capo_kinesis_analytics_v2.types.input_starting_position_configuration


class SqlRunConfiguration(TypedDict, closed=True):
    input_id: "capo_kinesis_analytics_v2.types.id.Id"
    """<p>The input source ID. You can get this ID by calling the <a>DescribeApplication</a> operation. </p>"""
    input_starting_position_configuration: "capo_kinesis_analytics_v2.types.input_starting_position_configuration.InputStartingPositionConfiguration"
    """<p>The point at which you want the application to start processing records from the streaming source. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SqlRunConfiguration) -> dict:
    out: dict = {}
    out["InputId"] = value["input_id"]
    import capo_kinesis_analytics_v2.types.input_starting_position_configuration

    out["InputStartingPositionConfiguration"] = (
        capo_kinesis_analytics_v2.types.input_starting_position_configuration._serialize_aws_json_1_1(
            value["input_starting_position_configuration"]
        )
    )
    return out
