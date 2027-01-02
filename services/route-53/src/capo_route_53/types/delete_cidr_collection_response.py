"""Generated from Smithy shape ``com.amazonaws.route53#DeleteCidrCollectionResponse``."""

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element


class DeleteCidrCollectionResponse(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DeleteCidrCollectionResponse:
    out: DeleteCidrCollectionResponse = {}  # type: ignore[typeddict-item]
    return out
