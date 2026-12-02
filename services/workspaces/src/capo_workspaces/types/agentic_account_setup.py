"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticAccountSetup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_account_setup_error_code
    import capo_workspaces.types.agentic_account_setup_error_message
    import capo_workspaces.types.agentic_account_setup_status


class AgenticAccountSetup(TypedDict, closed=True):
    status: (
        "capo_workspaces.types.agentic_account_setup_status.AgenticAccountSetupStatus"
    )
    """<p>The status of the account setup. The service doesn't currently return <code>FAILED</code>, <code>UPDATING</code>, or <code>UPDATE_FAILED</code>.</p>"""
    error_code: NotRequired[
        "capo_workspaces.types.agentic_account_setup_error_code.AgenticAccountSetupErrorCode"
    ]
    """<p>The reason that the setup failed. This field is returned only when the status is <code>SETUP_FAILED</code>. The service can add values, so make sure that your code handles values that aren't in the list of valid values.</p>"""
    error_message: NotRequired[
        "capo_workspaces.types.agentic_account_setup_error_message.AgenticAccountSetupErrorMessage"
    ]
    """<p>A description of why the setup failed. This field is returned whenever <code>ErrorCode</code> is returned.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticAccountSetup) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_account_setup_status

    out["Status"] = (
        capo_workspaces.types.agentic_account_setup_status.serialize_aws_json_1_1(
            value["status"]
        )
    )
    if "error_code" in value:
        import capo_workspaces.types.agentic_account_setup_error_code

        out["ErrorCode"] = (
            capo_workspaces.types.agentic_account_setup_error_code.serialize_aws_json_1_1(
                value["error_code"]
            )
        )
    if "error_message" in value:
        out["ErrorMessage"] = value["error_message"]
    return out


def deserialize_aws_json_1_1(data: dict) -> AgenticAccountSetup:
    out: AgenticAccountSetup = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_workspaces.types.agentic_account_setup_status

        out["status"] = (
            capo_workspaces.types.agentic_account_setup_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_workspaces.types.agentic_account_setup_status.AgenticAccountSetupStatus",
            "",
        )
    if data.get("ErrorCode") is not None:
        import capo_workspaces.types.agentic_account_setup_error_code

        out["error_code"] = (
            capo_workspaces.types.agentic_account_setup_error_code.deserialize_aws_json_1_1(
                data["ErrorCode"]
            )
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticAccountSetup) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_account_setup_status

    out["Status"] = capo_workspaces.types.agentic_account_setup_status.serialize_cbor(
        value["status"]
    )
    if "error_code" in value:
        import capo_workspaces.types.agentic_account_setup_error_code

        out["ErrorCode"] = (
            capo_workspaces.types.agentic_account_setup_error_code.serialize_cbor(
                value["error_code"]
            )
        )
    if "error_message" in value:
        out["ErrorMessage"] = value["error_message"]
    return out


def deserialize_cbor(data: dict) -> AgenticAccountSetup:
    out: AgenticAccountSetup = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_workspaces.types.agentic_account_setup_status

        out["status"] = (
            capo_workspaces.types.agentic_account_setup_status.deserialize_cbor(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_workspaces.types.agentic_account_setup_status.AgenticAccountSetupStatus",
            "",
        )
    if data.get("ErrorCode") is not None:
        import capo_workspaces.types.agentic_account_setup_error_code

        out["error_code"] = (
            capo_workspaces.types.agentic_account_setup_error_code.deserialize_cbor(
                data["ErrorCode"]
            )
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
