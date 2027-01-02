"""Generated from Smithy shape ``com.amazonaws.codebuild#BatchGetCommandExecutionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.command_execution_ids
    import capo_codebuild.types.non_empty_string


class BatchGetCommandExecutionsInput(TypedDict, closed=True):
    sandbox_id: "capo_codebuild.types.non_empty_string.NonEmptyString"
    """<p>A <code>sandboxId</code> or <code>sandboxArn</code>.</p>"""
    command_execution_ids: (
        "capo_codebuild.types.command_execution_ids.CommandExecutionIds"
    )
    """<p>A comma separated list of <code>commandExecutionIds</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetCommandExecutionsInput) -> dict:
    out: dict = {}
    out["sandboxId"] = value["sandbox_id"]
    import capo_codebuild.types.command_execution_ids

    out["commandExecutionIds"] = (
        capo_codebuild.types.command_execution_ids._serialize_aws_json_1_1(
            value["command_execution_ids"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetCommandExecutionsInput) -> dict:
    out: dict = {}
    out["sandboxId"] = value["sandbox_id"]
    import capo_codebuild.types.command_execution_ids

    out["commandExecutionIds"] = (
        capo_codebuild.types.command_execution_ids._serialize_cbor(
            value["command_execution_ids"]
        )
    )
    return out
