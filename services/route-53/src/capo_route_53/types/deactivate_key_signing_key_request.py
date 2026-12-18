"""Generated from Smithy shape ``com.amazonaws.route53#DeactivateKeySigningKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_route_53.types.resource_id
    import capo_route_53.types.signing_key_name


class DeactivateKeySigningKeyRequest(TypedDict, closed=True):
    hosted_zone_id: "capo_route_53.types.resource_id.ResourceId"
    """<p>A unique string used to identify a hosted zone.</p>"""
    name: "capo_route_53.types.signing_key_name.SigningKeyName"
    """<p>A string used to identify a key-signing key (KSK).</p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: DeactivateKeySigningKeyRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> DeactivateKeySigningKeyRequest:
    out: DeactivateKeySigningKeyRequest = {}  # type: ignore[typeddict-item]
    child_hosted_zone_id = el.find("HostedZoneId")
    if child_hosted_zone_id is not None:
        out["hosted_zone_id"] = str(child_hosted_zone_id.text or "")
    else:
        out["hosted_zone_id"] = ""
    child_name = el.find("Name")
    if child_name is not None:
        out["name"] = str(child_name.text or "")
    else:
        out["name"] = ""
    return out
