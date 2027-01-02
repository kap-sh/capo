"""Generated from Smithy shape ``com.amazonaws.route53#DeleteReusableDelegationSetResponse``."""

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element


class DeleteReusableDelegationSetResponse(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DeleteReusableDelegationSetResponse:
    out: DeleteReusableDelegationSetResponse = {}  # type: ignore[typeddict-item]
    return out
