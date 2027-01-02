"""Generated from Smithy shape ``com.amazonaws.codepipeline#FailureDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.execution_id
    import capo_codepipeline.types.failure_type
    import capo_codepipeline.types.message


class FailureDetails(TypedDict, closed=True):
    type: "capo_codepipeline.types.failure_type.FailureType"
    """<p>The type of the failure.</p>"""
    message: "capo_codepipeline.types.message.Message"
    """<p>The message about the failure.</p>"""
    external_execution_id: NotRequired[
        "capo_codepipeline.types.execution_id.ExecutionId"
    ]
    """<p>The external ID of the run of the action that failed.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FailureDetails) -> dict:
    out: dict = {}
    import capo_codepipeline.types.failure_type

    out["type"] = capo_codepipeline.types.failure_type._serialize_aws_json_1_1(
        value["type"]
    )
    out["message"] = value["message"]
    if "external_execution_id" in value:
        out["externalExecutionId"] = value["external_execution_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FailureDetails) -> dict:
    out: dict = {}
    import capo_codepipeline.types.failure_type

    out["type"] = capo_codepipeline.types.failure_type._serialize_cbor(value["type"])
    out["message"] = value["message"]
    if "external_execution_id" in value:
        out["externalExecutionId"] = value["external_execution_id"]
    return out
