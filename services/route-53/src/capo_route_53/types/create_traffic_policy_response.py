"""Generated from Smithy shape ``com.amazonaws.route53#CreateTrafficPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element
from capo_route_53.errors import DeserializationError

if TYPE_CHECKING:
    import capo_route_53.types.resource_uri
    import capo_route_53.types.traffic_policy


class CreateTrafficPolicyResponse(TypedDict, closed=True):
    traffic_policy: "capo_route_53.types.traffic_policy.TrafficPolicy"
    """<p>A complex type that contains settings for the new traffic policy.</p>"""
    location: "capo_route_53.types.resource_uri.ResourceURI"
    """<p>A unique URL that represents a new traffic policy.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateTrafficPolicyResponse:
    out: CreateTrafficPolicyResponse = {}  # type: ignore[typeddict-item]
    child_traffic_policy = el.find("TrafficPolicy")
    if child_traffic_policy is not None:
        import capo_route_53.types.traffic_policy

        out["traffic_policy"] = capo_route_53.types.traffic_policy._deserialize_xml(
            child_traffic_policy
        )
    else:
        raise DeserializationError(
            "CreateTrafficPolicyResponse.traffic_policy required"
        )
    return out
