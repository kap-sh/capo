"""Generated from Smithy shape ``com.amazonaws.directconnect#DeleteDirectConnectGatewayAssociationProposalRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.direct_connect_gateway_association_proposal_id


class DeleteDirectConnectGatewayAssociationProposalRequest(TypedDict, closed=True):
    proposal_id: "capo_direct_connect.types.direct_connect_gateway_association_proposal_id.DirectConnectGatewayAssociationProposalId"
    """<p>The ID of the proposal.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: DeleteDirectConnectGatewayAssociationProposalRequest,
) -> dict:
    out: dict = {}
    out["proposalId"] = value["proposal_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(
    value: DeleteDirectConnectGatewayAssociationProposalRequest,
) -> dict:
    out: dict = {}
    out["proposalId"] = value["proposal_id"]
    return out
