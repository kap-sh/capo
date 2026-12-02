"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_batch_error_message
    import capo_workspaces.types.agentic_connector_error_code
    import capo_workspaces.types.agentic_connector_id


class AgenticConnectorError(TypedDict, closed=True):
    agentic_connector_id: (
        "capo_workspaces.types.agentic_connector_id.AgenticConnectorId"
    )
    """<p>The identifier of the connector.</p>"""
    error_code: (
        "capo_workspaces.types.agentic_connector_error_code.AgenticConnectorErrorCode"
    )
    """<p>The reason that the service couldn't return the item. <code>NOT_FOUND</code> indicates that the item doesn't exist or isn't available to your account.</p>"""
    message: (
        "capo_workspaces.types.agentic_batch_error_message.AgenticBatchErrorMessage"
    )
    """<p>A description of the error.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticConnectorError) -> dict:
    out: dict = {}
    out["AgenticConnectorId"] = value["agentic_connector_id"]
    import capo_workspaces.types.agentic_connector_error_code

    out["ErrorCode"] = (
        capo_workspaces.types.agentic_connector_error_code.serialize_aws_json_1_1(
            value["error_code"]
        )
    )
    out["Message"] = value["message"]
    return out


def deserialize_aws_json_1_1(data: dict) -> AgenticConnectorError:
    out: AgenticConnectorError = {}  # type: ignore[typeddict-item]
    if data.get("AgenticConnectorId") is not None:
        out["agentic_connector_id"] = data["AgenticConnectorId"]
    else:
        out["agentic_connector_id"] = ""
    if data.get("ErrorCode") is not None:
        import capo_workspaces.types.agentic_connector_error_code

        out["error_code"] = (
            capo_workspaces.types.agentic_connector_error_code.deserialize_aws_json_1_1(
                data["ErrorCode"]
            )
        )
    else:
        import typing

        out["error_code"] = typing.cast(
            "capo_workspaces.types.agentic_connector_error_code.AgenticConnectorErrorCode",
            "",
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticConnectorError) -> dict:
    out: dict = {}
    out["AgenticConnectorId"] = value["agentic_connector_id"]
    import capo_workspaces.types.agentic_connector_error_code

    out["ErrorCode"] = (
        capo_workspaces.types.agentic_connector_error_code.serialize_cbor(
            value["error_code"]
        )
    )
    out["Message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> AgenticConnectorError:
    out: AgenticConnectorError = {}  # type: ignore[typeddict-item]
    if data.get("AgenticConnectorId") is not None:
        out["agentic_connector_id"] = data["AgenticConnectorId"]
    else:
        out["agentic_connector_id"] = ""
    if data.get("ErrorCode") is not None:
        import capo_workspaces.types.agentic_connector_error_code

        out["error_code"] = (
            capo_workspaces.types.agentic_connector_error_code.deserialize_cbor(
                data["ErrorCode"]
            )
        )
    else:
        import typing

        out["error_code"] = typing.cast(
            "capo_workspaces.types.agentic_connector_error_code.AgenticConnectorErrorCode",
            "",
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    return out
