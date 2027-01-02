"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#PutTransformerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.log_group_identifier
    import capo_cloudwatch_logs.types.processors


class PutTransformerRequest(TypedDict, closed=True):
    log_group_identifier: (
        "capo_cloudwatch_logs.types.log_group_identifier.LogGroupIdentifier"
    )
    """<p>Specify either the name or ARN of the log group to create the transformer for. </p>"""
    transformer_config: "capo_cloudwatch_logs.types.processors.Processors"
    """<p>This structure contains the configuration of this log transformer. A log transformer is an array of processors, where each processor applies one type of transformation to the log events that are ingested.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutTransformerRequest) -> dict:
    out: dict = {}
    out["logGroupIdentifier"] = value["log_group_identifier"]
    import capo_cloudwatch_logs.types.processors

    out["transformerConfig"] = (
        capo_cloudwatch_logs.types.processors._serialize_aws_json_1_1(
            value["transformer_config"]
        )
    )
    return out
