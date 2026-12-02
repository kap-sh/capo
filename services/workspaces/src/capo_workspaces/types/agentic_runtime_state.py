"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticRuntimeState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_runtime_error_code
    import capo_workspaces.types.agentic_runtime_error_message
    import capo_workspaces.types.agentic_runtime_status


class AgenticRuntimeState(TypedDict, closed=True):
    status: "capo_workspaces.types.agentic_runtime_status.AgenticRuntimeStatus"
    """<p>The health of the agent. <code>UNKNOWN</code> indicates that the service couldn't determine the agent's health, for example, because the WorkSpace isn't running.</p>"""
    error_code: NotRequired[
        "capo_workspaces.types.agentic_runtime_error_code.AgenticRuntimeErrorCode"
    ]
    """<p>The check or operation that set the agent's health status. This field isn't returned when the health status is <code>AVAILABLE</code>, and might not be returned for other statuses. The service can add values, so make sure that your code handles values that aren't in the list of valid values.</p>"""
    error_message: NotRequired[
        "capo_workspaces.types.agentic_runtime_error_message.AgenticRuntimeErrorMessage"
    ]
    """<p>A description of the agent's health status. This field isn't returned when the health status is <code>AVAILABLE</code>. It's returned for every other status, even when <code>ErrorCode</code> isn't returned.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticRuntimeState) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_runtime_status

    out["Status"] = capo_workspaces.types.agentic_runtime_status.serialize_aws_json_1_1(
        value["status"]
    )
    if "error_code" in value:
        import capo_workspaces.types.agentic_runtime_error_code

        out["ErrorCode"] = (
            capo_workspaces.types.agentic_runtime_error_code.serialize_aws_json_1_1(
                value["error_code"]
            )
        )
    if "error_message" in value:
        out["ErrorMessage"] = value["error_message"]
    return out


def deserialize_aws_json_1_1(data: dict) -> AgenticRuntimeState:
    out: AgenticRuntimeState = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_workspaces.types.agentic_runtime_status

        out["status"] = (
            capo_workspaces.types.agentic_runtime_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_workspaces.types.agentic_runtime_status.AgenticRuntimeStatus", ""
        )
    if data.get("ErrorCode") is not None:
        import capo_workspaces.types.agentic_runtime_error_code

        out["error_code"] = (
            capo_workspaces.types.agentic_runtime_error_code.deserialize_aws_json_1_1(
                data["ErrorCode"]
            )
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticRuntimeState) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_runtime_status

    out["Status"] = capo_workspaces.types.agentic_runtime_status.serialize_cbor(
        value["status"]
    )
    if "error_code" in value:
        import capo_workspaces.types.agentic_runtime_error_code

        out["ErrorCode"] = (
            capo_workspaces.types.agentic_runtime_error_code.serialize_cbor(
                value["error_code"]
            )
        )
    if "error_message" in value:
        out["ErrorMessage"] = value["error_message"]
    return out


def deserialize_cbor(data: dict) -> AgenticRuntimeState:
    out: AgenticRuntimeState = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_workspaces.types.agentic_runtime_status

        out["status"] = capo_workspaces.types.agentic_runtime_status.deserialize_cbor(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_workspaces.types.agentic_runtime_status.AgenticRuntimeStatus", ""
        )
    if data.get("ErrorCode") is not None:
        import capo_workspaces.types.agentic_runtime_error_code

        out["error_code"] = (
            capo_workspaces.types.agentic_runtime_error_code.deserialize_cbor(
                data["ErrorCode"]
            )
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
