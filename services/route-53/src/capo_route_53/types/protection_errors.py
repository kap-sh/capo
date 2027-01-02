"""Generated from Smithy shape ``com.amazonaws.route53#ProtectionErrors``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.protection_error

ProtectionErrors: TypeAlias = list[
    "capo_route_53.types.protection_error.ProtectionError"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ProtectionErrors:
    import capo_route_53.types.protection_error

    out: ProtectionErrors = []
    for child in el.findall("ProtectionError"):
        out.append(capo_route_53.types.protection_error._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> ProtectionErrors:
    import capo_route_53.types.protection_error

    out: ProtectionErrors = []
    for child in parent.findall(tag):
        out.append(capo_route_53.types.protection_error._deserialize_xml(child))
    return out
