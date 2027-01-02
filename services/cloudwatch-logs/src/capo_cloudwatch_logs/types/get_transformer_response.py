"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#GetTransformerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.log_group_identifier
    import capo_cloudwatch_logs.types.processors
    import capo_cloudwatch_logs.types.timestamp


class GetTransformerResponse(TypedDict, closed=True):
    log_group_identifier: NotRequired[
        "capo_cloudwatch_logs.types.log_group_identifier.LogGroupIdentifier"
    ]
    """<p>The ARN of the log group that you specified in your request.</p>"""
    creation_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The creation time of the transformer, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC.</p>"""
    last_modified_time: NotRequired["capo_cloudwatch_logs.types.timestamp.Timestamp"]
    """<p>The date and time when this transformer was most recently modified, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC.</p>"""
    transformer_config: NotRequired["capo_cloudwatch_logs.types.processors.Processors"]
    """<p>This sructure contains the configuration of the requested transformer.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetTransformerResponse:
    out: GetTransformerResponse = {}  # type: ignore[typeddict-item]
    if data.get("logGroupIdentifier") is not None:
        out["log_group_identifier"] = data["logGroupIdentifier"]
    if data.get("creationTime") is not None:
        out["creation_time"] = data["creationTime"]
    if data.get("lastModifiedTime") is not None:
        out["last_modified_time"] = data["lastModifiedTime"]
    if data.get("transformerConfig") is not None:
        import capo_cloudwatch_logs.types.processors

        out["transformer_config"] = (
            capo_cloudwatch_logs.types.processors._deserialize_aws_json_1_1(
                data["transformerConfig"]
            )
        )
    return out
