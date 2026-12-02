"""Generated from Smithy shape ``com.amazonaws.workspaces#UpdateAgenticConnectorActivationStatusResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_workspaces.errors import DeserializationError

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector


class UpdateAgenticConnectorActivationStatusResult(TypedDict, closed=True):
    agentic_connector: "capo_workspaces.types.agentic_connector.AgenticConnector"
    """<p>The agentic connector.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateAgenticConnectorActivationStatusResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_connector

    out["AgenticConnector"] = (
        capo_workspaces.types.agentic_connector.serialize_aws_json_1_1(
            value["agentic_connector"]
        )
    )
    return out


def deserialize_aws_json_1_1(
    data: dict,
) -> UpdateAgenticConnectorActivationStatusResult:
    out: UpdateAgenticConnectorActivationStatusResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticConnector") is not None:
        import capo_workspaces.types.agentic_connector

        out["agentic_connector"] = (
            capo_workspaces.types.agentic_connector.deserialize_aws_json_1_1(
                data["AgenticConnector"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateAgenticConnectorActivationStatusResult.agentic_connector required"
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateAgenticConnectorActivationStatusResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_connector

    out["AgenticConnector"] = capo_workspaces.types.agentic_connector.serialize_cbor(
        value["agentic_connector"]
    )
    return out


def deserialize_cbor(data: dict) -> UpdateAgenticConnectorActivationStatusResult:
    out: UpdateAgenticConnectorActivationStatusResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticConnector") is not None:
        import capo_workspaces.types.agentic_connector

        out["agentic_connector"] = (
            capo_workspaces.types.agentic_connector.deserialize_cbor(
                data["AgenticConnector"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateAgenticConnectorActivationStatusResult.agentic_connector required"
        )
    return out
