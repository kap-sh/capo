"""Generated from Smithy shape ``com.amazonaws.route53#CreateReusableDelegationSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element
from capo_route_53.errors import DeserializationError

if TYPE_CHECKING:
    import capo_route_53.types.delegation_set
    import capo_route_53.types.resource_uri


class CreateReusableDelegationSetResponse(TypedDict, closed=True):
    delegation_set: "capo_route_53.types.delegation_set.DelegationSet"
    """<p>A complex type that contains name server information.</p>"""
    location: "capo_route_53.types.resource_uri.ResourceURI"
    """<p>The unique URL representing the new reusable delegation set.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateReusableDelegationSetResponse:
    out: CreateReusableDelegationSetResponse = {}  # type: ignore[typeddict-item]
    child_delegation_set = el.find("DelegationSet")
    if child_delegation_set is not None:
        import capo_route_53.types.delegation_set

        out["delegation_set"] = capo_route_53.types.delegation_set._deserialize_xml(
            child_delegation_set
        )
    else:
        raise DeserializationError(
            "CreateReusableDelegationSetResponse.delegation_set required"
        )
    return out
