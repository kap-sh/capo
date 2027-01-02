"""Generated from Smithy shape ``com.amazonaws.route53#ErrorMessages``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_route_53._protocol.xml import Element

if TYPE_CHECKING:
    import capo_route_53.types.error_message

ErrorMessages: TypeAlias = list["capo_route_53.types.error_message.ErrorMessage"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ErrorMessages:
    out: ErrorMessages = []
    for child in el.findall("Message"):
        out.append(str(child.text or ""))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> ErrorMessages:
    out: ErrorMessages = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
