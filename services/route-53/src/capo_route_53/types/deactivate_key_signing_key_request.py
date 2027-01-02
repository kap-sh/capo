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
def _serialize_xml(
    value: DeactivateKeySigningKeyRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
