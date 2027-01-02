"""Generated from Smithy shape ``com.amazonaws.workspaces#UpdateAgenticConnectorActivationStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_id
    import capo_workspaces.types.agentic_connector_target_activation_status


class UpdateAgenticConnectorActivationStatusRequest(TypedDict, closed=True):
    agentic_connector_id: (
        "capo_workspaces.types.agentic_connector_id.AgenticConnectorId"
    )
    """<p>The identifier of the connector.</p>"""
    activation_status: "capo_workspaces.types.agentic_connector_target_activation_status.AgenticConnectorTargetActivationStatus"
    """<p>The activation status to set:</p> <ul> <li> <p> <code>ACTIVATED</code> – You activated the connector.</p> </li> <li> <p> <code>DEACTIVATED</code> – You deactivated the connector.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: UpdateAgenticConnectorActivationStatusRequest,
) -> dict:
    out: dict = {}
    out["AgenticConnectorId"] = value["agentic_connector_id"]
    import capo_workspaces.types.agentic_connector_target_activation_status

    out["ActivationStatus"] = (
        capo_workspaces.types.agentic_connector_target_activation_status._serialize_aws_json_1_1(
            value["activation_status"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateAgenticConnectorActivationStatusRequest) -> dict:
    out: dict = {}
    out["AgenticConnectorId"] = value["agentic_connector_id"]
    import capo_workspaces.types.agentic_connector_target_activation_status

    out["ActivationStatus"] = (
        capo_workspaces.types.agentic_connector_target_activation_status._serialize_cbor(
            value["activation_status"]
        )
    )
    return out
