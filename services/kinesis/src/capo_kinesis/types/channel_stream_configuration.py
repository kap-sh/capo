"""Generated from Smithy shape ``com.amazonaws.kinesis#ChannelStreamConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.record_configuration
    import capo_kinesis.types.stream_arn


class ChannelStreamConfiguration(TypedDict, closed=True):
    stream_arn: "capo_kinesis.types.stream_arn.StreamARN"
    """<p>The Amazon Resource Name (ARN) of the source Kinesis data stream.</p>"""
    record_configuration: "capo_kinesis.types.record_configuration.RecordConfiguration"
    """<p>The record format configuration for the source stream.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ChannelStreamConfiguration) -> dict:
    out: dict = {}
    out["StreamARN"] = value["stream_arn"]
    import capo_kinesis.types.record_configuration

    out["RecordConfiguration"] = (
        capo_kinesis.types.record_configuration._serialize_aws_json_1_1(
            value["record_configuration"]
        )
    )
    return out
