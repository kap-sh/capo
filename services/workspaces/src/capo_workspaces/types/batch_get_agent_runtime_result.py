"""Generated from Smithy shape ``com.amazonaws.workspaces#BatchGetAgentRuntimeResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agent_runtime_error_list
    import capo_workspaces.types.agent_runtime_list


class BatchGetAgentRuntimeResult(TypedDict, closed=True):
    agent_runtimes: "capo_workspaces.types.agent_runtime_list.AgentRuntimeList"
    """<p>The agent runtimes.</p>"""
    errors: "capo_workspaces.types.agent_runtime_error_list.AgentRuntimeErrorList"
    """<p>The identifiers that the service couldn't return, with the reason for each.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: BatchGetAgentRuntimeResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agent_runtime_list

    out["AgentRuntimes"] = (
        capo_workspaces.types.agent_runtime_list.serialize_aws_json_1_1(
            value["agent_runtimes"]
        )
    )
    import capo_workspaces.types.agent_runtime_error_list

    out["Errors"] = (
        capo_workspaces.types.agent_runtime_error_list.serialize_aws_json_1_1(
            value["errors"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> BatchGetAgentRuntimeResult:
    out: BatchGetAgentRuntimeResult = {}  # type: ignore[typeddict-item]
    if data.get("AgentRuntimes") is not None:
        import capo_workspaces.types.agent_runtime_list

        out["agent_runtimes"] = (
            capo_workspaces.types.agent_runtime_list.deserialize_aws_json_1_1(
                data["AgentRuntimes"]
            )
        )
    else:
        out["agent_runtimes"] = []
    if data.get("Errors") is not None:
        import capo_workspaces.types.agent_runtime_error_list

        out["errors"] = (
            capo_workspaces.types.agent_runtime_error_list.deserialize_aws_json_1_1(
                data["Errors"]
            )
        )
    else:
        out["errors"] = []
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchGetAgentRuntimeResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agent_runtime_list

    out["AgentRuntimes"] = capo_workspaces.types.agent_runtime_list.serialize_cbor(
        value["agent_runtimes"]
    )
    import capo_workspaces.types.agent_runtime_error_list

    out["Errors"] = capo_workspaces.types.agent_runtime_error_list.serialize_cbor(
        value["errors"]
    )
    return out


def deserialize_cbor(data: dict) -> BatchGetAgentRuntimeResult:
    out: BatchGetAgentRuntimeResult = {}  # type: ignore[typeddict-item]
    if data.get("AgentRuntimes") is not None:
        import capo_workspaces.types.agent_runtime_list

        out["agent_runtimes"] = (
            capo_workspaces.types.agent_runtime_list.deserialize_cbor(
                data["AgentRuntimes"]
            )
        )
    else:
        out["agent_runtimes"] = []
    if data.get("Errors") is not None:
        import capo_workspaces.types.agent_runtime_error_list

        out["errors"] = capo_workspaces.types.agent_runtime_error_list.deserialize_cbor(
            data["Errors"]
        )
    else:
        out["errors"] = []
    return out
