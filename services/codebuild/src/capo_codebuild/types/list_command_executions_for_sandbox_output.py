"""Generated from Smithy shape ``com.amazonaws.codebuild#ListCommandExecutionsForSandboxOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.command_executions
    import capo_codebuild.types.string


class ListCommandExecutionsForSandboxOutput(TypedDict, closed=True):
    command_executions: NotRequired[
        "capo_codebuild.types.command_executions.CommandExecutions"
    ]
    """<p>Information about the requested command executions.</p>"""
    next_token: NotRequired["capo_codebuild.types.string.String"]
    """<p>Information about the next token to get paginated results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCommandExecutionsForSandboxOutput:
    out: ListCommandExecutionsForSandboxOutput = {}  # type: ignore[typeddict-item]
    if data.get("commandExecutions") is not None:
        import capo_codebuild.types.command_executions

        out["command_executions"] = (
            capo_codebuild.types.command_executions._deserialize_aws_json_1_1(
                data["commandExecutions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListCommandExecutionsForSandboxOutput:
    out: ListCommandExecutionsForSandboxOutput = {}  # type: ignore[typeddict-item]
    if data.get("commandExecutions") is not None:
        import capo_codebuild.types.command_executions

        out["command_executions"] = (
            capo_codebuild.types.command_executions._deserialize_cbor(
                data["commandExecutions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListCommandExecutionsForSandboxOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "command_executions" in value:
        import capo_codebuild.types.command_executions

        out["command_executions"] = (
            capo_codebuild.types.command_executions._redact_sensitive(
                value["command_executions"]
            )
        )
    return out
