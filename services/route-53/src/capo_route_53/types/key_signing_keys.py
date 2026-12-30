"""Generated from Smithy shape ``com.amazonaws.route53#KeySigningKeys``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.key_signing_key

KeySigningKeys: TypeAlias = list["capo_route_53.types.key_signing_key.KeySigningKey"]


# --- restXml ser/de ---
def deserialize_xml(el: Element) -> KeySigningKeys:
    import capo_route_53.types.key_signing_key

    out: KeySigningKeys = []
    for child in el.findall("member"):
        out.append(capo_route_53.types.key_signing_key.deserialize_xml(child))
    return out


def deserialize_xml_flat(parent: Element, tag: str) -> KeySigningKeys:
    import capo_route_53.types.key_signing_key

    out: KeySigningKeys = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.key_signing_key.deserialize_xml(child))
    return out
