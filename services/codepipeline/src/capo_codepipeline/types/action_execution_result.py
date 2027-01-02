"""Generated from Smithy shape ``com.amazonaws.codepipeline#ActionExecutionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.error_details
    import capo_codepipeline.types.external_execution_id
    import capo_codepipeline.types.external_execution_summary
    import capo_codepipeline.types.log_stream_arn
    import capo_codepipeline.types.url


class ActionExecutionResult(TypedDict, closed=True):
    external_execution_id: NotRequired[
        "capo_codepipeline.types.external_execution_id.ExternalExecutionId"
    ]
    """<p>The action provider's external ID for the action execution.</p>"""
    external_execution_summary: NotRequired[
        "capo_codepipeline.types.external_execution_summary.ExternalExecutionSummary"
    ]
    """<p>The action provider's summary for the action execution.</p>"""
    external_execution_url: NotRequired["capo_codepipeline.types.url.Url"]
    """<p>The deepest external link to the external resource (for example, a repository URL or deployment endpoint) that is used when running the action.</p>"""
    error_details: NotRequired["capo_codepipeline.types.error_details.ErrorDetails"]
    log_stream_arn: NotRequired["capo_codepipeline.types.log_stream_arn.LogStreamARN"]
    """<p>The Amazon Resource Name (ARN) of the log stream for the action compute.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ActionExecutionResult:
    out: ActionExecutionResult = {}  # type: ignore[typeddict-item]
    if data.get("externalExecutionId") is not None:
        out["external_execution_id"] = data["externalExecutionId"]
    if data.get("externalExecutionSummary") is not None:
        out["external_execution_summary"] = data["externalExecutionSummary"]
    if data.get("externalExecutionUrl") is not None:
        out["external_execution_url"] = data["externalExecutionUrl"]
    if data.get("errorDetails") is not None:
        import capo_codepipeline.types.error_details

        out["error_details"] = (
            capo_codepipeline.types.error_details._deserialize_aws_json_1_1(
                data["errorDetails"]
            )
        )
    if data.get("logStreamARN") is not None:
        out["log_stream_arn"] = data["logStreamARN"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ActionExecutionResult:
    out: ActionExecutionResult = {}  # type: ignore[typeddict-item]
    if data.get("externalExecutionId") is not None:
        out["external_execution_id"] = data["externalExecutionId"]
    if data.get("externalExecutionSummary") is not None:
        out["external_execution_summary"] = data["externalExecutionSummary"]
    if data.get("externalExecutionUrl") is not None:
        out["external_execution_url"] = data["externalExecutionUrl"]
    if data.get("errorDetails") is not None:
        import capo_codepipeline.types.error_details

        out["error_details"] = capo_codepipeline.types.error_details._deserialize_cbor(
            data["errorDetails"]
        )
    if data.get("logStreamARN") is not None:
        out["log_stream_arn"] = data["logStreamARN"]
    return out
