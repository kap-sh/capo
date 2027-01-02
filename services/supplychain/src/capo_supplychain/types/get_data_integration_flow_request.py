"""Generated from Smithy shape ``com.amazonaws.supplychain#GetDataIntegrationFlowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_supplychain.types.data_integration_flow_name
    import capo_supplychain.types.uuid


class GetDataIntegrationFlowRequest(TypedDict, closed=True):
    instance_id: "capo_supplychain.types.uuid.UUID"
    """<p>The Amazon Web Services Supply Chain instance identifier.</p>"""
    name: "capo_supplychain.types.data_integration_flow_name.DataIntegrationFlowName"
    """<p>The name of the DataIntegrationFlow created.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetDataIntegrationFlowRequest) -> dict:
    out: dict = {}
    return out
