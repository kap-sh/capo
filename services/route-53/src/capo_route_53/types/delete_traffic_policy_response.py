"""Generated from Smithy shape ``com.amazonaws.route53#DeleteTrafficPolicyResponse``."""

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element


class DeleteTrafficPolicyResponse(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DeleteTrafficPolicyResponse:
    out: DeleteTrafficPolicyResponse = {}  # type: ignore[typeddict-item]
    return out
