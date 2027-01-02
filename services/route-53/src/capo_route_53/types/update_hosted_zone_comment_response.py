"""Generated from Smithy shape ``com.amazonaws.route53#UpdateHostedZoneCommentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element
from capo_route_53.errors import DeserializationError

if TYPE_CHECKING:
    import capo_route_53.types.hosted_zone


class UpdateHostedZoneCommentResponse(TypedDict, closed=True):
    hosted_zone: "capo_route_53.types.hosted_zone.HostedZone"
    """<p>A complex type that contains the response to the <code>UpdateHostedZoneComment</code> request.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> UpdateHostedZoneCommentResponse:
    out: UpdateHostedZoneCommentResponse = {}  # type: ignore[typeddict-item]
    child_hosted_zone = el.find("HostedZone")
    if child_hosted_zone is not None:
        import capo_route_53.types.hosted_zone

        out["hosted_zone"] = capo_route_53.types.hosted_zone._deserialize_xml(
            child_hosted_zone
        )
    else:
        raise DeserializationError(
            "UpdateHostedZoneCommentResponse.hosted_zone required"
        )
    return out
