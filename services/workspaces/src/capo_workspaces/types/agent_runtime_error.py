"""Generated from Smithy shape ``com.amazonaws.workspaces#AgentRuntimeError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agent_runtime_error_code
    import capo_workspaces.types.agent_runtime_id
    import capo_workspaces.types.agentic_batch_error_message


class AgentRuntimeError(TypedDict, closed=True):
    agent_runtime_id: "capo_workspaces.types.agent_runtime_id.AgentRuntimeId"
    """<p>The identifier of the agent runtime.</p>"""
    error_code: "capo_workspaces.types.agent_runtime_error_code.AgentRuntimeErrorCode"
    """<p>The reason that the service couldn't return the item. <code>NOT_FOUND</code> indicates that the item doesn't exist or isn't available to your account.</p>"""
    message: (
        "capo_workspaces.types.agentic_batch_error_message.AgenticBatchErrorMessage"
    )
    """<p>A description of the error.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgentRuntimeError) -> dict:
    out: dict = {}
    out["AgentRuntimeId"] = value["agent_runtime_id"]
    import capo_workspaces.types.agent_runtime_error_code

    out["ErrorCode"] = (
        capo_workspaces.types.agent_runtime_error_code.serialize_aws_json_1_1(
            value["error_code"]
        )
    )
    out["Message"] = value["message"]
    return out


def deserialize_aws_json_1_1(data: dict) -> AgentRuntimeError:
    out: AgentRuntimeError = {}  # type: ignore[typeddict-item]
    if data.get("AgentRuntimeId") is not None:
        out["agent_runtime_id"] = data["AgentRuntimeId"]
    else:
        out["agent_runtime_id"] = ""
    if data.get("ErrorCode") is not None:
        import capo_workspaces.types.agent_runtime_error_code

        out["error_code"] = (
            capo_workspaces.types.agent_runtime_error_code.deserialize_aws_json_1_1(
                data["ErrorCode"]
            )
        )
    else:
        import typing

        out["error_code"] = typing.cast(
            "capo_workspaces.types.agent_runtime_error_code.AgentRuntimeErrorCode", ""
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgentRuntimeError) -> dict:
    out: dict = {}
    out["AgentRuntimeId"] = value["agent_runtime_id"]
    import capo_workspaces.types.agent_runtime_error_code

    out["ErrorCode"] = capo_workspaces.types.agent_runtime_error_code.serialize_cbor(
        value["error_code"]
    )
    out["Message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> AgentRuntimeError:
    out: AgentRuntimeError = {}  # type: ignore[typeddict-item]
    if data.get("AgentRuntimeId") is not None:
        out["agent_runtime_id"] = data["AgentRuntimeId"]
    else:
        out["agent_runtime_id"] = ""
    if data.get("ErrorCode") is not None:
        import capo_workspaces.types.agent_runtime_error_code

        out["error_code"] = (
            capo_workspaces.types.agent_runtime_error_code.deserialize_cbor(
                data["ErrorCode"]
            )
        )
    else:
        import typing

        out["error_code"] = typing.cast(
            "capo_workspaces.types.agent_runtime_error_code.AgentRuntimeErrorCode", ""
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out
