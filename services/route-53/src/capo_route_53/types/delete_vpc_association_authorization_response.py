"""Generated from Smithy shape ``com.amazonaws.route53#DeleteVPCAssociationAuthorizationResponse``."""

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element


class DeleteVPCAssociationAuthorizationResponse(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DeleteVPCAssociationAuthorizationResponse:
    out: DeleteVPCAssociationAuthorizationResponse = {}  # type: ignore[typeddict-item]
    return out
