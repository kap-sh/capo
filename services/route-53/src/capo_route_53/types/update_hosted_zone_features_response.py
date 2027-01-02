"""Generated from Smithy shape ``com.amazonaws.route53#UpdateHostedZoneFeaturesResponse``."""

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element


class UpdateHostedZoneFeaturesResponse(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> UpdateHostedZoneFeaturesResponse:
    out: UpdateHostedZoneFeaturesResponse = {}  # type: ignore[typeddict-item]
    return out
