"""Generated from Smithy shape ``com.amazonaws.route53#UpdateHostedZoneTierResponse``."""

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element


class UpdateHostedZoneTierResponse(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> UpdateHostedZoneTierResponse:
    out: UpdateHostedZoneTierResponse = {}  # type: ignore[typeddict-item]
    return out
